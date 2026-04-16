"""
skills.py — Extract skills from text using a comprehensive keyword database.
"""
import re

SKILLS_DB = {
    "python","java","javascript","typescript","c++","c#","go","golang",
    "rust","kotlin","swift","scala","r","ruby","php","bash","dart","haskell",
    "react","angular","vue","nextjs","svelte","django","flask","fastapi",
    "express","nodejs","spring","spring boot","rails","laravel","asp.net",
    "tailwind","bootstrap","jquery","gatsby",
    "sql","mysql","postgresql","sqlite","mongodb","redis","cassandra",
    "dynamodb","firebase","elasticsearch","oracle","neo4j","influxdb",
    "aws","azure","gcp","docker","kubernetes","terraform","ansible",
    "jenkins","github actions","helm","nginx","linux","unix",
    "machine learning","deep learning","nlp","computer vision",
    "tensorflow","pytorch","keras","scikit-learn","pandas","numpy",
    "matplotlib","seaborn","plotly","hugging face","bert","llm","gpt",
    "xgboost","lightgbm","opencv","data analysis","statistics",
    "feature engineering","mlops","apache spark","kafka","airflow",
    "git","github","gitlab","jira","agile","scrum","ci/cd",
    "rest api","graphql","grpc","microservices","serverless",
    "pytest","selenium","cypress","jest","unit testing",
    "android","ios","react native","flutter","xamarin",
    "figma","photoshop","ui/ux","wireframing","prototyping",
    "excel","tableau","power bi","looker","data visualization",
}

_LOWER_DB = {s.lower() for s in SKILLS_DB}

_FORMAT = {
    "javascript":"JavaScript","typescript":"TypeScript",
    "postgresql":"PostgreSQL","mongodb":"MongoDB",
    "dynamodb":"DynamoDB","firebase":"Firebase",
    "tensorflow":"TensorFlow","pytorch":"PyTorch",
    "scikit-learn":"Scikit-learn","github":"GitHub","gitlab":"GitLab",
    "graphql":"GraphQL","nodejs":"Node.js","nextjs":"Next.js",
    "fastapi":"FastAPI","xgboost":"XGBoost","opencv":"OpenCV",
    "golang":"Go","spring boot":"Spring Boot",
    "hugging face":"Hugging Face","aws":"AWS","gcp":"GCP",
    "sql":"SQL","nlp":"NLP","llm":"LLM","gpt":"GPT",
    "ci/cd":"CI/CD","rest api":"REST API","mlops":"MLOps",
    "grpc":"gRPC","ui/ux":"UI/UX","power bi":"Power BI",
}


def extract_skills(text: str) -> list[str]:
    if not text:
        return []
    text_lower = text.lower()
    found = set()
    for skill in _LOWER_DB:
        pattern = rf"\b{re.escape(skill)}\b" if len(skill) <= 4 else re.escape(skill)
        if re.search(pattern, text_lower):
            found.add(skill)
    return sorted([_FORMAT.get(s, s.title()) for s in found])