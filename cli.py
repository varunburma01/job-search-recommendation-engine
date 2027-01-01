import argparse,json
from fixtures import fixture_pages
from ingest import ingest
from search import JobSearch
p=argparse.ArgumentParser(description="Search fictional job fixtures with contextual ranking")
p.add_argument("query");p.add_argument("--skills",default="Python,SQL")
p.add_argument("--level",choices=["junior","mid","senior"],default="junior")
p.add_argument("--mode",choices=["remote","onsite","any"],default="remote")
p.add_argument("--salary",type=int,default=80000)
p.add_argument("--top",type=int,default=5)
args=p.parse_args()
jobs,_=ingest(fixture_pages())
engine=JobSearch(jobs)
hits=engine.rank(args.query,args.skills.split(","),args.level,args.mode,args.salary,k=max(1,args.top))
print(json.dumps([{"id":r["id"],"title":r["title"],"skills":r["skills"],"salary_min":r["salary_min"],"work_mode":r["work_mode"],"score":round(s,4)} for r,s in hits],indent=2))
