import importlib.util,math,pathlib,unittest,json
ROOT=pathlib.Path(__file__).resolve().parents[1]
def load(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/'src'/f'{name}.py')
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
coupon=load('coupon'); eda=load('eda')
class ResearchTests(unittest.TestCase):
    def test_auc_ties_and_order(self):
        self.assertEqual(coupon.auc([0,1],[.5,.5]),.5)
        self.assertEqual(coupon.auc([0,1],[0,1]),1)
        self.assertEqual(coupon.auc([0,1],[1,0]),0)
    def test_brier_and_logloss(self):
        m=coupon.evaluate([{'Y':'0'},{'Y':'1'}],lambda r:.5)
        self.assertEqual(m['brier'],.25);self.assertAlmostEqual(m['log_loss'],math.log(2))
    def test_profile_ignores_label(self):
        a={'coupon':'Coffee House','Y':'0'};b={'coupon':'Coffee House','Y':'1'}
        self.assertEqual(coupon.profile(a),coupon.profile(b))
        self.assertEqual(coupon.partition(coupon.profile(a)),coupon.partition(coupon.profile(b)))
    def test_unseen_coupon_backoff(self):
        fn,_=coupon.fit_coupon([{'coupon':'A','Y':'0'},{'coupon':'A','Y':'1'}],10)
        self.assertEqual(fn({'coupon':'B'}),.5)
    def test_quantile_interpolation(self):
        self.assertEqual(eda.quantile([0,10],.25),2.5)
        self.assertEqual(eda.quantile([5],.99),5)
    def test_safe_list_validation(self):
        self.assertEqual(eda.parse_list('[1, 2]'),[1,2])
        with self.assertRaises(ValueError):eda.parse_list("['1']")
        with self.assertRaises((ValueError,SyntaxError)):eda.parse_list("__import__('os').getcwd()")
    def test_recorded_results_consistency(self):
        m=json.loads((ROOT/'coupon/reports/metrics.json').read_text())
        self.assertEqual(sum(m['split_rows'].values()),m['n'])
        self.assertEqual(sum(x['n'] for x in m['groups']['coupon']),m['n'])
        self.assertEqual(sum(x['accepted'] for x in m['groups']['coupon']),m['accepted'])
        self.assertTrue(0<=m['test_coupon_baseline']['roc_auc']<=1)
if __name__=='__main__':unittest.main()
