import dspy


class MedicationInfo(dspy.Signature):
    """Get only medication info else nothing"""
    Medications : str = dspy.InputField(desc="A list of ONLY medications")

    Medication_names: list[str] = dspy.OutputField(desc="A list of medication names extracted")
    Medication_desc: list[str] = dspy.OutputField(desc="A list of medication short descriptions in respect to pharmacogenomics,mapping to the medication names")


