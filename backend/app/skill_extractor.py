import re
from sklearn.feature_extraction.text import TfidfVectorizer

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s+#.]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text

def jobSkill(text):
    """
    Extract skills dynamically from Job Description using TF-IDF
    """

    text = clean_text(text)

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1,2),
        max_features=40
    )

    tfidf = vectorizer.fit_transform([text])
    skills = vectorizer.get_feature_names_out()

    # 🚀 FILTER GARBAGE TOKENS
    final_skills = []
    for skill in skills:
        skill = skill.strip()

        # remove small / numeric / symbols
        if len(skill) < 3:
            continue
        if skill.isnumeric():
            continue
        if re.match(r'^[^a-zA-Z]+$', skill):
            continue

        final_skills.append(skill)

    return list(set(final_skills))
