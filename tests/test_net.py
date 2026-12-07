"""Tests for freighter_net, the Wi-Fi link (issue #51). The encrypted parts need Python 3.13 or newer and are
skipped on older Pythons; everything runs on this computer only (127.0.0.1)."""

import hashlib
import io
import os
import socket
import ssl
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import freighter_net as net  # noqa: E402

CAN = net.available() is None
needs_psk = unittest.skipUnless(CAN, "Wi-Fi moves need Python 3.13 or newer")


class Codes(unittest.TestCase):
    def test_codes_are_easy_to_read_and_type(self):
        for _ in range(50):
            c = net.new_code()
            self.assertEqual(len(c), 8)
            self.assertTrue(set(c) <= set(net.ALPHABET))
            self.assertEqual(net.normalize_code(net.show_code(c)), c)
        self.assertEqual(net.show_code("K7QM4XPA"), "K7QM-4XPA")

    def test_typing_mistakes_that_dont_matter(self):
        self.assertEqual(net.normalize_code(" k7qm-4xpa "), "K7QM4XPA")
        self.assertEqual(net.normalize_code("O1IL 2345"), "01112345", "O, I and L are 0, 1 and 1")
        for bad in ["K7QM4XP", "K7QM4XPAA", "K7QM4XPU", "", None, 12345678]:
            self.assertIsNone(net.normalize_code(bad), repr(bad))

    def test_the_key_depends_on_code_and_salt(self):
        if not hasattr(net.hashlib, "scrypt"):
            self.skipTest("no scrypt")
        salt = bytes(16)
        k = net.derive_key("K7QM4XPA", salt)
        self.assertEqual(len(k), 32)
        self.assertEqual(k, net.derive_key("K7QM4XPA", salt))
        self.assertNotEqual(k, net.derive_key("K7QM4XPB", salt))
        self.assertNotEqual(k, net.derive_key("K7QM4XPA", bytes(15) + b"\x01"))

    def test_says_why_when_this_python_cant(self):
        with mock.patch.object(net.ssl, "HAS_PSK", False, create=True):
            self.assertIn("Python 3.13", net.available())


class Addresses(unittest.TestCase):
    MAC = """lo0: flags=8049<UP,LOOPBACK,RUNNING,MULTICAST> mtu 16384
\tinet 127.0.0.1 netmask 0xff000000
en0: flags=8863<UP,BROADCAST,SMART,RUNNING,SIMPLEX,MULTICAST> mtu 1500
\tinet6 fe80::1c2b:3d4e:5f60:7182%en0 prefixlen 64 secured scopeid 0xb
\tinet 192.168.1.23 netmask 0xffffff00 broadcast 192.168.1.255
en5: flags=8863<UP,BROADCAST,SMART,RUNNING,SIMPLEX,MULTICAST> mtu 1500
\tinet 169.254.10.20 netmask 0xffff0000 broadcast 169.254.255.255
utun3: flags=8051<UP,POINTOPOINT,RUNNING,MULTICAST> mtu 1380
\tinet 10.8.0.2 --> 10.8.0.1 netmask 0xffffffff
"""
    LINUX = """wlan0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
        inet 10.0.0.7  netmask 255.255.0.0  broadcast 10.0.255.255
eth0      Link encap:Ethernet
          inet addr:192.168.50.4  Bcast:192.168.50.255  Mask:255.255.255.0
eth1: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
        inet 172.16.5.9  netmask 255.255.255.0
"""

    def test_reads_ifconfig_on_mac_and_linux(self):
        self.assertEqual(net.parse_ifconfig(self.MAC), [("192.168.1.23", "192.168.1.255"),
                                                        ("169.254.10.20", "169.254.255.255")])
        self.assertEqual(net.parse_ifconfig(self.LINUX), [("10.0.0.7", "10.0.255.255"),
                                                          ("192.168.50.4", "192.168.50.255"),
                                                          ("172.16.5.9", "172.16.5.255")])

    def test_guesses_a_home_network(self):
        self.assertEqual(net.guess_broadcast("192.168.0.14"), "192.168.0.255")
        self.assertEqual(net.guess_broadcast("169.254.3.4"), "169.254.255.255")

    def test_typed_addresses(self):
        self.assertEqual(net.parse_address("192.168.1.20"), ("192.168.1.20", net.PORT))
        self.assertEqual(net.parse_address(" 192.168.1.20:47400 "), ("192.168.1.20", 47400))
        self.assertEqual(net.parse_address("Studio-PC.local"), ("Studio-PC.local", net.PORT))
        for bad in ["", "a b", "1.2.3.4:0", "1.2.3.4:99999", "http://x", None]:
            self.assertIsNone(net.parse_address(bad), repr(bad))

    def test_this_computers_addresses(self):
        for ip, bcast in net.local_addresses():
            self.assertFalse(ip.startswith("127."))
            socket.inet_aton(ip)
            socket.inet_aton(bcast)
        self.assertIn("255.255.255.255", net.broadcast_targets())


class Discovery(unittest.TestCase):
    def test_the_sender_finds_the_receiver(self):
        info = {"name": "Studio PC", "os": "windows", "port": 47999, "version": "0.9.0"}
        try:
            r = net.Responder(info, host="127.0.0.1", port=0)
        except OSError as e:
            self.skipTest(f"can't listen here: {e}")
        try:
            port = r.sock.getsockname()[1]
            found = net.find_receivers(wait=1.0, targets=["127.0.0.1"], port=port)
        finally:
            r.close()
        self.assertEqual(found, [{"address": "127.0.0.1", "port": 47999, "name": "Studio PC", "os": "windows",
                                  "version": "0.9.0"}])

    def test_a_windows_reset_doesnt_end_the_search(self):
        """On Windows a "port unreachable" for an earlier datagram makes the next read fail (WSAECONNRESET)."""
        info = {"name": "Studio PC", "os": "windows", "port": 47999, "version": "0.9.0"}
        try:
            r = net.Responder(info, host="127.0.0.1", port=0)
        except OSError as e:
            self.skipTest(f"can't listen here: {e}")

        class Resets(socket.socket):
            reset = False

            def recvfrom(self, n):
                if not Resets.reset:
                    Resets.reset = True
                    raise ConnectionResetError(10054, "An existing connection was forcibly closed")
                return super().recvfrom(n)
        try:
            with mock.patch.object(net.socket, "socket", Resets):
                found = net.find_receivers(wait=1.0, targets=["127.0.0.1"], port=r.sock.getsockname()[1])
        finally:
            r.close()
        self.assertTrue(Resets.reset)
        self.assertEqual([f["name"] for f in found], ["Studio PC"])

    def test_nobody_there(self):
        self.assertEqual(net.find_receivers(wait=0.3, targets=["127.0.0.1"], port=9), [])


@needs_psk
class Link(unittest.TestCase):
    def setUp(self):
        self.codes = []
        self.listener = net.Listener(host="127.0.0.1", port=0, on_code=self.codes.append)
        self.addCleanup(self.listener.close)

    def pair(self):
        got = {}
        t = threading.Thread(target=lambda: got.setdefault("ch", self.listener.accept(timeout=10)))
        t.start()
        client = net.connect("127.0.0.1", net.show_code(self.listener.code).lower(), port=self.listener.port)
        t.join()
        self.addCleanup(client.close)
        self.addCleanup(got["ch"].close)
        return client, got["ch"]

    def test_right_code_connects_with_tls_1_3_and_no_tickets(self):
        client, server = self.pair()
        self.assertEqual(client.sock.version(), "TLSv1.3")
        self.assertEqual(server.sock.version(), "TLSv1.3")
        self.assertIsNone(client.sock.getpeercert(), "no certificates: the code is the key")
        client.send_msg("hello", name="Old PC")
        client.flush()   # messages wait in a batch until flush() or the next recv_msg()
        self.assertEqual(server.recv_msg(expect=("hello",)), {"t": "hello", "name": "Old PC"})
        server.send_msg("ack", saved=0)
        server.flush()
        self.assertEqual(client.recv_msg()["t"], "ack")

    def test_files_stream_with_their_checksum_after(self):
        client, server = self.pair()
        with tempfile.TemporaryDirectory() as d:
            files = []
            for i, n in enumerate([0, 5, 3 * (1 << 20) + 7]):
                p = Path(d) / f"{i}.wav"
                p.write_bytes(os.urandom(n))
                files.append((p, n))
            got, steps = [], []

            def receive():
                for _, n in files:
                    out = io.BytesIO()
                    digest, end, err = server.recv_file(out, n, step=steps.append)
                    got.append((out.getvalue(), digest, end, err))
                server.send_msg("ack")
                server.flush()
            t = threading.Thread(target=receive)
            t.start()
            with mock.patch.object(net, "PROGRESS_STEP", 1 << 20):
                sent = [client.send_file(str(p), n) for p, n in files]
            client.recv_msg(expect=("ack",))
            t.join()
            for (p, n), (data, digest, end, err), (sdigest, serr) in zip(files, got, sent):
                self.assertEqual(data, p.read_bytes())
                self.assertEqual(digest, hashlib.sha256(data).hexdigest())
                self.assertEqual((end["sha256"], end["ok"], err, serr), (digest, True, None, None))
            self.assertEqual(sum(steps), 3 * (1 << 20) + 12, "every byte counted once")

    def test_a_file_that_changes_while_sent_keeps_the_stream_in_step(self):
        client, server = self.pair()
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "shrank.wav"
            p.write_bytes(b"abc")
            out = {}
            t = threading.Thread(target=lambda: out.update(r=server.recv_file(io.BytesIO(), 10),
                                                           after=server.recv_msg()))
            t.start()
            _, err = client.send_file(str(p), 10)   # said 10 bytes, has 3
            client.send_msg("next")
            client.flush()
            t.join()
            self.assertIn("shorter", err)
            self.assertFalse(out["r"][1]["ok"])
            self.assertEqual(out["after"]["t"], "next", "the stream is still in step")

    def test_messages_have_a_size_limit(self):
        client, server = self.pair()
        client._write((net.MAX_MSG + 1).to_bytes(4, "big"))
        client.flush()
        with self.assertRaises(net.ProtocolError):
            server.recv_msg()

    def test_an_unexpected_message_stops_the_move(self):
        client, server = self.pair()
        client.send_msg("error", message="The new computer's disk is full.")
        client.send_msg("surprise")
        client.flush()
        with self.assertRaises(net.NetError) as e:
            server.recv_msg(expect=("ack",))
        self.assertIn("disk is full", str(e.exception))
        with self.assertRaises(net.ProtocolError):
            server.recv_msg(expect=("ack",))

    def test_a_dropped_connection_says_so(self):
        client, server = self.pair()
        client.close()
        with self.assertRaises(net.ConnectionLost):
            server.recv_msg()

    def test_wrong_code_and_a_new_code_after_five(self):
        first = self.listener.code
        wrong = "0000000" + ("1" if not first.endswith("1") else "2")
        for i in range(net.MAX_WRONG):
            with self.assertRaises(net.WrongCode):
                net.connect("127.0.0.1", wrong, port=self.listener.port)
        deadline = time.time() + 5
        while not self.codes and time.time() < deadline:
            time.sleep(0.05)
        self.assertEqual(len(self.codes), 1, "a new code after 5 wrong tries")
        self.assertNotEqual(self.listener.code, first)
        with self.assertRaises(net.WrongCode):
            net.connect("127.0.0.1", first, port=self.listener.port)   # the old code no longer works
        self.pair()                                                     # the new one does

    def test_a_new_connection_takes_over(self):
        """After a Wi-Fi drop the old connection can look alive for minutes: sending again mustn't wait for it."""
        client, server = self.pair()
        got = {}

        def wait_on_old():
            try:
                server.recv_msg()
            except net.ConnectionLost:
                got["lost"] = True
            server.close()
        t = threading.Thread(target=wait_on_old)
        t.start()
        client2, server2 = self.pair()
        t.join(5)
        self.assertTrue(got.get("lost"), "the old connection ends")
        client2.send_msg("hello")
        client2.flush()
        self.assertEqual(server2.recv_msg()["t"], "hello")
        self.assertIs(self.listener.current, server2)

    def test_after_a_drop_the_sender_can_come_back(self):
        client, server = self.pair()
        client.close()
        server.close()
        self.pair()

    def test_nobody_listening(self):
        port = self.listener.port
        self.listener.close()
        with self.assertRaises((net.NotReceiving, net.Unreachable)):
            net.connect("127.0.0.1", "K7QM4XPA", port=port, timeout=2)

    def test_something_else_answers(self):
        srv = socket.socket()
        srv.bind(("127.0.0.1", 0))
        srv.listen(1)
        self.addCleanup(srv.close)

        def answer():
            c, _ = srv.accept()
            c.sendall(b"HTTP/1.1 400 Bad Request\r\n\r\n")
            c.close()
        threading.Thread(target=answer, daemon=True).start()
        with self.assertRaises(net.Unreachable) as e:
            net.connect("127.0.0.1", "K7QM4XPA", port=srv.getsockname()[1])
        self.assertIn("Something else answered", str(e.exception))

    def test_an_older_freighter(self):
        srv = socket.socket()
        srv.bind(("127.0.0.1", 0))
        srv.listen(1)
        self.addCleanup(srv.close)

        def answer():
            c, _ = srv.accept()
            c.sendall(b"FREIGHTER 0 " + b"0" * 32 + b" ready\n")
            c.close()
        threading.Thread(target=answer, daemon=True).start()
        with self.assertRaises(net.Incompatible):
            net.connect("127.0.0.1", "K7QM4XPA", port=srv.getsockname()[1])

    def test_the_port_moves_when_taken(self):
        other = net.Listener(host="127.0.0.1", port=self.listener.port)
        self.addCleanup(other.close)
        self.assertNotEqual(other.port, self.listener.port)


class OldPython(unittest.TestCase):
    def test_imports_without_the_new_ssl(self):
        """The module itself loads on Python 3.8 (CI runs it there); only the encrypted parts need 3.13."""
        self.assertTrue(callable(net.available))
        self.assertIsInstance(ssl.OPENSSL_VERSION, str)


if __name__ == "__main__":
    unittest.main()
