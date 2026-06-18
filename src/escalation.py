def should_escalate(query, retrieved_docs):

    query_lower = query.lower()

    escalation_keywords = [
        "refund",
        "legal",
        "lawsuit",
        "billing dispute",
        "account hacked",
        "fraud"
    ]

    for keyword in escalation_keywords:
        if keyword in query_lower:
            return True

    if len(retrieved_docs) == 0:
        return True

    return False