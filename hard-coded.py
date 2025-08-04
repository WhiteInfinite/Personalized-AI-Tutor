import streamlit as st
import json
import random
from typing import Dict, List, Tuple
import re
st.set_page_config(
    page_title="Yuga AI - Task 3 - Hard Coded",
    layout="wide"
)
class PersonalizedEducationSystem:
    def __init__(self):
        self.topic = "Light - Reflection and Refraction"
        self.content = {
            "basic": {
                "title": "Introduction to Light",
                "content": """
                🌟 **What is Light?**
               
                Light is a form of energy that helps us see things around us. Think of light as invisible arrows that travel very fast from one place to another.
               
                **Key Points to Remember:**
                • Light travels in straight lines (like an arrow)
                • Light is the fastest thing in the universe
                • We can see objects because light bounces off them and reaches our eyes
                • The sun, bulbs, and candles are sources of light
               
                **Simple Example:**
                When you switch on a torch, light travels from the bulb to whatever you point it at, then bounces back to your eyes so you can see!
                """
            },
           
            "intermediate": {
                "title": "Reflection of Light",
                "content": """
                🪞 **Reflection of Light**
               
                When light hits a surface and bounces back, we call this **reflection**.
               
                **Laws of Reflection:**
                1. The incident ray, reflected ray, and normal all lie in the same plane
                2. Angle of incidence = Angle of reflection
               
                **Types of Reflection:**
                • **Regular Reflection**: Smooth surfaces like mirrors (clear images)
                • **Irregular Reflection**: Rough surfaces like walls (scattered light)
               
                **Applications:**
                • Mirrors in our homes
                • Periscopes in submarines
                • Rear-view mirrors in vehicles
               
                **Remember:** The normal is an imaginary line perpendicular to the surface at the point where light hits.
                """
            },
           
            "advanced": {
                "title": "Refraction of Light & Advanced Concepts",
                "content": """
                🌊 **Refraction of Light - Advanced Understanding**
               
                Refraction is the bending of light when it passes from one transparent medium to another due to change in speed.
               
                **🔬 Scientific Explanation:**
                Light changes speed when entering different media because of interaction with atoms in the material:
                • **Vacuum**: 3 × 10⁸ m/s (fastest possible)
                • **Air**: ~3 × 10⁸ m/s (negligible difference)
                • **Water**: ~2.25 × 10⁸ m/s (25% slower)
                • **Glass**: ~2 × 10⁸ m/s (33% slower)
               
                **📐 Snell's Law (Mathematical Relationship):**
                ```
                n₁ sin θ₁ = n₂ sin θ₂
                ```
                Where:
                - n₁, n₂ = refractive indices of medium 1 and 2
                - θ₁, θ₂ = angles of incidence and refraction with normal
               
                **🧮 Refractive Index Formula:**
                ```
                n = c/v = speed of light in vacuum / speed of light in medium
                ```
               
                **🎯 Key Principles:**
                1. **Denser → Rarer Medium**: Light bends away from normal
                2. **Rarer → Denser Medium**: Light bends towards normal
                3. **Critical Angle**: Minimum angle for total internal reflection
                4. **Total Internal Reflection**: Light cannot escape denser medium
               
                **🌈 Advanced Phenomena:**
               
                **Dispersion:**
                White light splits into component colors (VIBGYOR) because different wavelengths have different refractive indices.
               
                **Mirage Formation:**
                Hot air layers create varying refractive indices, causing light to curve and create illusions.
               
                **Fiber Optics:**
                Uses total internal reflection to transmit light signals over long distances with minimal loss.
               
                **🔍 Real-world Applications:**
                • **Corrective Lenses**: Compensate for eye defects
                • **Cameras**: Multiple lenses focus light precisely
                • **Telescopes**: Gather and focus distant light
                • **Microscopes**: Magnify tiny objects
                • **Prisms**: Separate white light into spectrum
                • **Diamond Brilliance**: High refractive index creates sparkle
               
                **🧪 Experimental Observations:**
                • Apparent depth of swimming pools (3/4 of actual depth)
                • Stars twinkling due to atmospheric refraction
                • Sun appearing flattened at horizon
                • Rainbow formation after rain
                """
            }
        }
        self.quiz_questions = {
            "basic": [
                {
                    "question": "What is light?",
                    "type": "mcq",
                    "options": ["A form of energy", "A type of matter", "A sound wave", "A magnetic field"],
                    "correct": 0,
                    "explanation": "Light is a form of energy that enables us to see objects around us."
                },
                {
                    "question": "Light travels in _______ lines.",
                    "type": "fill",
                    "correct": "straight",
                    "explanation": "Light always travels in straight lines unless it encounters an obstacle or changes medium."
                },
                {
                    "question": "Which of these is a source of light?",
                    "type": "mcq",
                    "options": ["Moon", "Mirror", "Sun", "Book"],
                    "correct": 2,
                    "explanation": "The Sun is a natural source of light. Moon only reflects sunlight, it doesn't produce its own light."
                },
                {
                    "question": "We can see objects because light _______ off them.",
                    "type": "fill",
                    "correct": "bounces",
                    "explanation": "We see objects when light bounces (reflects) off them and reaches our eyes."
                },
                {
                    "question": "What happens when light hits an opaque object?",
                    "type": "mcq",
                    "options": ["It passes through", "It bounces back", "It disappears", "It becomes brighter"],
                    "correct": 1,
                    "explanation": "Opaque objects do not allow light to pass through, so light bounces back (reflects)."
                },
                {
                    "question": "Name one natural source of light.",
                    "type": "short",
                    "keywords": ["sun", "star", "fire", "lightning"],
                    "explanation": "Natural sources include the sun, stars, fire, lightning, etc."
                },
                {
                    "question": "Light is _______ than sound.",
                    "type": "fill",
                    "correct": "faster",
                    "explanation": "Light travels much faster than sound. That's why we see lightning before hearing thunder."
                }
            ],
           
            "intermediate": [
                {
                    "question": "In reflection, the angle of incidence is _______ the angle of reflection.",
                    "type": "mcq",
                    "options": ["greater than", "less than", "equal to", "twice"],
                    "correct": 2,
                    "explanation": "According to the second law of reflection, the angle of incidence always equals the angle of reflection."
                },
                {
                    "question": "What type of reflection occurs on a rough surface?",
                    "type": "mcq",
                    "options": ["Regular reflection", "Irregular reflection", "No reflection", "Perfect reflection"],
                    "correct": 1,
                    "explanation": "Rough surfaces have many tiny irregular surfaces, causing light to scatter in different directions - this is irregular or diffuse reflection."
                },
                {
                    "question": "Name one application of reflection of light.",
                    "type": "short",
                    "keywords": ["mirror", "periscope", "vehicle", "telescope", "kaleidoscope"],
                    "explanation": "Applications include mirrors, periscopes, rear-view mirrors, telescopes, kaleidoscopes, etc."
                },
                {
                    "question": "The normal is always _______ to the reflecting surface.",
                    "type": "fill",
                    "correct": "perpendicular",
                    "explanation": "The normal is an imaginary line drawn perpendicular (at 90°) to the surface at the point of incidence."
                },
                {
                    "question": "Which type of mirror can form both real and virtual images?",
                    "type": "mcq",
                    "options": ["Plane mirror", "Concave mirror", "Convex mirror", "No mirror can do this"],
                    "correct": 1,
                    "explanation": "Concave mirrors can form real images (when object is beyond focus) and virtual images (when object is between pole and focus)."
                },
                {
                    "question": "What type of image is formed by a plane mirror?",
                    "type": "mcq",
                    "options": ["Real and inverted", "Virtual and erect", "Real and erect", "Virtual and inverted"],
                    "correct": 1,
                    "explanation": "Plane mirrors always form virtual, erect images that are the same size as the object but laterally inverted."
                },
                {
                    "question": "The incident ray, reflected ray and normal all lie in the _______ plane.",
                    "type": "fill",
                    "correct": "same",
                    "explanation": "This is the first law of reflection - all three lines lie in the same plane."
                }
            ],
           
            "advanced": [
                {
                    "question": "Refraction occurs when light passes from one _______ to another.",
                    "type": "fill",
                    "correct": "medium",
                    "explanation": "Refraction occurs when light travels from one transparent medium to another (like air to water) due to change in speed."
                },
                {
                    "question": "Which medium has the highest refractive index among these?",
                    "type": "mcq",
                    "options": ["Air", "Water", "Glass", "Vacuum"],
                    "correct": 2,
                    "explanation": "Glass typically has the highest refractive index (≈1.5), followed by water (≈1.33), then air (≈1.0)."
                },
                {
                    "question": "Why does a pencil appear bent in water?",
                    "type": "short",
                    "keywords": ["refraction", "bend", "light", "water", "air", "speed"],
                    "explanation": "Light travels slower in water than in air. When light rays from the pencil pass from water to air, they bend due to refraction, making the pencil appear bent."
                },
                {
                    "question": "According to Snell's law, n₁sinθ₁ = n₂sinθ₂. What does 'n' represent?",
                    "type": "mcq",
                    "options": ["Normal angle", "Number of rays", "Refractive index", "Newton's constant"],
                    "correct": 2,
                    "explanation": "In Snell's law, 'n' represents the refractive index of the medium, which determines how much light bends when entering that medium."
                },
                {
                    "question": "Light bends _______ the normal when going from a rarer to a denser medium.",
                    "type": "fill",
                    "correct": "towards",
                    "explanation": "When light enters a denser medium (higher refractive index), it slows down and bends towards the normal."
                },
                {
                    "question": "The refractive index of a medium is the ratio of speed of light in _______ to speed of light in that medium.",
                    "type": "fill",
                    "correct": "vacuum",
                    "explanation": "Refractive index = speed of light in vacuum / speed of light in the medium. Since light is fastest in vacuum, all materials have n ≥ 1."
                },
                {
                    "question": "What causes a mirage in deserts?",
                    "type": "short",
                    "keywords": ["refraction", "hot", "air", "density", "total", "reflection"],
                    "explanation": "Hot air near the ground is less dense than cooler air above. This creates layers of different refractive indices, causing light to bend and create the mirage effect through total internal reflection."
                },
                {
                    "question": "Critical angle exists only when light travels from _______ medium to _______ medium.",
                    "type": "short",
                    "keywords": ["denser", "rarer", "dense", "rare"],
                    "explanation": "Critical angle exists only when light travels from a denser medium (higher refractive index) to a rarer medium (lower refractive index)."
                }
            ]
        }
    def display_content(self, level: str):
        """Display teaching content based on student level"""
        content = self.content[level]
        st.header(content["title"])
        st.markdown(content["content"])
    def generate_quiz(self, level: str, num_questions: int = 5) -> List[Dict]:
        """Generate quiz questions based on level"""
        available_questions = self.quiz_questions[level].copy()
        random.shuffle(available_questions)
        if len(available_questions) >= num_questions:
            return available_questions[:num_questions]
        else:
            st.warning(f"Only {len(available_questions)} questions available for {level} level.")
            return available_questions
    def evaluate_answer(self, question: Dict, user_answer: str) -> Tuple[bool, str]:
        """Evaluate user's answer"""
        if question["type"] == "mcq":
            try:
                user_choice = int(user_answer)
                correct = user_choice == question["correct"]
                return correct, question["explanation"]
            except:
                return False, question["explanation"]
        elif question["type"] == "fill":
            correct_answer = question["correct"].lower().strip()
            user_answer = user_answer.lower().strip()
            correct = correct_answer in user_answer or user_answer in correct_answer
            return correct, question["explanation"]
        elif question["type"] == "short":
            user_answer = user_answer.lower()
            keywords = question["keywords"]
            correct = any(keyword.lower() in user_answer for keyword in keywords)
            return correct, question["explanation"]
        return False, question["explanation"]
    def categorize_performance(self, score: int, total: int) -> Dict:
        """Categorize student performance"""
        percentage = (score / total) * 100
        if score <= 2:
            return {
                "level": "Beginner",
                "description": "Needs detailed re-teaching",
                "next_action": "Let's go back to basics and learn step by step",
                "color": "red",
                "recommendation": "basic"
            }
        elif score <= 4:
            return {
                "level": "Intermediate",
                "description": "Requires concept reinforcement",
                "next_action": "You're doing well! Let's strengthen your understanding",
                "color": "orange",
                "recommendation": "intermediate"
            }
        else:
            return {
                "level": "Advanced",
                "description": "Can move to next topic or deeper concepts",
                "next_action": "Excellent! Ready for advanced concepts",
                "color": "green",
                "recommendation": "advanced"
            }

def main():
    st.title(" AI-Powered Personalized Education System")
    st.subheader("NCERT Class 10 Science - Light: Reflection and Refraction")
    if 'education_system' not in st.session_state:
        st.session_state.education_system = PersonalizedEducationSystem()
        st.session_state.current_level = "basic"
        st.session_state.quiz_taken = False
        st.session_state.quiz_score = 0
        st.session_state.quiz_questions = []
        st.session_state.user_answers = []
        st.session_state.show_results = False
    edu_system = st.session_state.education_system
    st.sidebar.title("📚 Learning Dashboard")
    st.sidebar.markdown(f"**Current Level:** {st.session_state.current_level.title()}")
    if st.session_state.quiz_taken:
        st.sidebar.markdown(f"**Last Quiz Score:** {st.session_state.quiz_score}/5")
    tab1, tab2, tab3 = st.tabs(["📖 Learn", "📝 Quiz", "📊 Results"])
    with tab1:
        st.header("📖 Learning Content")
        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown(f"### Current Level: {st.session_state.current_level.title()}")
        with col2:
            if st.button("🔄 Change Level"):
                level_options = ["basic", "intermediate", "advanced"]
                selected_level = st.selectbox("Select Level:", level_options,
                                            index=level_options.index(st.session_state.current_level))
                if st.button("Apply"):
                    st.session_state.current_level = selected_level
                    st.rerun()
        edu_system.display_content(st.session_state.current_level)
        st.markdown("---")
        st.info("💡 **Tip:** Read the content carefully before taking the quiz!")
    with tab2:
        st.header("📝 Knowledge Assessment Quiz")
        if not st.session_state.quiz_taken or st.button("🔄 Take New Quiz"):
            st.session_state.quiz_taken = False
            st.session_state.show_results = False
            st.session_state.quiz_questions = edu_system.generate_quiz(st.session_state.current_level)
            st.session_state.user_answers = [""] * len(st.session_state.quiz_questions)
            if 'quiz_session_id' not in st.session_state:
                st.session_state.quiz_session_id = 0
            st.session_state.quiz_session_id += 1
            with st.form(f"quiz_form_{st.session_state.quiz_session_id}"):
                st.markdown("**Instructions:** Answer all questions to the best of your ability.")
                for i, question in enumerate(st.session_state.quiz_questions):
                    st.markdown(f"**Question {i+1}:** {question['question']}")
                    if question["type"] == "mcq":
                        answer = st.radio(f"Select your answer for Q{i+1}:",
                                        options=range(len(question["options"])),
                                        format_func=lambda x, opts=question["options"]: opts[x],
                                        key=f"q_{i}_{st.session_state.quiz_session_id}")
                        st.session_state.user_answers[i] = str(answer)
                    elif question["type"] in ["fill", "short"]:
                        answer = st.text_input(f"Your answer for Q{i+1}:",
                                             key=f"q_{i}_{st.session_state.quiz_session_id}")
                        st.session_state.user_answers[i] = answer
                    st.markdown("---")
                submitted = st.form_submit_button("📤 Submit Quiz", type="primary")
                if submitted:
                    score = 0
                    results = []
                    for i, question in enumerate(st.session_state.quiz_questions):
                        is_correct, explanation = edu_system.evaluate_answer(
                            question, st.session_state.user_answers[i]
                        )
                        if is_correct:
                            score += 1
                        results.append({
                            "correct": is_correct,
                            "explanation": explanation
                        })
                    st.session_state.quiz_score = score
                    st.session_state.quiz_results = results
                    st.session_state.quiz_taken = True
                    st.session_state.show_results = True
                    st.rerun()
        elif st.session_state.quiz_taken and not st.session_state.show_results:
            st.success("✅ Quiz completed! Check the Results tab to see your performance.")
    with tab3:
        st.header("📊 Quiz Results & Learning Path")
        if st.session_state.quiz_taken:
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Score", f"{st.session_state.quiz_score}/5")
            with col2:
                percentage = (st.session_state.quiz_score / 5) * 100
                st.metric("Percentage", f"{percentage:.0f}%")
            with col3:
                performance = edu_system.categorize_performance(st.session_state.quiz_score, 5)
                st.metric("Level", performance["level"])
            st.markdown("### 📈 Performance Analysis")
            if performance["color"] == "red":
                st.error(f"**{performance['level']}:** {performance['description']}")
            elif performance["color"] == "orange":
                st.warning(f"**{performance['level']}:** {performance['description']}")
            else:
                st.success(f"**{performance['level']}:** {performance['description']}")
            st.info(f"**Next Step:** {performance['next_action']}")
            if st.session_state.show_results and 'quiz_results' in st.session_state:
                st.markdown("### 📝 Detailed Results")
                for i, (question, result) in enumerate(zip(st.session_state.quiz_questions, st.session_state.quiz_results)):
                    with st.expander(f"Question {i+1}: {question['question'][:50]}..."):
                        st.markdown(f"**Question:** {question['question']}")
                        st.markdown(f"**Your Answer:** {st.session_state.user_answers[i]}")
                        if result["correct"]:
                            st.success("✅ Correct!")
                        else:
                            st.error("❌ Incorrect")
                        st.markdown(f"**Explanation:** {result['explanation']}")
            st.markdown("### 🎯 Personalized Learning Recommendations")
            recommended_level = performance["recommendation"]
            if recommended_level != st.session_state.current_level:
                st.markdown(f"**Recommended Level:** {recommended_level.title()}")
                if st.button(f"🚀 Move to {recommended_level.title()} Level"):
                    st.session_state.current_level = recommended_level
                    st.session_state.quiz_taken = False
                    st.success(f"Level updated to {recommended_level.title()}! Go to the Learn tab to continue.")
                    st.rerun()
            else:
                st.markdown("✅ You're at the right level! Keep practicing or try the quiz again.")
            st.markdown("### 📚 Study Suggestions")
            if performance["level"] == "Beginner":
                st.markdown("""
                - 📖 Re-read the basic concepts carefully
                - 🎥 Watch simple animations about light
                - 🔍 Focus on understanding what light is and how it travels
                - 📝 Practice with simple examples from daily life
                """)
            elif performance["level"] == "Intermediate":
                st.markdown("""
                - 🪞 Practice more problems on reflection
                - 📐 Draw diagrams showing incident and reflected rays
                - 🧪 Try simple experiments with mirrors
                - 📖 Review the laws of reflection
                """)
            else:
                st.markdown("""
                - 🌊 Explore advanced concepts in refraction
                - 🧮 Practice numerical problems with Snell's law
                - 🔬 Study applications in lenses and prisms
                - 📈 Ready for the next chapter!
                """)
        else:
            st.info("📝 Take the quiz first to see your results and get personalized recommendations!")
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: gray;'>
        <p>AI-Powered Personalized Education System | NCERT Class 10 Science</p>
        <p>Built with using Streamlit</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()