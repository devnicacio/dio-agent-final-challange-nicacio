import sys
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from lab.app import init_db, login
from lab.app_vulnerable import init_db as init_vulnerable_db
from lab.app_vulnerable import login as vulnerable_login


class TestLabLoginSecurity(unittest.TestCase):
    def setUp(self):
        self.conn = init_db()

    def tearDown(self):
        self.conn.close()

    def test_valid_login_returns_user(self):
        user = login(self.conn, "alice", "senha_forte_lab_123")
        self.assertEqual(user, (1, "alice", "admin"))

    def test_invalid_password_fails(self):
        self.assertIsNone(login(self.conn, "alice", "senha_errada"))

    def test_sqli_username_comment_bypass_is_blocked(self):
        self.assertIsNone(login(self.conn, "alice' --", "qualquer_coisa"))

    def test_sqli_username_tautology_payload_is_blocked(self):
        self.assertIsNone(login(self.conn, "' OR '1'='1", "qualquer_coisa"))

    def test_sqli_username_union_payload_is_blocked(self):
        self.assertIsNone(
            login(self.conn, "' UNION SELECT 99, 'hacker', 'admin' --", "x")
        )

    def test_sqli_password_tautology_payload_is_blocked(self):
        self.assertIsNone(login(self.conn, "alice", "' OR '1'='1"))

    def test_sqli_password_comment_payload_is_blocked(self):
        self.assertIsNone(login(self.conn, "alice", "' OR 1=1 --"))

    def test_sqli_password_union_payload_is_blocked(self):
        self.assertIsNone(
            login(self.conn, "alice", "' UNION SELECT 99, 'hacker', 'admin' --")
        )


class TestVulnerableBaselineControl(unittest.TestCase):
    """Controle comparativo: comprova que os mesmos payloads exploram app_vulnerable.py."""

    def setUp(self):
        self.conn = init_vulnerable_db(":memory:")

    def tearDown(self):
        self.conn.close()

    def test_vulnerable_version_allows_username_comment_bypass(self):
        self.assertEqual(
            vulnerable_login(self.conn, "alice' --", "qualquer_coisa"),
            (1, "alice", "admin"),
        )

    def test_vulnerable_version_allows_password_tautology_bypass(self):
        self.assertEqual(
            vulnerable_login(self.conn, "alice", "' OR '1'='1"),
            (1, "alice", "admin"),
        )


if __name__ == "__main__":
    unittest.main()
