import os

def load_documents(base_path):
    documents = {}
    for root, dirs, files in os.walk(base_path):
        for file in files:
            documents.setdefault(root, []).append(os.path.join(root, file))
    return documents
