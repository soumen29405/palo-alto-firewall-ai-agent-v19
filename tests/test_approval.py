import unittest
from approval import decide
class Tests(unittest.TestCase):
 def setUp(self): self.roles={"r":"reviewer","a":"requester"}
 def test_approve(self): self.assertEqual(decide("1","pending","r","approve",self.roles)["state"],"approved")
 def test_reject(self): self.assertEqual(decide("1","pending","r","reject",self.roles)["state"],"rejected")
 def test_requester(self): self.assertEqual(decide("1","pending","a","approve",self.roles)["state"],"pending")
 def test_unknown(self): self.assertEqual(decide("1","pending","x","approve",self.roles)["state"],"pending")
 def test_invalid_decision(self): self.assertEqual(decide("1","pending","r","execute",self.roles)["state"],"pending")
 def test_terminal(self): self.assertEqual(decide("1","approved","r","reject",self.roles)["state"],"approved")
 def test_empty_id(self):
  with self.assertRaises(ValueError): decide("","pending","r","approve",self.roles)
