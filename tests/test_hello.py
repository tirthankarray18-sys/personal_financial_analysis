import subprocess
import sys
import unittest

class HelloScriptTest(unittest.TestCase):
    def test_hello_output(self):
        cmd = [sys.executable, "utility/hello.py", "-n", "Tester"]
        result = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.strip(), "Hello, Tester!")

if __name__ == "__main__":
    unittest.main()
