RISK_SEVERITY = {
    "Deposit Risk": "HIGH",
    "Eviction Risk": "HIGH",
    "Liability Risk": "HIGH",
    "Financial Penalty Risk": "MEDIUM",
    "Rights Waiver Risk": "MEDIUM"
}

def detect_risks(clause):
    clause_lower = clause.lower()
    detected = []

    RISK_RULES = {
        "Deposit Risk": [
            "non-refundable", "non refundable", "no refund", "forfeited", 
            "deducted for painting", "cleaning charges", "security deposit balance"
        ],
        "Eviction Risk": [
            "without notice", "without prior notice", "sole discretion", 
            "immediate vacation", "unilateral termination", "summarily evicted"
        ],
        "Liability Risk": [
            "indemnify", "hold harmless", "all losses", "at your own risk", 
            "vicarious liability", "tenant's sole responsibility", "indemnity bond"
        ],
        "Financial Penalty Risk": [
            "penalty", "per day", "late payment", "compound interest", 
            "liquidated damages", "administrative fee", "bounced cheque charges"
        ],
        "Rights Waiver Risk": [
            "waives the right", "arbitration", "no court of law", 
            "exclusive jurisdiction", "relinquishes", "not challengeable"
        ],
        "Time & Deadline Risk": [
            "due date", "time is of the essence", "by the 5th of each month", 
            "grace period", "strictly on or before", "failure to pay within",
            "deadline for payment", "fixed term"
        ],
        "Notice & Renewal Risk": [
            "automatic renewal", "evergreen clause", "lock-in period", 
            "minimum stay", "notice period", "short notice", "advance notice"
        ],
        "Hidden Cost & Utility Risk": [
            "pro rata", "maintenance charges", "incidental expenses", 
            "additional costs", "market rate", "standard inflation"
        ],
        "Damage & Repair Risk": [
            "as-is condition", "wear and tear excluded", "structural damage", 
            "tenant's expense", "restore to original state"
        ]
    }

    for risk, keywords in RISK_RULES.items():
        for k in keywords:
            if k in clause_lower:
                detected.append({
                    "type": risk,
                    "severity": RISK_SEVERITY[risk]
                })
                break

    return detected
