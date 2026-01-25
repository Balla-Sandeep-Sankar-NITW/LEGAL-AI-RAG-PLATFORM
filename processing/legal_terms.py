LEGAL_TERMS = {
    # Financial & Payments
    "indemnify": "means you must compensate the other party for any loss or damage.",
    "forfeited": "means permanently lost and cannot be recovered.",
    "non-refundable": "means the money will not be returned under any circumstances.",
    "liquidated damages": "is a fixed amount of money you must pay if you break the contract.",
    "arrears": "refers to money that is overdue and should have been paid earlier.",
    "consideration": "refers to the payment or value exchanged between parties.",
    "disbursement": "is the payment of money from a fund or account to cover expenses.",

    # Termination & Duration
    "arbitration": "means disputes are resolved privately instead of in a court.",
    "termination for convenience": "means one party can end the contract at any time for no reason.",
    "force majeure": "covers 'Acts of God' (like floods or wars) that excuse a party from performing.",
    "perpetuity": "means the agreement or right lasts forever.",
    "lock-in period": "is a fixed time during which you cannot terminate the agreement.",
    "ipso facto": "means a right is triggered automatically by the fact itself (e.g., filing for bankruptcy).",

    # Liability & Rights
    "liable": "means you are legally responsible for something.",
    "waiver": "means giving up a legal right or claim.",
    "severability": "means if one part of the contract is illegal, the rest remains valid.",
    "subrogation": "allows one party (usually an insurer) to step into your shoes to sue a third party.",
    "vicarious liability": "means an employer is responsible for the actions of their employees.",
    "exclusive jurisdiction": "means any lawsuit must happen in a specific city or court only.",
    "indemnity": "is a promise to pay for the other person's potential losses or legal fees.",

    # Property & Usage
    "encumbrance": "is a claim or mortgage against a property that limits its use.",
    "quiet enjoyment": "is the right to use a property without interference from the landlord.",
    "sublet": "means the tenant rents the property out to someone else.",
    "easement": "is the right to use someone else's land for a specific purpose (like a driveway).",
    "fiduciary": "is a person who is legally required to act in your best interest.",
    "covenant": "is a formal, binding promise to do or not do something.",

    # General Legal Latin/Jargon
    "pro rata": "means proportional (e.g., paying only for the days you actually lived there).",
    "mutatis mutandis": "means 'with the necessary changes' (staying the same but changing names/dates).",
    "bona fide": "means acting in good faith; honest and sincere.",
    "ad hoc": "means created for a specific purpose rather than for general use.",
    "caveat emptor": "means 'buyer beware'—the buyer is responsible for checking quality.",
    "non-compete": "prevents you from working for a competitor for a certain time.",
    "confidentiality": "is a legal requirement to keep specific information secret."
}

def explain_terms(text):
    explanations = []
    text_lower = text.lower()

    for term, meaning in LEGAL_TERMS.items():
        if term in text_lower:
            explanations.append(f"🔍 **{term.capitalize()}**: {meaning}")

    return explanations
