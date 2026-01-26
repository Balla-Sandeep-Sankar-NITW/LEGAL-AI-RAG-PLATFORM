import re

def split_into_clauses(text):
    """
    Split legal text into clauses.
    """
    # 1. Standardize whitespace
    text = re.sub(r'\s+', ' ', text).strip()

    # 2. The Updated Regex Pattern
    # This looks for a space followed by:
    # (Clause \d+) OR (\d+\.) OR ([a-z]\.) OR (\(\d+\))
    pattern = r'\s+(?=Clause\s+\d+|(?<!,)\d+\.\s+|[a-z]\.\s+|\(\d+\)\s+)'
    
    # 3. Split
    clauses = re.split(pattern, text)
    
    # 4. Clean up any empty strings
    return [c.strip() for c in clauses if len(c.strip()) > 5]
