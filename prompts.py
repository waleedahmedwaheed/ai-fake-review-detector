CLASSIFICATION_PROMPT = """
You are an expert fraud and NLP detection system.

Classify the following product review as one of:
- Likely Human
- Likely AI-Generated
- Likely Fake / Spam

Then explain briefly WHY.

Review:
{review}
"""
