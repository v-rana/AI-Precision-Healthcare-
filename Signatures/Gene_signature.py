import dspy

import mlflow




class ExtractGeneContext(dspy.Signature):
    patient_report: str = dspy.InputField(desc="this is text pharmacogenomic report of a patient")

    gene_variants: list[str] = dspy.OutputField(desc="a list of gene variants mentioned in the pdf file")
    additional_context: str = dspy.OutputField(desc="only contains medical relevant context from the pdf file")



