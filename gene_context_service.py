import os

import dspy
import mlflow
import dspy
import sys

from Signatures.Gene_signature import ExtractGeneContext
from pdf_related.pdf_ingestion import get_pdf_content

project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)
key = os.getenv("OPENAI_API_KEY")

lm = dspy.LM("openai/gpt-4o-mini", api_key=key )
dspy.configure(lm=lm)

def gene_context_generation(pdf_path: str) -> dict:
    pdf_text = get_pdf_content(pdf_path)

    extractorAgent = dspy.ChainOfThought(ExtractGeneContext)
    result = extractorAgent(patient_report=pdf_text)

    output = {
        "gene_variants": result.gene_variants,
        "additional_context": result.additional_context
    }
    return output

def store_gene_context(pdf_path: str, user_id: str) -> str:
    """
    Uses PDFExtractor to extract gene context from a PDF and stores the result as gene_context.txt in the user's folder.
    """
 
    output = gene_context_generation(pdf_path)

    # Store result in user folder
    user_dir = os.path.join("data", "user", str(user_id))
    os.makedirs(user_dir, exist_ok=True)
    out_path = os.path.join(user_dir, "gene_context.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(str(output))
    return out_path

def get_gene_context(user_id: str) -> str:
    """
    Retrieve gene context from gene_context.txt in the user's folder.
    """
    user_dir = os.path.join("data", "user", str(user_id))
    gene_context_path = os.path.join(user_dir, "gene_context.txt")
    if os.path.exists(gene_context_path):
        with open(gene_context_path, "r", encoding="utf-8") as f:
            return f.read()
    return ""
