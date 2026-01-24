

# Data Ingection

from langchain_core.documents import Document
from langchain_community.document_loaders import TextLoader
from langchain_community.document_loaders import DirectoryLoader
import os


doc = Document(page_content="This is a test document.",
                metadata={
                    "source": "example.txt",
                    "pages": "1",
                    "author": "John Doe",
                    "date_created": "2024-10-05",
                    }
                )

os.makedirs("../data/text_files", exist_ok=True)


sample_text = {
    "../data/text_files/python_intro.txt": """Python Programming Introduction
    Python is a versatile programming language that is widely used for web development, data analysis, artificial intelligence, and more.
    It is known for its readability and simplicity.
    Python is a popular, high-level, general-purpose programming language known for its clear, readable syntax and versatility. It was created by Guido van Rossum and first released in 1991. 
    Key Characteristics
    - Readability: Python's design philosophy emphasizes code readability, often using English keywords and relying on indentation rather than curly brackets to define code blocks.
    - Interpreted: Python is an interpreted language, meaning code can be executed line-by-line, which speeds up the edit-test-debug cycle.
    - Dynamically Typed: Programmers don't need to declare variable types explicitly, as Python determines them at runtime.
    - Object-Oriented: It fully supports object-oriented, procedural, and functional programming paradigms.
    - Extensive Libraries: Python boasts a vast standard library and numerous third-party modules and frameworks (like Django, Flask, NumPy, and TensorFlow) that simplify complex tasks across various fields.
    Open-Source & Cross-Platform: It is free to use, open-source, and runs on Windows, macOS, Linux, and other platforms.
    
    """,
    "../data/text_files/machine_learning.txt": """Machine Learning Basics
    Machine learning is a subset of artificial intelligence that focuses on building systems that can learn from and make decisions based on data.
    It involves algorithms that improve their performance as they are exposed to more data over time.
    Machine Learning Overview
    Machine learning (ML) is a branch of artificial intelligence (AI) that focuses on developing algorithms and statistical models that enable computers to perform specific tasks without explicit instructions. Instead, these systems learn from data and improve their performance over time.
    Key Concepts
    - Supervised Learning: Involves training a model on labeled data, where the inputs and corresponding outputs are known. Common algorithms include linear regression, decision trees, and support vector machines.
    - Unsupervised Learning: Involves training on unlabeled data, where the model must find patterns or structures. Common techniques include clustering and dimensionality reduction.
    - Reinforcement Learning: Involves training an agent to make decisions by rewarding desired behaviors and punishing undesired ones.

    """,
}

for file_path, content in sample_text.items():
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)

print("Sample text files created.")


loader = TextLoader("../data/text_files/python_intro.txt")
documents = loader.load()


# Directory Loader
directory_loader = DirectoryLoader(
    "../data/text_files",
    glob="**/*.txt",
    loader_cls=TextLoader,
    loader_kwargs={"encoding": "utf-8"},
    show_progress=False,
    )
documents = directory_loader.load()

print(documents)