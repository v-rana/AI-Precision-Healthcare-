import dspy


class MedicationInfo(dspy.Signature):
    Medications : str = dspy.InputField(desc="A list of ONLY medications")

    Medication_names: list[str] = dspy.OutputField(desc="A list of medication names extracted")
    Medication_desc: list[str] = dspy.OutputField(desc="A list of medication short descriptions in respect to pharmacogenomics")


