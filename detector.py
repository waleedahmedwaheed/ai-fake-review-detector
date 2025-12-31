import os
from openai import OpenAI
from prompts import CLASSIFICATION_PROMPT

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def detect_fake_review(review: str):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": CLASSIFICATION_PROMPT.format(review=review)}
        ],
        temperature=0.1,
    )

    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    with open("sample_reviews.txt", "r", encoding="utf-8") as f:
        reviews = f.readlines()

    for i, review in enumerate(reviews, start=1):
        print(f"\n📝 Review {i}:")
        print(review.strip())
        print("\n🔍 Analysis:")
        print(detect_fake_review(review))
