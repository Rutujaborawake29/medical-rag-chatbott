#---------------------------------------------------------
from langchain_community.document_loaders import PyPDFLoader,CSVLoader,TextLoader
from pathlib import Path

Loader_map={
    ".pdf":PyPDFLoader,
    ".csv":CSVLoader,
    ".txt":TextLoader
}

def load_documents(data_folder="data"):

    all_docs=[]

    data_path=Path(data_folder)
    
    for file in data_path.iterdir():

        if not file.is_file():
            continue

        ext=file.suffix.lower()

        if ext not in Loader_map:
            print(f"File {file.name}(Unsupported Format)")
            continue

        try:
            loader_class = Loader_map[ext]
            loader = loader_class(str(file))
            docs = loader.load()

            all_docs.extend(docs)
            print(f"Loaded {file.name}")
        except Exception as e:
            print(f"Error loading {file.name}: {e}")

    return all_docs

if __name__ == "__main__":
    documents = load_documents()
    print(f"\nTotal Documents: {len(documents)}")