def generate_handoff_summary(
    persona,
    query,
    retrieved_docs
):

    document_names = list(
    set(
        doc.metadata.get("source", "Unknown")
        for doc in retrieved_docs
    )
    )

    summary = {
        "persona": persona,
        "issue": query,
        "documents_used": document_names,
        "attempted_steps": [
            "AI knowledge base search completed"
        ],
        "recommendation":
            "Human support review required"
    }

    return summary