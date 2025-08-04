import streamlit as st
import re
import google.generativeai as genai
import torch
st.set_page_config(
    page_title="Yuga AI - Task 3 - Gemini",
    layout="wide",
    initial_sidebar_state="collapsed"
)
GOOGLE_API_KEY = "" # Insert your API Key here!!!!!!!!
genai.configure(api_key=GOOGLE_API_KEY)
@st.cache_resource
def get_gemini_model():
    try:
        model = genai.GenerativeModel('gemini-2.5-pro')
        return model
    except Exception as e:
        st.error(f"Failed to initialize the Gemini model. Error: {e}")
        return None
model = get_gemini_model()
learning_content = """
Light is a form of energy that enables us to see. It travels in straight lines at a speed of 3 × 10⁸ m/s in a vacuum.
Reflection is when light bounces off a surface. The two laws of reflection are:
1. The incident ray, the reflected ray, and the normal to the surface, all lie in the same plane.
2. The angle of incidence is equal to the angle of reflection ($i = r$).
Regular reflection occurs on smooth surfaces like mirrors, creating clear images. Diffuse reflection occurs on rough surfaces, scattering light.

Refraction is the bending of light as it passes from one medium to another. This happens because the speed of light changes. When light enters a denser medium (like from air to water), it bends towards the normal. When it enters a rarer medium (like from water to air), it bends away from the normal.
Snell's Law describes refraction mathematically: $n₁ \sin(θ₁) = n₂ \sin(θ₂)$, where 'n' is the refractive index of the medium and 'θ' is the angle with the normal. The refractive index (n) is the ratio of the speed of light in a vacuum to the speed of a light in the medium.
"""
feedback_explanations = {
    "low": """
    ### 🔍 Let's Build a Strong Foundation!
    It looks like some of the basic concepts are a bit tricky, and that's perfectly okay! The best way to learn is to start with the fundamentals.
    **Focus Areas for Review:**
    - **What is Reflection?** Think about a ball bouncing off a wall. Light does something similar! The key rule is that the angle it comes in at equals the angle it bounces off at.
    - **What is Refraction?** Imagine running from the pavement into the sand at the beach. You slow down and change direction. Light does the same when it goes from air into water.
    **Next Step:** Review your incorrect answers below and read the "Learning Material" again carefully. You've got this!
    """,
    "medium": """
    ### 📚 Good Progress! Let's Sharpen Your Skills.
    You have a good grasp of the main ideas, but there's room for improvement, especially in applying the concepts.
    **Focus Areas for Deeper Understanding:**
    - **Laws of Reflection vs. Refraction:** Make sure you can clearly separate the two. Reflection is bouncing; refraction is bending.
    - **Snell's Law:** Review the formula $n₁ \sin(θ₁) = n₂ \sin(θ₂)$. Try to understand what it means.
    - **Real-World Examples:** Why does a spoon look bent in water? (Refraction). How does a mirror work? (Reflection).
    **Next Step:** Pay close attention to the explanations for the questions you missed below. Teaching is a great way to learn!
    """,
    "high": """
    ### 🌟 Excellent Work! Ready for Advanced Topics?
    You have a strong command of reflection and refraction. Your understanding of the laws and definitions is solid. Now, you're ready to explore what comes next.
    **Further Advanced Topics to Explore:**
    - **Total Internal Reflection (TIR):** The principle behind fiber optics. What happens when light in a dense medium hits the boundary at a very large angle?
    - **Lenses and Image Formation:** How do convex and concave lenses use refraction to form images? This is the basis for cameras and eyeglasses.
    - **Dispersion of Light:** Why does a prism split white light into a rainbow?
    **Next Step:** Even with a great score, quickly review any questions you might have missed below to perfect your knowledge!
    """
}
def generate_questions(context, model):
    prompt = f"""
    Based on the following text, generate exactly 3 multiple-choice questions (MCQ) and 2 short-answer questions.
    Follow this format precisely for each question, separating them with '---'.

    [TYPE] MCQ
    [QUESTION] The question text.
    [OPTIONS] A) Option 1 | B) Option 2 | C) Option 3 | D) Option 4
    [ANSWER] The correct option letter (e.g., B).
    ---
    [TYPE] SHORT
    [QUESTION] The question text.
    [ANSWER] A brief, correct answer.
    ---

    Here is the text:
    "{context}"
    """
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        st.error(f"An error occurred with the Gemini API: {e}")
        return ""

def parse_generated_text(text):
    questions_list = []
    question_blocks = text.split('---')
    for block in question_blocks:
        if not block.strip(): continue
        q_dict = {}
        try:
            q_type = re.search(r"\[TYPE\]\s*(MCQ|SHORT)", block).group(1)
            q_dict['type'] = q_type
            question_text = re.search(r"\[QUESTION\]\s*(.*?)\s*(\[OPTIONS\]|\[ANSWER\])", block, re.DOTALL).group(1).strip()
            q_dict['question'] = question_text
            answer_text = re.search(r"\[ANSWER\]\s*(.*)", block, re.DOTALL).group(1).strip()
            if q_type == "MCQ":
                options_raw = re.search(r"\[OPTIONS\]\s*(.*)", block).group(1).strip()
                q_dict['options'] = [opt.strip() for opt in options_raw.split('|')]
                q_dict['answer'] = answer_text[0]
            else:
                q_dict['answer'] = answer_text
            questions_list.append(q_dict)
        except AttributeError:
            continue
    return questions_list
st.title("🧠 AI-Powered Learning Assistant")
st.markdown("Learn a concept and then take a personalized quiz generated just for you!")
if 'questions' not in st.session_state:
    st.session_state.questions = []
if 'quiz_submitted' not in st.session_state:
    st.session_state.quiz_submitted = False
if 'user_score' not in st.session_state:
    st.session_state.user_score = 0
if 'quiz_results' not in st.session_state:
    st.session_state.quiz_results = []


with st.expander("📖 Step 1: Read the Learning Material", expanded=True):
    st.markdown(learning_content, unsafe_allow_html=True)

st.header("📝 Step 2: Take Your Personalized Quiz")
if not st.session_state.questions:
    if st.button("🚀 Generate My Quiz!"):
        if model:
            with st.spinner("Calling the Gemini API to create your questions..."):
                generated_text = generate_questions(learning_content, model)
                st.session_state.questions = parse_generated_text(generated_text)
                if not st.session_state.questions:
                    st.error("The AI had trouble generating questions. The API might be busy. Please try again.")
                else:
                    st.rerun()
        else:
            st.error("The Gemini model is not loaded. Please check your API key and connection.")
if st.session_state.questions and not st.session_state.quiz_submitted:
    with st.form("quiz_form"):
        user_answers = {}
        for i, q in enumerate(st.session_state.questions):
            st.subheader(f"Question {i+1}: {q['question']}")
            if q['type'] == 'MCQ':
                clean_options = [opt.split(')', 1)[-1].strip() for opt in q['options']]
                user_answers[i] = st.radio("Select your answer:", options=clean_options, key=f"q_{i}", label_visibility="collapsed")
            else:
                user_answers[i] = st.text_input("Your answer:", key=f"q_{i}", label_visibility="collapsed")
        submitted = st.form_submit_button("✅ Submit Answers")
        if submitted:
            score = 0
            results = []
            for i, q in enumerate(st.session_state.questions):
                user_ans = user_answers[i]
                is_correct = False
                correct_ans_text = ""
                if q['type'] == 'MCQ':
                    correct_option_prefix = q['answer'].strip().upper() + ")"
                    for opt in q['options']:
                        if opt.strip().upper().startswith(correct_option_prefix):
                            correct_ans_text = opt.split(')', 1)[-1].strip()
                            break
                    if user_ans == correct_ans_text:
                        is_correct = True
                else:
                    correct_ans_text = q['answer']
                    if user_ans.lower().strip() in correct_ans_text.lower():
                        is_correct = True
                if is_correct:
                    score += 1
                results.append({
                    "user_answer": user_ans,
                    "correct_answer": correct_ans_text,
                    "is_correct": is_correct
                })
            st.session_state.user_score = score
            st.session_state.quiz_results = results
            st.session_state.quiz_submitted = True
            st.rerun()
if st.session_state.quiz_submitted:
    st.header("📈 Step 3: Your Results and Feedback")
    score = st.session_state.user_score
    total = len(st.session_state.questions)
    st.subheader("Overall Performance")
    if total > 0:
        st.metric("Your Score", f"{score} / {total}")
        score_percentage = (score / total) * 100
        if score_percentage <= 33:
            st.error(feedback_explanations['low'], icon="🔍")
        elif score_percentage <= 67:
            st.warning(feedback_explanations['medium'], icon="📚")
        else:
            st.success(feedback_explanations['high'], icon="🌟")
    else:
        st.warning("No questions were generated or parsed correctly.")
    st.divider()
    st.subheader("Detailed Question Breakdown")
    for i, (question, result) in enumerate(zip(st.session_state.questions, st.session_state.quiz_results)):
        expander_title = f"Question {i+1}: {'✅ Correct' if result['is_correct'] else '❌ Incorrect'}"
        with st.expander(expander_title):
            st.markdown(f"**Q: {question['question']}**")
            st.write(f"Your Answer: {result['user_answer']}")
            if not result['is_correct']:
                st.write(f"**Correct Answer:** {result['correct_answer']}")
    st.divider()
    if st.button("🔄 Take a New Quiz"):
        st.session_state.questions = []
        st.session_state.quiz_submitted = False
        st.session_state.user_score = 0
        st.session_state.quiz_results = []
        st.rerun()