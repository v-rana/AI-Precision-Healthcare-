import dspy
from Signatures.Alldata_signature import AllDataContext
from user_info_service import get_user_info
from gene_context_service import get_gene_context
from medication_service import get_user_medications

def generate_user_context(user_id: str):
    """
    Service function to fetch all available user data and use dspy Predict with AllDataContext to get user context.
    """
    user_info = get_user_info(user_id)
    medications = get_user_medications(user_id)
    gene_context = get_gene_context(user_id)
    predictor = dspy.Predict(AllDataContext)
    input_data = {
        "user_basic_info": user_info,
        "medications": medications,
        "gene_context": gene_context
    }
    result = predictor(**input_data)
    return result


# Example usage