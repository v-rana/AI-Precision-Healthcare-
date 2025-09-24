
from langchain_community.document_loaders import PyPDFLoader

def get_pdf_content(file_path: str) -> str:
    """
    Loads a PDF and returns its entire content as a string.
    """
    loader = PyPDFLoader(file_path, mode="single",
        pages_delimiter="\n-------THIS IS A CUSTOM END OF PAGE-------\n")
    docs = loader.load()
    # Concatenate all page contents
    return "\n".join(doc.page_content for doc in docs)
