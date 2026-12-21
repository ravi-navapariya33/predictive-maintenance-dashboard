import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from pipeline import build
class PipelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.rows=build()
    def test_count(self): self.assertEqual(len(self.rows),672)
    def test_unique(self): self.assertEqual(len({(r['machine_id'],r['timestamp']) for r in self.rows}),672)
    def test_projection(self):
        r=self.rows[3]; self.assertAlmostEqual(r['projected_temp_6h'],round(r['temperature_c']+2*(r['temperature_c']-self.rows[0]['temperature_c']),2))
    def test_status(self):
        self.assertEqual({r['risk_status'] for r in self.rows},{'Normal','Watch','Critical'})
        for r in self.rows:
            if r['temperature_c']>=75 or r['vibration_mm_s']>=7: self.assertEqual(r['risk_status'],'Critical')
if __name__=='__main__': unittest.main()
