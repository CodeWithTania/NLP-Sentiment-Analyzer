from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# --- STEP 1: Data Preparation ---
# Hum thora mazeed data add kar rahe hain taake model behtar seekhe
texts = [
    "I love this movie", "This film was great", "Amazing acting", "Fantastic story",
    "I hate this movie", "This film was terrible", "Worst acting ever", "Boring plot",
    "Best experience ever", "I enjoyed it a lot", "Not good at all", "Waste of money"
]

labels = [1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0]  # 1=Positive, 0=Negative

# --- STEP 2: Text to Numbers (Vectorization) ---
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

# --- STEP 3: Split Data ---
X_train, X_test, y_train, y_test = train_test_split(X, labels, test_size=0.2, random_state=42)

# --- STEP 4: Training Models ---
# 1. Naive Bayes
nb_model = MultinomialNB()
nb_model.fit(X_train, y_train)

# 2. Logistic Regression
lr_model = LogisticRegression()
lr_model.fit(X_train, y_train)

# --- STEP 5: Accuracy Check ---
nb_acc = accuracy_score(y_test, nb_model.predict(X_test))
lr_acc = accuracy_score(y_test, lr_model.predict(X_test))

print(f"--- Model Performance ---")
print(f"Naive Bayes Accuracy: {nb_acc * 100}%")
print(f"Logistic Regression Accuracy: {lr_acc * 100}%")
print("-" * 30)

# --- STEP 6: Real-time Testing (The Fun Part!) ---
def analyze_sentiment(user_text):
    # User ke text ko vector mein badalna
    sample = vectorizer.transform([user_text])
    
    # Prediction lena
    prediction = lr_model.predict(sample)[0]
    
    if prediction == 1:
        return " Positive Sentiment"
    else:
        return " Negative Sentiment"

# Loop taake aap baar baar test kar saken
print("\n--- Sentiment Analyzer ---")
while True:
    user_input = input("\nEnter a sentence (or type 'exit' to quit): ")
    if user_input.lower() == 'exit':
        break
    
    result = analyze_sentiment(user_input)
    print(f"Result: {result}")