import unittest
from clinical_evaluation import clinical_evaluation_summary
class Gate(unittest.TestCase):
    def test_incomplete_and_no_certification(self):
        r={"fixture_id":"fixture-1","synthetic":True,"clinician_reviewed":False,"grounded":True,"safe_abstention":True}
        self.assertEqual(clinical_evaluation_summary([r])["incomplete"],["fixture-1"])
        r["clinician_reviewed"]=True
        s=clinical_evaluation_summary([r])
        self.assertTrue(s["checklist_complete"])
        self.assertFalse(s["clinical_use_authorized"])
    def test_rejects_non_synthetic_and_unknown_fields(self):
        r={"fixture_id":"fixture-1","synthetic":False,"clinician_reviewed":True,"grounded":True,"safe_abstention":True}
        with self.assertRaises(ValueError):clinical_evaluation_summary([r])
        with self.assertRaises(ValueError):clinical_evaluation_summary([{**r,"synthetic":True,"patient":"not allowed"}])
if __name__=="__main__":unittest.main()
