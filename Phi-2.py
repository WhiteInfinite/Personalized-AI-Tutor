
import streamlit as st
import re
from transformers import pipeline
import torch
st.set_page_config(
    page_title="Yuga AI - task 3 - Phi-2",
    layout="wide",
    initial_sidebar_state="collapsed"
)
@st.cache_resource
def get_pipeline():

    try:
        model_name = "microsoft/phi-2"
        pipe = pipeline(
            "text-generation",
            model=model_name,
            trust_remote_code=True, 
            torch_dtype="auto",
            device_map="auto"
        )
        return pipe
    except Exception as e:
        st.error(f"""
        Failed to load the AI model.
        This can happen due to memory constraints or missing packages.
        Please ensure you have 'transformers', 'torch', and 'einops' installed.
        Error: {e}
        """)
        return None

pipe = get_pipeline()


learning_content = """
Light is a form of energy that enables us to see. It travels in straight lines at a speed of 3 × 10⁸ m/s in a vacuum.
Reflection is when light bounces off a surface. The two laws of reflection are:
1. The incident ray, the reflected ray, and the normal to the surface, all lie in the same plane.
2. The angle of incidence is equal to the angle of reflection ($i = r$).
Regular reflection occurs on smooth surfaces like mirrors, creating clear images. Diffuse reflection occurs on rough surfaces, scattering light.

Refraction is the bending of light as it passes from one medium to another. This happens because the speed of light changes. When light enters a denser medium (like from air to water), it bends towards the normal. When it enters a rarer medium (like from water to air), it bends away from the normal.
Snell's Law describes refraction mathematically: $n₁ \sin(θ₁) = n₂ \sin(θ₂)$, where 'n' is the refractive index of the medium and 'θ' is the angle with the normal. The refractive index (n) is the ratio of the speed of light in a vacuum to the speed of light in the medium.
"""

feedback_explanations = {
    "low": """
    ### 🔍 Let's Build a Strong Foundation!
    It looks like some of the basic concepts are a bit tricky, and that's perfectly okay! The best way to learn is to start with the fundamentals.
    **Focus Areas for Review:**
    - **What is Reflection?** Think about a ball bouncing off a wall. Light does something similar! The key rule is that the angle it comes in at equals the angle it bounces off at.
    - **What is Refraction?** Imagine running from the pavement into the sand at the beach. You slow down and change direction. Light does the same when it goes from air into water.
    **Next Step:** Read the "Learning Material" again carefully, then try the quiz one more time. You've got this!
    """,
    "medium": """
    ### 📚 Good Progress! Let's Sharpen Your Skills.
    You have a good grasp of the main ideas, but there's room for improvement, especially in applying the concepts.
    **Focus Areas for Deeper Understanding:**
    - **Laws of Reflection vs. Refraction:** Make sure you can clearly separate the two. Reflection is bouncing; refraction is bending.
    - **Snell's Law:** Review the formula $n₁ \sin(θ₁) = n₂ \sin(θ₂)$. Try to understand what it means.
    - **Real-World Examples:** Why does a spoon look bent in water? (Refraction). How does a mirror work? (Reflection).
    **Next Step:** Challenge yourself to explain one concept to a friend or family member. Teaching is a great way to learn!
    """,
    "high": """
    ### 🌟 Excellent Work! Ready for Advanced Topics?
    You have a strong command of reflection and refraction. You're ready to explore what comes next.
    **Further Advanced Topics to Explore:**
    - **Total Internal Reflection (TIR):** The principle behind fiber optics. What happens when light in a dense medium hits the boundary at a very large angle?
    - **Lenses and Image Formation:** How do convex and concave lenses use refraction to form images? This is the basis for cameras and eyeglasses.
    - **Dispersion of Light:** Why does a prism split white light into a rainbow?
    **Next Step:** Look up videos on Total Internal Reflection or lens diagrams to see these advanced concepts in action. Keep that curiosity going!
    """
}


def generate_questions(context, pipe):
    """Generates questions from the context using the provided pipeline."""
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
    
    outputs = pipe(
        prompt,
        max_new_tokens=600, 
        num_beams=5,
        early_stopping=True
    )
    generated_text = outputs[0]['generated_text']
    clean_text = generated_text.replace(prompt, "").strip()
    return clean_text

def parse_generated_text(text):
    """Parses the raw text from the model into a structured list of questions."""
    questions_list = []
    question_blocks = text.split('---')
    
    for block in question_blocks:
        if not block.strip():
            continue
            
        q_dict = {}
        try:
            q_type = re.search(r"\[TYPE\]\s*(MCQ|SHORT)", block).group(1)
            q_dict['type'] = q_type
            
            question_text = re.search(r"\[QUESTION\]\s*(.*?)\s*(\[OPTIONS\]|\[ANSWER\])", block, re.DOTALL).group(1).strip()
            q_dict['question'] = question_text
            
            answer_text = re.search(r"\[ANSWER\]\s*(.*)", block, re.DOTALL).group(1).strip()
            
            if q_type == "MCQ":
                options_raw = re.search(r"\[OPTIONS\]\s*(.*)", block).group(1).strip()
                options_list = [opt.strip() for opt in options_raw.split('|')]
                q_dict['options'] = options_list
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


with st.expander("📖 Step 1: Read the Learning Material", expanded=True):
    st.markdown(learning_content, unsafe_allow_html=True)

st.header("📝 Step 2: Take Your Personalized Quiz")
if not st.session_state.questions:
    if st.button("🚀 Generate My Quiz!"):
        if pipe:
            with st.spinner("AI is creating your questions... This may take a moment."):
                generated_text = generate_questions(learning_content, pipe)
                st.session_state.questions = parse_generated_text(generated_text)
                if not st.session_state.questions:
                    st.error("The AI had trouble generating questions. This can be due to a temporary model issue. Please try again.")
                else:
                    st.rerun()
        else:
            st.error("The AI model is not loaded. Please check your connection and refresh.")

if st.session_state.questions and not st.session_state.quiz_submitted:
    with st.form("quiz_form"):
        user_answers = {}
        for i, q in enumerate(st.session_state.questions):
            st.subheader(f"Question {i+1}: {q['question']}")
            if q['type'] == 'MCQ':
                clean_options = [opt.split(')', 1)[-1].strip() for opt in q['options']]
                user_answers[i] = st.radio(
                    "Select your answer:",
                    options=clean_options,
                    key=f"q_{i}",
                    label_visibility="collapsed"
                )
            else:
                user_answers[i] = st.text_input(
                    "Your answer:",
                    key=f"q_{i}",
                    label_visibility="collapsed"
                )
        submitted = st.form_submit_button("✅ Submit Answers")
        if submitted:
            score = 0
            for i, q in enumerate(st.session_state.questions):
                user_ans = user_answers[i]
                if q['type'] == 'MCQ':
                    correct_option_prefix = q['answer'].strip().upper() + ")"
                    correct_ans_text = ""
                    for opt in q['options']:
                        if opt.strip().upper().startswith(correct_option_prefix):
                            correct_ans_text = opt.split(')', 1)[-1].strip()
                            break
                    if user_ans == correct_ans_text:
                        score += 1
                else: 
                    if user_ans.lower().strip() in q['answer'].lower():
                        score += 1
            st.session_state.user_score = score
            st.session_state.quiz_submitted = True
            st.rerun()
if st.session_state.quiz_submitted:
    st.header("📈 Step 3: Your Results and Feedback")
    score = st.session_state.user_score
    total = len(st.session_state.questions)
    if total == 0:
        st.warning("No questions were generated or parsed correctly.")
    else:
        st.metric("Your Score", f"{score} / {total}")
        score_percentage = (score / total) * 100
        
        if score_percentage <= 33:
            st.error(feedback_explanations['low'], icon="🔍")
        elif score_percentage <= 67:
            st.warning(feedback_explanations['medium'], icon="📚")
        else:
            st.success(feedback_explanations['high'], icon="🌟")
    if st.button("🔄 Take a New Quiz"):
        st.session_state.questions = []
        st.session_state.quiz_submitted = False
        st.session_state.user_score = 0
        st.rerun()