def classify_document(text):
    """
    Classify the type of legal document with expanded categories.
    """
    text_lower = text.lower()

    # 1. Government Circulars / Official Gazettes
    if any(word in text_lower for word in [
        "ministry", "government of india", "circular", "office memorandum",
        "notification", "corrigendum", "gazette", "issued by", "public notice"
    ]):
        return "Government Circular / Notification"

    # 2. Rental & Real Estate
    if any(word in text_lower for word in [
        "tenant", "landlord", "rent agreement", "lease agreement", "security deposit",
        "licensee", "licensor", "maintenance charges", "premises", "sub-letting"
    ]):
        return "Rental / Lease Agreement"

    # 3. Criminal Law / Police Records
    if any(word in text_lower for word in [
        "fir", "complainant", "accused", "ipc", "crpc", "bns", "bnss",
        "police station", "offence", "cognizable", "charge sheet", "bail"
    ]):
        return "First Information Report (FIR) / Criminal Record"

    # 4. Court Documents & Litigation
    if any(word in text_lower for word in [
        "court", "judge", "bench", "order", "petition", "writ", "respondent", 
        "appellant", "plaintiff", "defendant", "vakalatnama", "suo motu", "affidavit"
    ]):
        return "Court Order / Judgment / Legal Petition"

    # 5. Employment & HR
    if any(word in text_lower for word in [
        "employee", "employer", "offer letter", "non-compete", "probation",
        "termination", "severance", "remuneration", "confidentiality agreement",
        "contract of employment", "appointment letter"
    ]):
        return "Employment Agreement"

    # 6. Power of Attorney (PoA)
    if any(word in text_lower for word in [
        "power of attorney", "constituted attorney", "donnee", "donor",
        "executant", "authorize and appoint", "lawful attorney"
    ]):
        return "Power of Attorney"

    # 7. Sale & Transfer of Property
    if any(word in text_lower for word in [
        "sale deed", "conveyance deed", "transfer of rights", "vendee", "vendor",
        "consideration amount", "schedule of property", "possession letter"
    ]):
        return "Property Sale / Transfer Deed"

    # 8. Affidavits & Declarations
    if any(word in text_lower for word in [
        "solemnly affirm", "oath", "deponent", "notary public", 
        "declaration", "sworn before me"
    ]):
        return "Affidavit / Sworn Declaration"

    return "General Legal Document"