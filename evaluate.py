import json, math,time
from pathlib import Path
from fixtures import fixture_pages, PROFILES
from ingest import ingest
from search import JobSearch

def measures(ids,qrels,k=5):
    gains=[qrels.get(i,0) for i in ids[:k]]
    dcg=sum((2**g-1)/math.log2(i+2) for i,g in enumerate(gains))
    ideal=sum((2**g-1)/math.log2(i+2) for i,g in enumerate(sorted(qrels.values(),reverse=True)[:k]))
    return {"ndcg_at_5":dcg/ideal if ideal else 0,"recall_at_5":sum(g>0 for g in gains)/len(qrels),
        "mrr_at_5":next((1/(i+1) for i,g in enumerate(gains) if g>0),0)}
def main():
    jobs,counts=ingest(fixture_pages())
    engine=JobSearch(jobs); results=[]; latencies=[]; total=0; violations=0
    for ident,query,skills,level,mode,salary,labels in PROFILES:
        row={"id":ident,"query":query,"skills":skills,"level":level,"mode":mode,"min_salary":salary,"qrels":labels}
        # Assert the judged-relevant records satisfy the profile's eligibility rules.
        assert all(engine.eligible(j,level,mode,salary) for j in jobs if j["id"] in labels)
        for kind in ("baseline","context"):
            start=time.perf_counter()
            hits=engine.rank(query,skills,level,mode,salary,baseline=kind=="baseline")
            elapsed=(time.perf_counter()-start)*1000
            row[kind]={"ids":[j["id"] for j,_ in hits],**measures([j["id"] for j,_ in hits],labels)}
            if kind=="context":
                latencies.append(elapsed);total+=len(hits)
                violations+=sum(not engine.eligible(j,level,mode,salary) for j,_ in hits)
        results.append(row)
    metrics={"dataset":"authored fictional postings, local HTML only","ingestion":counts,
        "profiles":len(PROFILES),"indexed_postings":len(jobs),"ranked_results_checked":total,"constraint_violations":violations,
        "mean_context_local_ms":sum(latencies)/len(latencies)}
    for kind in ("baseline","context"):
        metrics[kind]={m:sum(r[kind][m] for r in results)/len(results) for m in ("ndcg_at_5","recall_at_5","mrr_at_5")}
    out=Path(__file__).parent/"results";out.mkdir(exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2)+"\n")
    (out/"ranking_results.json").write_text(json.dumps(results,indent=2)+"\n")
    (out/"normalized_jobs.json").write_text(json.dumps(jobs,indent=2)+"\n")
    print(json.dumps(metrics,indent=2))
if __name__=="__main__":main()
