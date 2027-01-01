"""Structured job metadata extraction from local HTML fixtures only."""
from html.parser import HTMLParser
from datetime import date
import json
from collections import Counter
from urllib.parse import urlsplit
from fixtures import AS_OF
class JSONLDScripts(HTMLParser):
    def __init__(self):
        super().__init__(); self.active=False; self.parts=[]; self.scripts=[]
    def handle_starttag(self,tag,attrs):
        if tag=="script" and dict(attrs).get("type")=="application/ld+json":
            self.active=True; self.parts=[]
    def handle_data(self,data):
        if self.active:self.parts.append(data)
    def handle_endtag(self,tag):
        if tag=="script" and self.active:
            self.scripts.append("".join(self.parts)); self.active=False

def extract(html):
    parser=JSONLDScripts(); parser.feed(html)
    for item in parser.scripts:
        try: raw=json.loads(item)
        except json.JSONDecodeError: continue
        if isinstance(raw,dict) and raw.get("@type")=="JobPosting":return raw
    return None

def normalize(r,as_of=AS_OF):
    if not isinstance(r, dict) or not r:return None,"invalid"
    required=("id","title","description","employer","skills","seniority","work_mode","location","salary_min","source_type","posted","expires","url")
    if any(k not in r for k in required):return None,"invalid"
    try:
        if any(not isinstance(r[k],str) or not r[k].strip() for k in required if k not in ("skills","salary_min")):
            raise ValueError()
        if not isinstance(r["skills"],list) or not all(isinstance(x,str) and x.strip() for x in r["skills"]):raise ValueError()
        posted=date.fromisoformat(r["posted"]); expires=date.fromisoformat(r["expires"])
        if posted>as_of or expires<posted or r["seniority"] not in {"junior","mid","senior"} or r["work_mode"] not in {"remote","onsite","hybrid"}:raise ValueError()
        if type(r["salary_min"]) is not int or r["salary_min"]<1:raise ValueError()
        url=urlsplit(r["url"])
        if url.scheme!="https" or not url.hostname or url.username is not None or url.password is not None:
            raise ValueError()
        _ = url.port  # Reject malformed port values.
    except (ValueError,TypeError,AttributeError):return None,"invalid"
    if expires<as_of:return None,"expired"
    if r["source_type"]!="employer":return None,"non_employer"
    d={k:r[k].strip() if isinstance(r[k],str) else r[k] for k in required}
    d["skills"]=sorted(set(x.strip().lower() for x in d["skills"]))
    d["url"]=url._replace(query="",fragment="").geturl()
    return d,"valid"

def ingest(pages,as_of=AS_OF):
    counts=Counter(); seen=set(); jobs=[]
    for _,html in pages:
        counts["input"]+=1
        row,status=normalize(extract(html),as_of)
        if status!="valid":
            counts[status]+=1;continue
        # Fingerprint intentionally scoped to same employer and posting ID.
        fingerprint=(row["employer"].casefold(),row["id"].casefold())
        if fingerprint in seen:
            counts["duplicate"]+=1;continue
        seen.add(fingerprint);jobs.append(row);counts["accepted"]+=1
    return jobs,dict(counts)
