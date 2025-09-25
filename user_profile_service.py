import os
from user_info_service import get_user_info
from medication_service import get_user_medications
from gene_context_service import get_gene_context
from alldata_service import generate_user_context

def get_user_profile(user_id: str) -> dict:
    """
    Aggregate all user details for profile display, including AllDataContext.
    Returns a dict with info, medications, gene context, and all_data_context.
    """
    info = get_user_info(user_id)
    medications = get_user_medications(user_id)
    gene_context = get_gene_context(user_id)
    # Only call AllDataContext if any data exists
    all_data_context = None
    if info or medications or (gene_context and isinstance(gene_context, dict) and (gene_context.get("gene_variants") or gene_context.get("additional_context"))):
        try:
            context_result = generate_user_context(user_id)
            if hasattr(context_result, "user_context"):
                all_data_context = context_result.user_context
            else:
                all_data_context = None
        except Exception:
            all_data_context = None
    return {
        "info": info,
        "medications": medications,
        "gene_context": gene_context,
        "all_data_context": all_data_context
    }
