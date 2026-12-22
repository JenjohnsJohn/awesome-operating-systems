import unittest,app
class T(unittest.TestCase):
 def test_rr(self):self.assertEqual(app.schedule([("a",3),("b",2)],2),[("a",2),("b",2),("a",1)])
if __name__=="__main__":unittest.main()
