from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

def relevance_score(answer, job_desc):
    emb1 = model.encode(answer, convert_to_tensor=True)
    emb2 = model.encode(job_desc, convert_to_tensor=True)
    score = util.cos_sim(emb1, emb2)
    return float(score[0][0] * 100)