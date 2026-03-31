# 🎭 NLP Sentiment Analyzer (Multi-Model Classification)

The **NLP Sentiment Analyzer** is a Machine Learning project that uses **Natural Language Processing (NLP)** techniques to analyze text and determine whether it expresses a **Positive** or **Negative** sentiment. This project is especially useful for beginners to understand the fundamentals of NLP and text classification.

---

## 🚀 Key Features

* **Text Vectorization:** Converts text into numerical data using `CountVectorizer` (Bag of Words).
* **Multiple Algorithms:** Compares different models such as Naive Bayes and Logistic Regression.
* **Accuracy Metrics:** Evaluates model performance using `accuracy_score`.
* **Interactive Testing:** Allows users to input custom sentences and get real-time predictions directly in the terminal.

---

## 📂 Project Structure

```text id="gk82jd"
NLP-Sentiment-Analyzer/
├── sentiment_analyzer.py   # Main Python script (training + prediction logic)
├── requirements.txt        # Required libraries (scikit-learn, pandas)
├── .gitignore              # Ignored files (venv, __pycache__)
└── README.md               # Project documentation
```

---

## 🛠️ Technologies Used

* **Python** – Core programming language
* **Scikit-learn** – Machine learning models and preprocessing
* **Pandas** – Data handling and manipulation
* **NumPy** – Numerical computations

---

## 🔧 Installation & Setup

### 1. Clone the Repository

```bash id="x92kd1"
git clone https://github.com/CodeWithTania/NLP-Sentiment-Analyzer.git
cd NLP-Sentiment-Analyzer
```

### 2. Create and Activate Virtual Environment

```bash id="lq8s2k"
python -m venv venv
```

Activate it:

* **Windows:**

```bash id="s8dj2k"
venv\Scripts\activate
```

* **Mac/Linux:**

```bash id="w82kd9"
source venv/bin/activate
```

### 3. Install Dependencies

```bash id="k29sld"
pip install -r requirements.txt
```

### 4. Run the Project

```bash id="p82kdl"
python sentiment_analyzer.py
```

---

## 📊 How It Works (NLP Pipeline)

The model follows these steps to analyze sentiment:

1. **Raw Text:** User provides input (e.g., *"I love this movie"*).
2. **Pre-processing:** Cleans the text (removing noise, tokenization).
3. **Vectorization:** Converts words into numerical representations using Bag of Words.
4. **Classification:** Uses trained models to predict whether the sentiment is Positive or Negative.

---

## 📌 Note

Ensure all required libraries are installed before running the project. You can modify or extend the dataset to improve model accuracy.

---

## ⭐ Contribution

Feel free to fork this repository and contribute by adding new models, improving accuracy, or enhancing the user interface.

---

## 📄 License

This project is open-source and available under the MIT License.


##DEVELOPED BY 

Tania Munawar

Python Developer / Ai engneerner 
