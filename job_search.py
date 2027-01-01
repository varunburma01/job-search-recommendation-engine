"""New AI-assisted job discovery/recommendation reconstruction.
Includes local TF-IDF retrieval, preference ranking, deduplication, and a review queue.
Synthetic jobs only; no live scraping or automated applications. Install scikit-learn.
Run python job_search.py. Previous benchmark scores are not asserted.
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

JOBS = [
    {"id":"1","title":"Junior AI Engineer","location":"Remote","text":"Python machine learning RAG model evaluation"},
    {"id":"2","title":"Software Engineer","location":"Portland","text":"JavaScript SQL API testing"},
    {"id":"3","title":"ML Engineer","location":"Seattle","text":"Python PyTorch classification telemetry"},
    {"id":"4","title":"Data Analyst","location":"Remote","text":"SQL dashboards reporting"},
    {"id":"1","title":"Junior AI Engineer","location":"Remote","text":"Python machine learning RAG model evaluation"},
]

def rank(query, preferred_location="Remote", jobs=JOBS):
    rows=list({j["id"]:j for j in jobs}.values())
    if not rows: return []
    corpus=[j["title"]+" "+j["text"] for j in rows]
    v=TfidfVectorizer(); vectors=v.fit_transform(corpus+[query]); sim=cosine_similarity(vectors[-1],vectors[:-1])[0]
    scored=[dict(j, score=round(float(.8*s+.2*(j["location"].lower()==preferred_location.lower())),4), status="needs human review") for j,s in zip(rows,sim)]
    return sorted(scored,key=lambda j:(-j["score"],j["id"]))

if __name__=="__main__":
    results=rank("Python machine learning RAG evaluation")
    assert len(results)==4 and results[0]["id"]=="1"
    for row in results: print(row)
