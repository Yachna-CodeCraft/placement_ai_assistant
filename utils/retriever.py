from langchain_community.vectorstores import FAISS

def create_vectorstore(docs, embeddings):
    """
    Creates a FAISS vector database from documents.
    """
    vectorstore = FAISS.from_documents(docs, embeddings)
    return vectorstore


def get_retriever(vectorstore, k=3):
    """
    Creates a retriever from vectorstore.
    
    k = number of top similar chunks to retrieve
    """
    retriever = vectorstore.as_retriever(search_kwargs={"k": k})
    return retriever