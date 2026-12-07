"""Freighter's Wi-Fi link (issue #51): finds the new computer on the home network and carries a move to it.

The connection is encrypted with TLS 1.3, using a key made from the code the receiving computer shows (a TLS
pre-shared key, from Python's own ssl module, plus hashlib.scrypt). Nothing goes through the internet: the two
computers talk to each other directly, over Wi-Fi or a network cable.

This is only the transport. It never imports freighter: what to send, and where it lands, is decided there.
The encryption needs Python 3.13 or newer (the downloaded programs have it); this module still imports on older
Pythons, so the rest of Freighter runs from source there, and available() says why Wi-Fi moves can't.
"""

import hashlib
import ipaddress
import json
import queue
import re
import secrets
import socket
import ssl
import struct
import subprocess
import sys
import threading
import time

PROTOCOL = 1             # bumped when the messages change: both computers must speak the same one
PORT = 47321             # the receiver listens here (or on a free port, shown on its screen)
DISCOVERY_PORT = 47320   # "who's receiving?" broadcasts on the home network
IDENTITY = "freighter-1"
MAX_MSG = 16 << 20       # no message (apart from file contents) is bigger than this
CHUNK = 1 << 20
BUFFER = 1 << 20         # small messages and small files are sent in batches of about this much
PROGRESS_STEP = 8 << 20  # inside a file, progress (and Cancel) about every 8 MiB
MAX_WRONG = 5            # wrong codes in a row before the receiver makes a new code
TIMEOUT = 300            # seconds without a word before the connection counts as dropped
POLL = 0.5               # a waiting read checks this often whether it was cut off (abort)
PROBE = b"FREIGHTER? 1"
ALPHABET = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"   # Crockford's base 32: no I, L, O or U to misread
CODE_LEN = 8


# --------------------------------------------------------------------------- what can go wrong, in plain words

class NetError(Exception):
    message = "The connection to the other computer didn't work."

    def __init__(self, message=None):
        super().__init__(message or self.message)


class WrongCode(NetError):
    message = ("The code didn't match. Type the code shown on the new computer's Receive screen (after 5 wrong "
               "tries it shows a new one).")


class Busy(NetError):   # not sent by this version (a new connection takes over), kept for later versions
    message = "That computer is already receiving from another computer. Wait for it to finish, then send again."


class NotReceiving(NetError):
    message = "That computer isn't receiving right now. On it, open Freighter and choose Receive."


class Unreachable(NetError):
    message = ("Couldn't reach that computer. Check both are on the same Wi-Fi (or joined by a cable), that a VPN "
               "isn't on, and that the new computer's firewall lets Freighter in.")


class Incompatible(NetError):
    message = "The two computers run Freighter versions that can't move to each other. Use the same version on both."


class ConnectionLost(NetError):
    message = "The connection dropped. Send again: the move carries on where it stopped."


class ProtocolError(NetError):
    message = "The other computer sent something Freighter didn't expect, so the move stopped."


def available():
    """None when this Python can make Wi-Fi moves, otherwise why not."""
    if not (getattr(ssl, "HAS_PSK", False) and hasattr(ssl.SSLContext, "set_psk_server_callback")
            and getattr(ssl, "HAS_TLSv1_3", False)):
        return ("Wi-Fi moves need Python 3.13 or newer, which the downloaded Freighter program has. This one is "
                f"Python {sys.version.split()[0]}.")
    if not hasattr(hashlib, "scrypt"):
        return "Wi-Fi moves need a Python built with OpenSSL's scrypt, which the downloaded Freighter program has."
    return None


# --------------------------------------------------------------------------- codes and keys

def new_code():
    """A fresh 8-character code, about a trillion possibilities (40 bits)."""
    return "".join(secrets.choice(ALPHABET) for _ in range(CODE_LEN))


def show_code(code):
    """K7QM4XPA -> K7QM-4XPA, easier to read across a room."""
    return code[:4] + "-" + code[4:]


def normalize_code(text):
    """The code as typed, made exact: case, spaces and dashes don't matter, and O, I and L count as 0, 1 and 1.
    None if it can't be a code."""
    if not isinstance(text, str):
        return None
    c = re.sub(r"[\s\-_.]", "", text).upper().translate(str.maketrans("OIL", "011"))
    return c if len(c) == CODE_LEN and all(ch in ALPHABET for ch in c) else None


def new_salt():
    return secrets.token_bytes(16)


def derive_key(code, salt):
    """The TLS key both computers make from the code and the receiver's salt. scrypt makes each guess slow, and
    the salt changes with every code."""
    return hashlib.scrypt(code.encode("ascii"), salt=b"freighter-wifi-1" + salt, n=2 ** 14, r=8, p=1, dklen=32)


def _context(server, key):
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER if server else ssl.PROTOCOL_TLS_CLIENT)
    ctx.minimum_version = ssl.TLSVersion.TLSv1_3
    ctx.maximum_version = ssl.TLSVersion.TLSv1_3
    if server:
        ctx.num_tickets = 0   # nothing to resume later, and an unread ticket can reset the connection
        ctx.set_psk_server_callback(lambda identity: key if identity == IDENTITY else b"")
    else:
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE   # no certificates: the shared key proves who's who
        ctx.set_psk_client_callback(lambda hint: (IDENTITY, key))
    return ctx


# --------------------------------------------------------------------------- one connection

class Channel:
    """An encrypted connection to the other computer: small JSON messages, and files streamed with their
    checksum sent after them. Messages are 4 bytes of length, then JSON with a "t" naming the kind."""

    def __init__(self, sock, peer, on_close=None):
        self.sock, self.peer, self._on_close, self.closed = sock, peer, on_close, False
        self._aborted = False
        try:
            sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
        except OSError:
            pass
        sock.settimeout(POLL)
        self._out = bytearray()
        self._in = bytearray()   # what arrived and hasn't been read yet

    # sending
    def _write(self, data):
        if len(self._out) + len(data) > BUFFER:
            self.flush()
        if len(data) >= BUFFER:
            self._send(data)
        else:
            self._out += data

    def _send(self, data):
        if self._aborted:
            raise ConnectionLost()
        try:
            self.sock.settimeout(TIMEOUT)   # a slow disk or Wi-Fi on the other side can hold a send up a while
            try:
                self.sock.sendall(data)
            finally:
                self.sock.settimeout(POLL)
        except (OSError, ValueError) as e:
            raise ConnectionLost() from e

    def flush(self):
        if self._out:
            data, self._out = bytes(self._out), bytearray()
            self._send(data)

    def send_msg(self, kind, **fields):
        """Queue a message: it goes out with the next batch (flush(), or before recv_msg() waits)."""
        body = json.dumps(dict(fields, t=kind), separators=(",", ":")).encode("utf-8")
        if len(body) > MAX_MSG:
            raise ProtocolError(f"A message was too big to send ({len(body):,} bytes).")
        self._write(struct.pack("!I", len(body)) + body)

    def send_file(self, path, size, step=None):
        """Send exactly `size` bytes of the file at path, then {"t": "end", "sha256", "ok"}. If the file can't be
        read, or changes size while it's sent, the byte count still adds up (cut short, or padded with zeros)
        and ok is false, so the other side drops that file and the stream stays in step. Returns (sha256, error
        or None). step(n) hears about every 8 MiB sent."""
        h, sent, err, pending = hashlib.sha256(), 0, None, 0
        try:
            with open(path, "rb") as f:
                while sent < size:
                    chunk = f.read(min(CHUNK, size - sent))
                    if not chunk:
                        err = "it got shorter while it was being sent"
                        break
                    h.update(chunk)
                    self._write(chunk)
                    sent += len(chunk)
                    if step:
                        pending += len(chunk)
                        if pending >= PROGRESS_STEP:
                            step(pending)
                            pending = 0
                if not err and f.read(1):
                    err = "it got bigger while it was being sent"
        except OSError as e:
            err = e.strerror or str(e)
        while sent < size:   # keep the stream in step after a read error
            n = min(CHUNK, size - sent)
            self._write(bytes(n))
            sent += n
        digest = h.hexdigest()
        self.send_msg("end", sha256=digest, ok=err is None, **({"error": err} if err else {}))
        if step and pending:
            step(pending)
        return digest, err

    # receiving
    def _read(self, n):
        """Exactly n bytes. Waits in short steps rather than one long one: on Windows, cutting a connection
        (abort, from another thread) doesn't wake a read that's waiting on it, but this loop sees the flag."""
        quiet_since = time.monotonic()
        while len(self._in) < n:
            if self._aborted:
                raise ConnectionLost()
            try:
                data = self.sock.recv(256 << 10)
            except socket.timeout:
                if time.monotonic() - quiet_since > TIMEOUT:
                    raise ConnectionLost() from None
                continue
            except (OSError, ValueError) as e:
                raise ConnectionLost() from e
            if not data:
                raise ConnectionLost()
            self._in += data
            quiet_since = time.monotonic()
        data = bytes(self._in[:n])
        del self._in[:n]
        return data

    def recv_msg(self, expect=None):
        """The next message, as a dict. expect: the kinds that may come now (anything else stops the move). A
        message {"t": "error", "message": ...} from the other side raises NetError with its words."""
        self.flush()   # whatever we said must reach the other side before we wait for its answer
        (n,) = struct.unpack("!I", self._read(4))
        if n > MAX_MSG:
            raise ProtocolError()
        try:
            msg = json.loads(self._read(n).decode("utf-8"))
        except ValueError:
            raise ProtocolError() from None
        if not isinstance(msg, dict) or not isinstance(msg.get("t"), str):
            raise ProtocolError()
        if expect is not None and msg["t"] not in expect:
            if msg["t"] == "error":
                raise NetError(str(msg.get("message") or NetError.message)[:2000])
            raise ProtocolError()
        return msg

    def recv_file(self, out, size, step=None):
        """Receive `size` bytes into the open file `out`, then the sender's end message. Returns (sha256 of what
        arrived, end message, write error or None). After a write error (a full disk) the rest is read and
        dropped, so the stream stays in step."""
        h, got, err, pending = hashlib.sha256(), 0, None, 0
        while got < size:
            chunk = self._read(min(CHUNK, size - got))
            h.update(chunk)
            got += len(chunk)
            if err is None:
                try:
                    out.write(chunk)
                except OSError as e:
                    err = e
            if step:
                pending += len(chunk)
                if pending >= PROGRESS_STEP:
                    step(pending)
                    pending = 0
        end = self.recv_msg(expect=("end",))
        if step and pending:
            step(pending)
        return h.hexdigest(), end, err

    def abort(self):
        """Cut the connection from another thread: a read waiting on it ends with ConnectionLost (within POLL
        seconds), and the other computer sees it close."""
        self._aborted = True
        try:
            socket.socket.shutdown(self.sock, socket.SHUT_RDWR)
        except OSError:
            pass

    def close(self):
        if self.closed:
            return
        self.closed = True
        try:
            self.flush()
        except NetError:
            pass
        try:
            self.sock.close()
        except OSError:
            pass
        if self._on_close:
            self._on_close()


# --------------------------------------------------------------------------- the receiving computer

class Listener:
    """The new computer, waiting for the old one. Listens only while it exists (the Receive screen is open) and
    takes one sender at a time. A new connection with the right code takes over from the one before: after a
    Wi-Fi drop the old connection can look alive for minutes, and only the person at the old computer has the
    code. After 5 wrong codes in a row it makes a new code and calls on_code(code), so the screen can show it."""

    def __init__(self, host="", port=PORT, code=None, on_code=None):
        self.on_code, self.wrong, self.current, self.closed = on_code, 0, None, False
        self._lock = threading.Lock()
        self._ready = queue.Queue()
        self._new_code(code)
        self.sock = _tcp_server(host, port)
        self.port = self.sock.getsockname()[1]
        self._thread = threading.Thread(target=self._accept_loop, name="freighter-listener", daemon=True)
        self._thread.start()

    def _new_code(self, code=None):
        self.code = code or new_code()
        self.salt = new_salt()
        self.key = derive_key(self.code, self.salt)
        self.wrong = 0

    def _accept_loop(self):
        while not self.closed:
            try:
                conn, addr = self.sock.accept()
            except socket.timeout:
                continue
            except OSError:
                if self.closed:
                    return
                time.sleep(0.2)
                continue
            threading.Thread(target=self._greet, args=(conn, addr), daemon=True).start()

    @property
    def active(self):
        return self.current is not None

    def _greet(self, conn, addr):
        conn.settimeout(30)
        with self._lock:
            salt, key = self.salt, self.key
        try:
            conn.sendall(f"FREIGHTER {PROTOCOL} {salt.hex()} ready\n".encode("ascii"))
            tls = _context(True, key).wrap_socket(conn, server_side=True)
        except ssl.SSLError as e:
            conn.close()
            if "BINDER_DOES_NOT_VERIFY" in str(e) or getattr(e, "reason", "") == "BINDER_DOES_NOT_VERIFY":
                self._wrong_code(salt)
            return
        except OSError:
            conn.close()
            return
        ch = Channel(tls, addr[0])
        ch._on_close = lambda: self._done(ch)
        with self._lock:
            if self.closed:
                ch.close()
                return
            old, self.current, self.wrong = self.current, ch, 0
        if old is not None:
            old.abort()   # its receiving loop sees the connection drop, and takes this one next
        self._ready.put(ch)

    def _wrong_code(self, salt):
        with self._lock:
            if salt != self.salt:   # a try at an old code
                return
            self.wrong += 1
            if self.wrong < MAX_WRONG:
                return
            self._new_code()
            code = self.code
        if self.on_code:
            self.on_code(code)

    def _done(self, ch):
        with self._lock:
            if self.current is ch:
                self.current = None

    def accept(self, timeout=None, stop=None):
        """The next sender with the right code, as a Channel; None after timeout seconds, or once stop() is
        true (checked every half second)."""
        end = None if timeout is None else time.time() + timeout
        while not self.closed:
            try:
                return self._ready.get(timeout=0.5)
            except queue.Empty:
                pass
            if (stop and stop()) or (end is not None and time.time() > end):
                return None
        return None

    def close(self):
        self.closed = True
        try:
            self.sock.close()
        except OSError:
            pass
        self._thread.join(timeout=2)


def _tcp_server(host, port):
    """A listening socket on port, or on any free port if that one's taken."""
    last = None
    for p in ([port, 0] if port else [0]):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            if sys.platform == "win32":   # never share the port with another program
                s.setsockopt(socket.SOL_SOCKET, getattr(socket, "SO_EXCLUSIVEADDRUSE", socket.SO_REUSEADDR), 1)
            else:
                s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            s.bind((host, p))
            s.listen(8)
            s.settimeout(0.5)
            return s
        except OSError as e:
            s.close()
            last = e
    raise last


# --------------------------------------------------------------------------- the sending computer

def parse_address(text, port=PORT):
    """'192.168.1.20', '192.168.1.20:47400' or 'Studio-PC.local' -> (host, port). None if it can't be one."""
    t = (text or "").strip()
    m = re.match(r"^\[?([A-Za-z0-9.\-:%]+?)\]?(?::(\d{1,5}))?$", t)
    if not m or not m.group(1) or ".." in m.group(1):
        return None
    p = int(m.group(2)) if m.group(2) else port
    return (m.group(1), p) if 0 < p < 65536 else None


def _read_line(sock, limit=200):
    """One line, read a byte at a time, so nothing after it (the TLS handshake) is swallowed."""
    data = b""
    while not data.endswith(b"\n"):
        b = sock.recv(1)
        if not b or len(data) > limit:
            raise Unreachable("Something else answered at that address. Check the address on the new computer's "
                              "Receive screen.")
        data += b
    return data.decode("ascii", "replace").strip()


def connect(host, code, port=PORT, timeout=10):
    """Connect to the receiving computer with its code. Returns a Channel; raises WrongCode, Busy,
    NotReceiving, Unreachable or Incompatible."""
    exact = normalize_code(code)
    if not exact:
        raise WrongCode(f"A code is {CODE_LEN} letters and numbers, like K7QM-4XPA.")
    try:
        sock = socket.create_connection((host, port), timeout=timeout)
    except ConnectionRefusedError:
        raise NotReceiving() from None
    except OSError as e:
        raise Unreachable() from e
    try:
        line = _read_line(sock)
        m = re.match(r"^FREIGHTER (\d+) ([0-9a-f]{32}) (ready|busy)$", line)
        if not m:
            raise Unreachable("Something else answered at that address. Check the address on the new computer's "
                              "Receive screen.")
        if int(m.group(1)) != PROTOCOL:
            raise Incompatible()
        if m.group(3) == "busy":
            raise Busy()
        key = derive_key(exact, bytes.fromhex(m.group(2)))
        try:
            tls = _context(False, key).wrap_socket(sock)
        except (ssl.SSLError, ConnectionError) as e:
            raise WrongCode() from e
    except NetError:
        sock.close()
        raise
    except OSError as e:
        sock.close()
        raise Unreachable() from e
    return Channel(tls, host)


# --------------------------------------------------------------------------- finding each other

class Responder:
    """Answers the old computer's "who's receiving?" broadcast with info (name, os, port, version), while the
    new computer receives."""

    def __init__(self, info, host="", port=DISCOVERY_PORT):
        self.info, self.closed = info, False
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            if sys.platform != "win32":
                self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.sock.bind((host, port))
        except OSError:
            self.sock.close()
            raise
        self.sock.settimeout(0.5)
        self._thread = threading.Thread(target=self._loop, name="freighter-responder", daemon=True)
        self._thread.start()

    def _loop(self):
        while not self.closed:
            try:
                data, addr = self.sock.recvfrom(512)
            except socket.timeout:
                continue
            except OSError:
                if self.closed:
                    return
                time.sleep(0.2)
                continue
            if data.strip() == PROBE:
                try:
                    self.sock.sendto(json.dumps(dict(self.info, freighter=PROTOCOL)).encode("utf-8"), addr)
                except OSError:
                    pass

    def close(self):
        self.closed = True
        try:
            self.sock.close()
        except OSError:
            pass
        self._thread.join(timeout=2)


def find_receivers(wait=1.5, targets=None, port=DISCOVERY_PORT):
    """Computers on this network with Freighter's Receive screen open: [{address, name, os, port, version}].
    Asks every network this computer is on (targets: the addresses to ask instead)."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    found = {}
    try:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        s.bind(("", 0))
        targets = list(targets) if targets else broadcast_targets()
        end, asked_again = time.time() + wait, False

        def ask():
            for t in targets:
                try:
                    s.sendto(PROBE, (t, port))
                except OSError:
                    pass
        ask()
        while True:
            left = end - time.time()
            if left <= 0:
                break
            if not asked_again and left < wait / 2:   # one more try: a broadcast can get lost on Wi-Fi
                ask()
                asked_again = True
            s.settimeout(min(left, wait / 4))
            try:
                data, addr = s.recvfrom(2048)
            except socket.timeout:
                continue
            except ConnectionResetError:   # Windows: a "port unreachable" for an earlier probe. Keep listening
                continue
            except OSError:
                break
            try:
                info = json.loads(data.decode("utf-8"))
            except ValueError:
                continue
            if not isinstance(info, dict) or info.get("freighter") != PROTOCOL:
                continue
            try:
                p = int(info.get("port"))
            except (TypeError, ValueError):
                continue
            if 0 < p < 65536:
                found[(addr[0], p)] = {"address": addr[0], "port": p, "name": str(info.get("name") or addr[0])[:80],
                                       "os": str(info.get("os") or "")[:20],
                                       "version": str(info.get("version") or "")[:40]}
    finally:
        s.close()
    return sorted(found.values(), key=lambda r: (r["name"].lower(), r["address"]))


def broadcast_targets():
    return sorted({b for _, b in local_addresses() if b} | {"255.255.255.255"})


IPV4 = r"\d{1,3}(?:\.\d{1,3}){3}"


def parse_ifconfig(text):
    """[(address, broadcast)] from ifconfig's output (Mac and Linux spellings). Loopback is left out, and so are
    links with no broadcast (a VPN's tunnel)."""
    found = []
    for line in text.splitlines():
        m = re.search(rf"\binet (?:addr:)?({IPV4})", line)
        if not m or m.group(1).startswith("127."):
            continue
        ip = m.group(1)
        b = re.search(rf"\b(?:broadcast|Bcast:)\s*({IPV4})", line)
        mask = re.search(rf"\b(?:netmask|Mask:)\s*(0x[0-9a-fA-F]{{8}}|{IPV4})", line)
        bcast = b.group(1) if b else None
        if not bcast and mask and "-->" not in line and "P-t-P" not in line:
            mk = mask.group(1)
            mk = str(ipaddress.IPv4Address(int(mk, 16))) if mk.startswith("0x") else mk
            try:
                bcast = str(ipaddress.IPv4Network(f"{ip}/{mk}", strict=False).broadcast_address)
            except ValueError:
                bcast = None
        if bcast:
            found.append((ip, bcast))
    return found


def guess_broadcast(ip):
    """The usual home network is a /24; a direct cable with no router gives 169.254.x.x addresses (a /16)."""
    return "169.254.255.255" if ip.startswith("169.254.") else ip.rsplit(".", 1)[0] + ".255"


def primary_address():
    """The address this computer uses on its main network (no packet is sent), or None."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("10.255.255.255", 1))
        ip = s.getsockname()[0]
        return None if ip.startswith(("127.", "0.")) else ip
    except OSError:
        return None
    finally:
        s.close()


def local_addresses():
    """This computer's IPv4 addresses on its networks, with each network's broadcast address."""
    found = []
    if sys.platform != "win32":
        try:
            out = subprocess.run(["ifconfig"], capture_output=True, text=True, timeout=5).stdout
            found = parse_ifconfig(out)
        except (OSError, subprocess.SubprocessError):
            found = []
    if not found:
        ips = set()
        try:
            for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
                ips.add(info[4][0])
        except OSError:
            pass
        p = primary_address()
        if p:
            ips.add(p)
        found = [(ip, guess_broadcast(ip)) for ip in sorted(ips) if not ip.startswith(("127.", "0."))]
    return found
