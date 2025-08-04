
# AI-Powered Quiz Generator

A web application built with Streamlit and powered by the Google Gemini 2.5 Pro API that generates personalized quizzes from a given text. This project serves as an interactive learning assistant, allowing users to study a topic and then test their knowledge with AI-generated questions.

## 🚀 Features

* **Dynamic Quiz Generation:** Creates unique quizzes on-demand directly from a provided learning text.
* **Multiple Question Types:** Generates a mix of multiple-choice (MCQ) and short-answer questions.
* **Interactive UI:** A clean, user-friendly interface built with Streamlit.
* **Instant Feedback:** Provides an immediate score and a detailed, question-by-question breakdown of the user's performance.
* **API-Powered:** Leverages the power and reliability of the Google Gemini 2.5 Pro API for state-of-the-art question generation.

## 🛠️ Tech Stack

* **Language:** Python
* **Framework:** Streamlit
* **AI Model:** Google Gemini 2.5 Pro
* **Core Libraries:**
    * `streamlit` - For building the web application interface.
    * `google-generativeai` - The official Python client for the Gemini API.
    * `torch` - A foundational machine learning library (required by Streamlit).

# Videos


https://github.com/user-attachments/assets/ecd232bf-e38e-4b37-9253-8a2cf02ff7a6



https://github.com/user-attachments/assets/1023b949-09d3-4027-8fb6-80becde56a3a



https://github.com/user-attachments/assets/31ded1dc-1ae9-4c06-bfe7-b44ed525fff3



https://github.com/user-attachments/assets/8097a5a9-18fb-4131-af93-f54e563858a5



## ⚙️ Setup and Installation

Follow these steps to set up and run the project on your local machine.

### 1. Prerequisites

* Python 3.8 or higher
* `pip` (Python package installer)

### 2. Clone the Repository

```bash
git clone [https://github.com/WhiteInfinite/Personalized-AI-Tutor.git]([https://github.com/WhiteInfinite/Personalized-AI-Tutor.git])
cd ai-quiz-generator
````

### 3\. Install Dependencies

Install all the required Python libraries using the `requirements.txt` file.



```
streamlit
google-generativeai
torch
```

**Manual Installation:**

```bash
pip install streamlit google-generativeai torch
```


### 3\. Set Up Your API Key

This project requires a Google AI API key to use the Gemini model.

1.  **Get an API Key:** Visit [Google AI Studio](https://aistudio.google.com/) to create your free API key.

2.  **Create a Secrets File:** In the root directory of your project, create a new folder named `.streamlit`.

3.  Inside the `.streamlit` folder, create a new file named `secrets.toml`.

4.  **Add Your Key:** Add your API key to the `secrets.toml` file in the following format:
    ```toml
    GOOGLE_API_KEY = "PASTE_YOUR_API_KEY_HERE"
    ```

    

## ▶️ How to Run the Application

Once the setup is complete, you can run the Streamlit application with a single command from your terminal:

```bash
streamlit run app.py
```

This will start the web server and open the application in your default web browser.

