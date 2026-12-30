import unittest
from reconcile import Receipt,Ledger
class Checks(unittest.TestCase):
    def setUp(self):self.l=Ledger({"A":100,"B":20},{"A":10,"B":0})
    def test_partial(self):self.assertEqual(self.l.receive(Receipt("1","A",3,0)),("POST","RD-2"));self.assertEqual(self.l.accepted["A"],30)
    def test_damage(self):self.l.receive(Receipt("1","A",3,4));self.assertEqual(self.l.accepted["A"],26)
    def test_duplicate(self):r=Receipt("1","A",3,0);self.l.receive(r);self.assertEqual(self.l.receive(r),("REPLAY","RI-3"));self.assertEqual(self.l.accepted["A"],30)
    def test_conflicting(self):self.l.receive(Receipt("1","A",3,0));self.assertEqual(self.l.receive(Receipt("1","A",2,0)),("HOLD","RI-3"))
    def test_unknown_units(self):self.assertEqual(self.l.receive(Receipt("1","B",2,0)),("HOLD","RU-1"))
    def test_invalid_damage(self):self.assertEqual(self.l.receive(Receipt("1","A",2,21)),("HOLD","RD-2"))
    def test_over(self):self.l.receive(Receipt("1","A",9,0));self.assertEqual(self.l.receive(Receipt("2","A",2,0)),("HOLD","RU-1"))
    def test_invoice_hold(self):self.l.receive(Receipt("1","A",3,4));self.assertEqual(self.l.invoice("I1","A",30),("HOLD","RD-2"))
    def test_invoice_repeat(self):self.l.receive(Receipt("1","A",3,4));self.assertEqual(self.l.invoice("I1","A",20),("PAYABLE","RD-2"));self.assertEqual(self.l.invoice("I2","A",7),("HOLD","RD-2"))
    def test_unknown_sku(self):self.assertEqual(self.l.receive(Receipt("1","Z",1,0)),("HOLD","RU-1"))
    def test_negative_cases(self):self.assertEqual(self.l.receive(Receipt("1","A",-1,0)),("HOLD","RU-1"))
    def test_bool_cases(self):self.assertEqual(self.l.receive(Receipt("1","A",True,0)),("HOLD","RU-1"))
    def test_invoice_duplicate(self):
        self.l.receive(Receipt("1","A",4,0));self.l.invoice("I1","A",10);self.assertEqual(self.l.invoice("I1","A",10),("REPLAY","RI-3"));self.assertEqual(self.l.invoiced["A"],10)
    def test_invoice_conflicting(self):
        self.l.receive(Receipt("1","A",4,0));self.l.invoice("I1","A",10);self.assertEqual(self.l.invoice("I1","A",11),("HOLD","RI-3"))
    def test_empty_ids(self):self.assertEqual(self.l.receive(Receipt(" ","A",1,0)),("HOLD","RI-3"));self.assertEqual(self.l.invoice("","A",1),("HOLD","RI-3"))
    def test_invalid_po(self):
        for value in (0,-1,False,1.5):
            with self.assertRaises(ValueError):Ledger({"A":value},{"A":10})
if __name__=="__main__":unittest.main()
