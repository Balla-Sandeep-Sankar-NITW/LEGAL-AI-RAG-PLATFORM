def is_legal_document(text):
    legal_keywords = [
        # Your Original List
        "hereby", "whereas", "shall", "agreement", "party", "tenant", 
        "landlord", "court", "section", "act", "fir", "penalty", 
        "liability", "lease",

        # Formal Procedural Terms (The "Legalese")
        "heretofore", "thereinafter", "notwithstanding", "forthwith", 
        "pursuant", "aforementioned", "provision", "clause", "stipulation",
        "amendment", "addendum", "annexure", "execution", "witnesseth",

        # Financial & Damages
        "indemnity", "forfeiture", "liquidated", "consideration", "arrears", 
        "encumbrance", "security", "guarantee", "reimbursement", "premium", 
        "damages", "compensation", "default", "interest",

        # Rights & Responsibilities
        "covenant", "obligation", "waiver", "warranty", "representation", 
        "consent", "discretion", "exclusive", "jurisdiction", "venue", 
        "compliance", "statute", "regulation", "breach",

        # Property & Possession
        "possession", "eviction", "subletting", "easement", "conveyance", 
        "assignment", "encroachment", "occupancy", "maintenance", "utility",

        # Dispute Resolution
        "arbitration", "mediation", "litigation", "tribunal", "decree", 
        "injunction", "summons", "affidavit", "testimony", "notary",
        "appeal", "judgment", "settlement"
    ]

    text_lower = text.lower()
    hits = sum(1 for word in legal_keywords if word in text_lower)

    return hits >= 3   # threshold
