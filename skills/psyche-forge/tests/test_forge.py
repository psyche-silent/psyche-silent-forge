import sys, unittest, itertools, tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import forge
import validate_package

class ForgeTests(unittest.TestCase):
    def setUp(self):
        self.manifest=forge.read(forge.ROOT/'assets/endpoint-manifest.example.json')
    def test_pairwise_coverage(self):
        out=forge.plan(self.manifest); op=out['operations'][0]; dims=self.manifest['operations'][0]['dimensions']
        self.assertEqual(out['status'],'PLAN_ONLY')
        self.assertTrue(all(x['status']=='NOT_RUN' for x in op['cases']))
        for a,b in itertools.combinations(dims,2):
            got={(c['partitions'][a['name']],c['partitions'][b['name']]) for c in op['cases']}
            self.assertEqual(got,set(itertools.product(a['values'],b['values'])))
    def test_determinism(self): self.assertEqual(forge.plan(self.manifest),forge.plan(self.manifest))
    def test_cap(self):
        with self.assertRaises(ValueError): forge.plan(self.manifest,cap=2)
    def test_duplicate_operation(self):
        self.manifest['operations']*=2
        with self.assertRaises(ValueError): forge.plan(self.manifest)
    def test_bad_partition(self):
        self.manifest['operations'][0]['dimensions'][0]['baseline']='not-present'
        with self.assertRaises(ValueError): forge.plan(self.manifest)
    def fixture(self,mode='RELEASE_REVIEW'):
        data=forge.ledger(mode); data.update(scope='synthetic test',owner='synthetic')
        for c in data['controls']: c.update(status='PASS',evidence=['synthetic fixture only'],timestamp='2026-12-02',environment='unit test')
        return data
    def test_unrun_blocks(self):
        data=forge.ledger('LOCAL'); data.update(scope='test',owner='test')
        self.assertTrue(forge.gate(data)['blocked'])
    def test_missing_control(self):
        data=self.fixture(); data['controls'].pop()
        with self.assertRaises(ValueError): forge.gate(data)
    def test_false_pass_rejected(self):
        data=self.fixture(); data['controls'][0]['evidence']=[]
        with self.assertRaises(ValueError): forge.gate(data)
    def test_na_needs_reason(self):
        data=self.fixture(); data['controls'][0]['status']='NA'
        with self.assertRaises(ValueError): forge.gate(data)
    def test_severity_immutable(self):
        data=self.fixture(); data['controls'][0]['severity']='P9'
        with self.assertRaises(ValueError): forge.gate(data)
    def test_local_deferral(self):
        data=self.fixture('LOCAL'); next(c for c in data['controls'] if c['id']=='L477').update(status='DEFERRED',reason='test',next_action='review',release_only=True)
        self.assertEqual(forge.gate(data)['verdict'],'LOCAL_COMPLETE_WITH_DEFERRALS')
        data['mode']='RELEASE_REVIEW'; self.assertTrue(forge.gate(data)['blocked'])
    def test_release_p2_acceptance(self):
        data=self.fixture(); c=next(c for c in data['controls'] if c['severity']=='P2'); c.update(status='FAIL',reason='test')
        self.assertTrue(forge.gate(data)['blocked']); c['risk_acceptance']='synthetic acceptance'; self.assertEqual(forge.gate(data)['verdict'],'RELEASE_LEDGER_ACCEPTABLE')
    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'output.json'; forge.write(p,{'x':1})
            with self.assertRaises(FileExistsError): forge.write(p,{'x':2})
    def test_structure(self): self.assertEqual(validate_package.validate(),[])

if __name__=='__main__': unittest.main()
