import os

DATA_FOLDER = "data/raw"

def load_documents():

    documents = []

    for file_name in os.listdir(DATA_FOLDER):

        file_path = os.path.join(DATA_FOLDER, file_name)

        with open(file_path, "r", encoding="utf-8") as file:

            content = file.read()

            documents.append({
                "file_name": file_name,
                "content": content
            })

    return documents