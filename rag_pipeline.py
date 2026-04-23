def build_rag(pdf_paths):
    print("STEP 1: Loading documents")

    from utils.loader import load_documents
    from utils.splitter import split_docs
    from utils.embeddings import get_embeddings
    from utils.retriever import create_vectorstore, get_retriever

    all_docs = []

    for path in pdf_paths:
        print(f"Loading: {path}")
        docs = load_documents(path)
        print(f"Loaded {len(docs)} docs")

        split = split_docs(docs)
        print(f"Split into {len(split)} chunks")

        all_docs.extend(split)

    print("Creating embeddings...")
    embeddings = get_embeddings()

    print("Creating vectorstore...")
    vectorstore = create_vectorstore(all_docs, embeddings)

    print("Creating retriever...")
    retriever = get_retriever(vectorstore)

    print("RAG READY ✅")

    return retriever