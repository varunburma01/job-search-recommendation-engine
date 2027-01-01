"""Local TF-IDF vector retrieval + profile-aware ranking; no personal data."""
from datetime import date
import numpy as np
try:
    import faiss
except ImportError:
    faiss = None
from sklearn.feature_extraction.text import TfidfVectorizer
from fixtures import AS_OF

class JobSearch:
    def __init__(self,jobs):
        self.jobs=list(jobs)
        jobs=self.jobs
        if not jobs:
            return
        docs=[f'{r["title"]} {r["description"]} {" ".join(r["skills"])}' for r in jobs]
        self.vectorizer=TfidfVectorizer(ngram_range=(1,2),stop_words="english",sublinear_tf=True)
        self.matrix=np.ascontiguousarray(self.vectorizer.fit_transform(docs).toarray(),dtype=np.float32)
        self.index=faiss.IndexFlatIP(self.matrix.shape[1]) if faiss is not None else None
        if self.index is not None: self.index.add(self.matrix)
        self.title_vectorizer=TfidfVectorizer(stop_words="english")
        self.titles=self.title_vectorizer.fit_transform([r["title"] for r in jobs])
    def eligible(self,job,level,mode,pay):
        return job["seniority"]==level and (mode=="any" or job["work_mode"]==mode) and job["salary_min"]>=pay
    def rank(self,query,skills,level,mode,min_salary,k=5,baseline=False):
        if type(k) is not int or k < 0:
            raise ValueError("k must be a nonnegative integer")
        if not k or not self.jobs:
            return []
        eligible=[i for i,row in enumerate(self.jobs) if self.eligible(row,level,mode,min_salary)]
        if not eligible:return []
        if baseline:
            # Same hard constraints as contextual ranker; title-only cosine.
            x=self.title_vectorizer.transform([query])
            scores=(self.titles@x.T).toarray().ravel()
            ranked=sorted(eligible,key=lambda i:(-float(scores[i]),self.jobs[i]["id"]))
            return [(self.jobs[i],float(scores[i])) for i in ranked[:k]]
        # All 48 entries searched in evaluation to avoid approximate-recall bias.
        query_text=query+" "+" ".join(skills)
        vector=np.ascontiguousarray(self.vectorizer.transform([query_text]).toarray(),dtype=np.float32)
        if self.index is not None:
            values,indices=self.index.search(vector,len(self.jobs))
            similarity=dict(zip(map(int,indices[0]),map(float,values[0])))
        else:
            similarity={i:float(score) for i,score in enumerate(self.matrix @ vector[0])}
        profile=set(s.strip().lower() for s in skills)
        def score(i):
            row=self.jobs[i]
            coverage=len(profile.intersection(row["skills"]))/max(1,len(profile))
            age=max(0,(AS_OF-date.fromisoformat(row["posted"])).days)
            freshness=1/(1+age/14)
            return .75*similarity[i]+.22*coverage+.03*freshness
        ranked=sorted(eligible,key=lambda i:(-score(i),self.jobs[i]["id"]))
        return [(self.jobs[i],score(i)) for i in ranked[:k]]
