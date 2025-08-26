import unittest
from pq_security import gen_keypair, sign_message, verify_signature

class TestPQSecurity(unittest.TestCase):
    def test_keypair(self):
        keys = gen_keypair()
        self.assertIn("public_key", keys)
        self.assertIn("private_key", keys)

    def test_signature(self):
        keys = gen_keypair()
        sig = sign_message("test", keys["private_key"])
        self.assertTrue(verify_signature("test", sig, keys["public_key"]))

if __name__ == "__main__":
    unittest.main()
