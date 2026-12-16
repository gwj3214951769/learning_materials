from datasets import Dataset

data = {
    "question": ["什么是NDCG？", "RAG是什么？"],
    "answer": ["归一化折损累计增益", "检索增强生成"],
    "contexts": [["NDCG是..."], ["RAG是..."]],
}

ds = Dataset.from_dict(data)
print(ds)
print(ds[0])