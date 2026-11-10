import matplotlib.pyplot as plt
import pandas as pd

text = """Python is one of the most popular programming languages in the world today. It is widely used in various fields, including web development, data analysis, artificial intelligence, machine learning, and automation. One of the main reasons for its popularity is its simplicity and readability. The syntax of Python is designed to be intuitive and easy to understand, making it an excellent choice for beginners who are just starting to learn how to code. Furthermore, Python has a massive ecosystem of libraries and frameworks that extend its capabilities. For data scientists and analysts, libraries such as Pandas, NumPy, and Matplotlib are essential tools. Pandas provides powerful data structures like DataFrames, which make it easy to manipulate and analyze structured data. NumPy offers support for large multi-dimensional arrays and matrices, along with a collection of mathematical functions to operate on these arrays. Matplotlib is a plotting library that allows users to create a wide variety of static, animated, and interactive visualizations. When working with text data, Python also shines. Natural Language Processing, or NLP, is a subfield of artificial intelligence that focuses on the interaction between computers and human language. Python offers excellent libraries for NLP, such as NLTK and spaCy. These tools allow developers to perform tasks like tokenization, stemming, lemmatization, and sentiment analysis. In this specific exercise, the goal is to analyze the frequency of each word in a given text and visualize the results. Finding the frequency of words is a fundamental step in many text analysis pipelines. By counting how often each word appears, we can gain insights into the main topics and themes of the text. Once the word frequencies are calculated, visual tools like line plots or bar charts can be used to present the most common words clearly. Creating a line plot to show the thirty most common words helps in quickly identifying the dominant vocabulary used in the text. This combination of data processing and visualization highlights the core strengths of Python as a versatile programming language."""

clean_text = (
    text.lower().replace(".", "").replace(",", "").replace("(", "").replace(")", "")
)
top_30 = pd.Series(clean_text.split()).value_counts().head(30)

plt.figure(figsize=(13, 5))
plt.plot(top_30.index, top_30.values, marker="o", color="teal", alpha=0.7)

plt.title("Bai 3")
plt.xlabel("Words")
plt.ylabel("Frequency")
plt.xticks(rotation=45, ha="right")
plt.grid(True, linestyle="--", alpha=0.4)

plt.tight_layout()
plt.show()
