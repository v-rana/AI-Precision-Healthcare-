import os
import dspy
import json
from pathlib import Path
import mlflow
import dspy
import sys
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)
key = os.getenv("OPENAI_API_KEY")

lm = dspy.LM("openai/gpt-4o-mini", api_key=key )
dspy.configure(lm=lm)

class ExtractGeneContext(dspy.Signature):
    patient_report: str = dspy.InputField(desc="this is text pharmacogenomic report of a patient")

    gene_variants: list[str] = dspy.OutputField(desc="a list of gene variants mentioned in the pdf file")
    additional_context: str = dspy.OutputField(desc="contains only the patient details and any other medical information related to patient")



