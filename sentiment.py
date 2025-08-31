import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

# This downloads a pre-trained model for analyzing sentiment.
# It might open a small window showing the download progress.
# After running this script once, you can comment this line out by adding a # at the start.
nltk.download('vader_lexicon')

# Create the analyzer tool
sia = SentimentIntensityAnalyzer()

# Some sample customer reviews
reviews = [
    "This product is absolutely fantastic! I love it.",
    "The shipping was late and the box was damaged.",
    "It's an okay product, not great but not bad either.",
    "The item was delivered on time.",
    "I will never buy from this company again. Awful experience."
]

print("--- Analyzing Customer Review Sentiments ---\n")

# Analyze each review and print the result
for sentence in reviews:
    scores = sia.polarity_scores(sentence)
    compound_score = scores['compound']
    
    sentiment = ""
    if compound_score >= 0.05:
        sentiment = "Positive 👍"
    elif compound_score <= -0.05:
        sentiment = "Negative 👎"
    else:
        sentiment = "Neutral 😐"
    
    print(f"Review: '{sentence}'")
    print(f"Sentiment: {sentiment}\n")