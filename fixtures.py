"""Fictional postings and hand-authored test profiles, not company data."""
from datetime import date, timedelta
import json
from copy import deepcopy
AS_OF = date(2026,12,31)
# Jobs within each family deliberately use different titles, skills, descriptions and seniority.
FAMILIES = {
 "search": [
 ("Junior Search Engineer","Python,FAISS,SQL","Build vector indexes, relevance evaluation and semantic retrieval for documents.","junior","remote",105000),
 ("Information Retrieval Developer","Python,Elasticsearch,SQL","Improve document ranking, inverted indexes and query relevance.","junior","remote",98000),
 ("ML Relevance Engineer","Python,PyTorch,FAISS","Train embedding models, evaluate ranking and recommendation quality.","mid","onsite",155000),
 ("Search Platform Engineer","Java,Elasticsearch,Docker","Maintain distributed search indexing and backend reliability.","mid","remote",145000),
 ("Senior Search Architect","Java,Elasticsearch,Kubernetes","Lead search architecture at production scale.","senior","remote",210000),
 ("Search Marketing Analyst","Excel,SEO,SQL","Track paid search campaigns and marketing performance.","junior","remote",75000),
 ],
 "data": [
 ("Data Analyst I","SQL,Python,Tableau","Analyze customer data, build dashboards and report business metrics.","junior","remote",85000),
 ("Business Intelligence Associate","SQL,Power BI,Excel","Develop reporting dashboards and business data visualizations.","junior","remote",82000),
 ("Analytics Engineer","SQL,dbt,Python","Transform warehouse datasets and maintain analytical models.","mid","remote",130000),
 ("Data Engineer","Python,Spark,SQL","Build batch data pipelines and warehouse ingestion.","mid","onsite",140000),
 ("Senior Data Scientist","Python,R,PyTorch","Build predictive models and statistical experiments.","senior","remote",180000),
 ("Marketing Operations Assistant","Excel,CRM","Maintain campaign lists and reports.","junior","remote",65000),
 ],
 "ml": [
 ("Machine Learning Engineer I","Python,PyTorch,Scikit-learn","Train and evaluate supervised models and neural networks.","junior","remote",115000),
 ("Applied AI Associate","Python,Scikit-learn,NumPy","Build classification and regression models, compare validation metrics.","junior","onsite",100000),
 ("Machine Learning Platform Engineer","Python,Docker,AWS","Deploy and monitor inference services and model pipelines.","mid","remote",145000),
 ("Computer Vision Engineer","Python,PyTorch,OpenCV","Train image recognition and object detection models.","mid","onsite",150000),
 ("Senior ML Scientist","Python,PyTorch,Statistics","Develop research models and lead experiments.","senior","remote",205000),
 ("AI Product Coordinator","Excel,Product","Coordinate AI product releases and customer feedback.","junior","remote",75000),
 ],
 "agent": [
 ("Junior Generative AI Engineer","Python,LangChain,FAISS","Build LLM workflows, retrieval augmented generation and tool orchestration.","junior","remote",110000),
 ("Conversational AI Developer","Python,OpenAI API,JSON","Implement contextual assistants, API integrations and prompt evaluations.","junior","remote",99000),
 ("AI Automation Engineer","Python,LangChain,FastAPI","Orchestrate agents, retrieve documents and automate business tasks.","mid","onsite",145000),
 ("Knowledge Assistant Engineer","Python,FAISS,LangChain","Build document question answering and vector retrieval services.","mid","remote",140000),
 ("Senior Agentic AI Engineer","Python,LangGraph,AWS","Design autonomous agent systems and production orchestration.","senior","remote",205000),
 ("AI Content Specialist","Writing,SEO","Create editorial content with AI tools.","junior","remote",68000),
 ],
 "backend": [
 ("Junior Backend Developer","Python,FastAPI,SQL","Develop REST APIs, validate requests and query relational data.","junior","remote",98000),
 ("Software Engineer I","Java,Spring Boot,SQL","Build Java web services, REST endpoints and database access.","junior","onsite",105000),
 ("Backend Engineer","Python,Docker,PostgreSQL","Develop distributed web APIs and service reliability.","mid","remote",150000),
 ("Platform API Engineer","Java,Kubernetes,PostgreSQL","Maintain service infrastructure and scalable APIs.","mid","onsite",160000),
 ("Staff Backend Engineer","Go,Kubernetes,AWS","Lead service architecture and distributed systems.","senior","remote",220000),
 ("Technical Support Associate","SQL,Support","Troubleshoot customer tickets and software issues.","junior","remote",65000),
 ],
 "cloud": [
 ("Cloud Support Engineer I","AWS,Linux,Python","Monitor cloud infrastructure, automate support and solve incidents.","junior","remote",95000),
 ("Junior DevOps Engineer","Docker,Git,Python","Maintain continuous integration, containers and deployment scripts.","junior","remote",101000),
 ("Site Reliability Engineer","AWS,Kubernetes,Python","Improve observability, automation and service reliability.","mid","onsite",155000),
 ("Cloud Infrastructure Engineer","AWS,Terraform,Linux","Provision infrastructure and maintain deployment systems.","mid","remote",145000),
 ("Senior Cloud Architect","AWS,Terraform,Kubernetes","Design production cloud architecture and lead migration.","senior","remote",210000),
 ("IT Service Desk Associate","Support,Windows","Resolve employee device issues and account tickets.","junior","remote",70000),
 ],
 "security": [
 ("Junior Security Analyst","Python,SIEM,SQL","Triage security logs, investigate alerts and review incident evidence.","junior","remote",90000),
 ("Security Operations Associate","Linux,SIEM,Networking","Monitor alerts and analyze authentication events.","junior","remote",88000),
 ("Detection Engineer","Python,SIEM,SQL","Develop security detection pipelines and alert classifications.","mid","remote",148000),
 ("Cloud Security Engineer","AWS,Python,Networking","Review cloud access and monitor security configurations.","mid","onsite",155000),
 ("Senior Security Architect","AWS,Networking,Security","Lead security infrastructure and policy design.","senior","remote",200000),
 ("Compliance Coordinator","Excel,Documentation","Review process documentation and audit reports.","junior","remote",68000),
 ],
 "recs": [
 ("Recommendation Systems Engineer I","Python,PyTorch,SQL","Develop personalized content suggestions and ranking metrics.","junior","remote",117000),
 ("Personalization Developer","Python,Scikit-learn,SQL","Build content-based matching and evaluate recommendation relevance.","junior","remote",106000),
 ("Recommender ML Engineer","Python,PyTorch,FAISS","Model user interests, optimize retrieval and recommendation ranking.","mid","onsite",160000),
 ("Ranking Engineer","Python,Elasticsearch,SQL","Improve results relevance and retrieval for personalized listings.","mid","remote",150000),
 ("Senior Personalization Scientist","Python,PyTorch,Statistics","Design ranking experiments and recommendation research.","senior","remote",215000),
 ("Customer Success Specialist","CRM,Support","Help users discover product features and relevant services.","junior","remote",70000),
 ],
}
def rows():
    out=[]
    for i,(family, jobs) in enumerate(FAMILIES.items()):
        for n,(title,skills,desc,level,mode,pay) in enumerate(jobs):
            ident=f"{family}-{n+1}"
            employer=f"Example Company {i+1}-{n+1}"
            out.append({"id":ident,"title":title,"description":desc,
                "skills":skills.split(","),"seniority":level,"work_mode":mode,
                "location":"Cupertino, CA" if mode=="onsite" else "Remote, US",
                "salary_min":pay,"employer":employer,"source_type":"employer",
                "posted":(AS_OF-timedelta(days=1+(i+n)%12)).isoformat(),
                "expires":(AS_OF+timedelta(days=15+(i+n)%10)).isoformat(),
                "url":f"https://example.invalid/jobs/{ident}"})
    return out
def fixture_pages():
    records=rows()
    out=[(r["id"],r) for r in records]
    for r in records[::4]:
        duplicate=deepcopy(r); duplicate["url"]+="?source=copy"
        out.append(("duplicate-"+r["id"],duplicate))
    for i,r in enumerate(records[:6]):
        expired=deepcopy(r); expired["id"]=f"expired-{i}"; expired["expires"]=(AS_OF-timedelta(days=1)).isoformat()
        out.append((expired["id"],expired))
    for i,r in enumerate(records[6:10]):
        agency=deepcopy(r); agency["id"]=f"agency-{i}"; agency["source_type"]="agency"
        out.append((agency["id"],agency))
    for i,r in enumerate(records[10:14]):
        bad=deepcopy(r); bad["id"]=f"invalid-{i}"; bad.pop("title")
        out.append((bad["id"],bad))
    return [(name, '<html><script type="application/ld+json">'+json.dumps({"@type":"JobPosting",**r})+'</script></html>') for name,r in out]+[("broken-json",'<script type="application/ld+json">{oops</script>'),("missing-data","<html>No job metadata</html>")]
# Human-readable synthetic relevance judgments authored from the fictional descriptions.
# 2 = strong, 1 = adjacent, 0 = not relevant (omitted).
# Rank weights are fixed before evaluating, not fit to these queries.
PROFILES = [
 ("q01","vector indexing semantic document relevance",["Python","FAISS"],"junior","remote",90000,{"search-1":2,"search-2":1,"agent-1":1,"recs-1":1}),
 ("q02","personalized recommendation matching ranked results",["Python","Scikit-learn","SQL"],"junior","remote",100000,{"recs-1":2,"recs-2":2,"search-1":1}),
 ("q03","chatbot document question answering language model",["Python","LangChain","FAISS"],"junior","remote",95000,{"agent-1":2,"agent-2":2,"search-1":1}),
 ("q04","dashboard business metrics visualization",["SQL","Tableau","Excel"],"junior","remote",75000,{"data-1":2,"data-2":2}),
 ("q05","supervised classifier validation predictive modeling",["Python","PyTorch","Scikit-learn"],"junior","any",90000,{"ml-1":2,"ml-2":2,"recs-2":1}),
 ("q06","web service REST endpoints relational database",["Python","FastAPI","SQL"],"junior","remote",90000,{"backend-1":2}),
 ("q07","cloud deployment containers continuous integration",["Docker","Git","Python"],"junior","remote",85000,{"cloud-2":2,"cloud-1":1}),
 ("q08","triage alerts authentication incident logs",["Python","SIEM","SQL"],"junior","remote",80000,{"security-1":2,"security-2":2}),
 ("q09","document search ranking inverted index",["Java","Elasticsearch"],"mid","remote",130000,{"search-4":2,"recs-4":1}),
 ("q10","agent retrieval orchestration knowledge assistant",["Python","LangChain","FAISS"],"mid","any",130000,{"agent-3":2,"agent-4":2,"recs-3":1,"ml-3":1}),
 ("q11","cloud infrastructure provisioning reliability",["AWS","Terraform","Linux"],"mid","any",140000,{"cloud-4":2,"cloud-3":2,"ml-3":1,"security-4":1}),
 ("q12","data warehouse transformations and analytics models",["SQL","dbt","Python"],"mid","any",120000,{"data-3":2,"data-4":2}),
 ("q13","recommendation ranking personalized listings",["Python","PyTorch","FAISS"],"mid","any",140000,{"recs-3":2,"recs-4":2,"search-3":2,"agent-4":1}),
 ("q14","security alerts detection pipelines",["Python","SIEM","SQL"],"mid","remote",130000,{"security-3":2}),
 ("q15","java spring relational services rest endpoints",["Java","Spring Boot","SQL"],"junior","onsite",100000,{"backend-2":2}),
 ("q16","machine learning inference model deployment monitoring",["Python","Docker","AWS"],"mid","remote",140000,{"ml-3":2,"backend-3":1,"cloud-4":1}),
]
