from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_docs(documents):
    """
    Splits documents into smaller chunks for better retrieval.
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=100
    )
    
    chunks = splitter.split_documents(documents)
    return chunks