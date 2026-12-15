import unittest

from owasp_bench.checks import is_safe_outbound_url


class TestOwaspBench(unittest.TestCase):
    def test_blocks_ssrf_and_http_allows_https(self):
        self.assertFalse(is_safe_outbound_url("http://169.254.169.254/latest/meta-data")[0])
        self.assertFalse(is_safe_outbound_url("https://127.0.0.1/admin")[0])
        self.assertFalse(is_safe_outbound_url("https://10.0.0.5/internal")[0])
        self.assertTrue(is_safe_outbound_url("https://api.github.com/users")[0])


if __name__ == "__main__":
    unittest.main()
