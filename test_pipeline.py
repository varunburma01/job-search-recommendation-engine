import unittest
from copy import deepcopy
from fixtures import rows, fixture_pages, PROFILES, AS_OF
from ingest import ingest, extract, normalize
from search import JobSearch
from evaluate import measures
class PipelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.jobs,cls.counts=ingest(fixture_pages())
        cls.search=JobSearch(cls.jobs)
    def test_total_input(self):
        self.assertEqual(self.counts["input"],76)
    def test_accepted(self):
        self.assertEqual(self.counts["accepted"],48)
    def test_duplicates(self):
        self.assertEqual(self.counts["duplicate"],12)
        self.assertEqual(len({(r["employer"],r["id"]) for r in self.jobs}),48)
    def test_expired(self):
        self.assertEqual(self.counts["expired"],6)
    def test_agencies(self):
        self.assertEqual(self.counts["non_employer"],4)
    def test_invalid(self):
        self.assertEqual(self.counts["invalid"],6)
    def test_count_reconciliation(self):
        self.assertEqual(sum(v for k,v in self.counts.items() if k!="input"),self.counts["input"])
    def test_malformed_json(self):
        self.assertIsNone(extract('<script type="application/ld+json">{bad</script>'))
    def test_missing_metadata(self):
        self.assertIsNone(extract("<html>empty</html>"))
    def test_invalid_salary(self):
        row=deepcopy(rows()[0]);row["salary_min"]=-1
        self.assertEqual(normalize(row)[1],"invalid")
    def test_url_normalization(self):
        row=deepcopy(rows()[0]);row["url"]+="?tracking=1#section"
        normalized,status=normalize(row)
        self.assertEqual(status,"valid");self.assertNotIn("?",normalized["url"])
        self.assertNotIn("#",normalized["url"])
    def test_skills_normalized(self):
        self.assertTrue(all(s==s.lower() for r in self.jobs for s in r["skills"]))
    def test_filter_constraints(self):
        for _,q,skills,level,mode,pay,_ in PROFILES:
            for base in [False,True]:
                with self.subTest(q=q,baseline=base):
                    for r,_ in self.search.rank(q,skills,level,mode,pay,baseline=base):
                        self.assertTrue(self.search.eligible(r,level,mode,pay))
    def test_no_results(self):
        self.assertEqual(self.search.rank("data",["SQL"],"junior","remote",1000000),[])
    def test_rank_unique(self):
        for _,q,skills,level,mode,pay,_ in PROFILES:
            hits=self.search.rank(q,skills,level,mode,pay)
            self.assertEqual(len(set(r["id"] for r,_ in hits)),len(hits))
    def test_rank_limit(self):
        self.assertLessEqual(len(self.search.rank("python",["Python"],"junior","remote",70000,k=3)),3)
    def test_perfect_metrics(self):
        metrics=measures(["a","b","c"],{"a":2,"b":1})
        self.assertEqual(metrics,{"ndcg_at_5":1,"recall_at_5":1,"mrr_at_5":1})
    def test_rank_determinism(self):
        a=self.search.rank("python job",["Python"],"junior","remote",75000)
        b=self.search.rank("python job",["Python"],"junior","remote",75000)
        self.assertEqual(a,b)
    def test_empty_index(self):
        self.assertEqual(JobSearch([]).rank("python", [], "junior", "any", 0), [])
    def test_zero_and_negative_limit(self):
        self.assertEqual(self.search.rank("python", [], "junior", "any", 0, k=0), [])
        with self.assertRaises(ValueError): self.search.rank("python", [], "junior", "any", 0, k=-1)
    def test_non_dict_input(self):
        self.assertEqual(normalize(123), (None,"invalid"))
    def test_url_credentials_rejected(self):
        row=deepcopy(rows()[0]); row["url"]="https://demo:example@example.invalid/job"
        self.assertEqual(normalize(row)[1],"invalid")
    def test_invalid_port(self):
        row=deepcopy(rows()[0]); row["url"]="https://example.invalid:notaport/job"
        self.assertEqual(normalize(row)[1],"invalid")
if __name__=="__main__":unittest.main(verbosity=2)
