import streamlit as st
from transformers import pipeline

@st.cache_resource
def load_simplifier_model():
    return pipeline(
        "summarization",
        model="facebook/bart-large-cnn"
    )

simplifier_model = load_simplifier_model()

def simplify_clause(text):
    """
    Handles long legal texts by splitting them into chunks, 
    simplifying each chunk, and merging the results.
    """
    try:
        # BART's limit is ~1024 tokens. We split by roughly 600 words to be safe.
        max_words = 600 
        words = text.split()
        
        if len(words) > max_words:
            # Chunking Logic: Split text into parts
            chunks = [" ".join(words[i : i + max_words]) for i in range(0, len(words), max_words)]
            summaries = []
            
            for chunk in chunks:
                # Process each part individually
                res = simplifier_model(
                    f"simplify: {chunk}",
                    max_length=150, 
                    min_length=40,
                    do_sample=False,
                    repetition_penalty=2.5
                )
                summaries.append(res[0]["summary_text"].strip())
            
            # Combine all summaries into one long explanation
            summary = " ".join(summaries)
        else:
            # Standard single-pass simplification for shorter text
            result = simplifier_model(
                f"simplify: {text}",
                max_length=150,
                min_length=40,
                do_sample=False,
                repetition_penalty=2.5
            )
            summary = result[0]["summary_text"].strip()

        # CLEANUP LOGIC: Ensure it ends with a full sentence
        if not summary.endswith(('.', '!', '?')):
            last_period = summary.rfind('.')
            if last_period != -1:
                summary = summary[:last_period + 1]
            else:
                summary += "..."

        return summary
    except Exception as e:
        return f"⚠️ Error: {str(e)}"