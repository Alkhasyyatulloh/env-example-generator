import unittest
from env_example_generator import make_example
class T(unittest.TestCase):
    def test_redacts(self):
        out,_=make_example("# cfg\nAPI_KEY=secret123\nDEBUG=true\n")
        self.assertNotIn("secret123",out); self.assertIn("API_KEY=",out)
    def test_dupes(self):
        _,dupes=make_example("A=1\nA=2\n"); self.assertEqual(dupes,["A"])
if __name__=="__main__": unittest.main()
