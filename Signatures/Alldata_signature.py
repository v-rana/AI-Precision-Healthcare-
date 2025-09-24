import dspy 


class AllDataContext(dspy.Signature):
    user_basic_info: str = dspy.InputField(desc="Basic environmental details of the patient")
    gene_context: str = dspy.InputField(desc="Gene variants and additional medical context of the patient")
    medications: str = dspy.InputField(desc="A list of current medications of the patient")

    user_context: str = dspy.OutputField(desc="A comprehensive context combining user info, gene context, and medications")