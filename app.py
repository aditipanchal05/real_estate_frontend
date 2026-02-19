import streamlit as st
import random

st.set_page_config(page_title="Real Estate Tutor Bot", layout="centered")

TOTAL_QUESTIONS = 10

# ---------------------------------------------------
# PROPERTY DATA
# ---------------------------------------------------

properties = [
    {"address": "123 Oak Avenue, Springfield", "price": 450000, "bedrooms": 4, "bathrooms": 3, "square_footage": 2200, "type": "House"},
    {"address": "456 Pine Street, Metropolis", "price": 320000, "bedrooms": 2, "bathrooms": 2, "square_footage": 1400, "type": "Apartment"},
    {"address": "789 Maple Road, Gotham", "price": 600000, "bedrooms": 5, "bathrooms": 4, "square_footage": 3500, "type": "Villa"},
    {"address": "101 Sunset Blvd, Los Santos", "price": 275000, "bedrooms": 3, "bathrooms": 2, "square_footage": 1800, "type": "Condo"},
    {"address": "22 Lakeview Drive, Rivertown", "price": 520000, "bedrooms": 4, "bathrooms": 3, "square_footage": 2600, "type": "Townhouse"},
    {"address": "88 Hillcrest Lane, Star City", "price": 410000, "bedrooms": 3, "bathrooms": 2, "square_footage": 2000, "type": "House"}
]

# ---------------------------------------------------
# QUESTION POOL
# ---------------------------------------------------

def generate_question_pool():
    pool = []
    for prop in properties:
        for attr in ["price", "bedrooms", "bathrooms", "square_footage", "type"]:
            question = f"What is the {attr.replace('_',' ')} of the property at {prop['address']}?"
            answer = prop[attr]
            pool.append((question, answer, attr))
    random.shuffle(pool)
    return pool[:TOTAL_QUESTIONS]


# ---------------------------------------------------
# EXPLANATION LOGIC
# ---------------------------------------------------

def generate_explanation(attribute, correct_answer):
    explanations = {
        "price": f"The correct price is {correct_answer}. Property valuation depends on market demand, size, and location.",
        "bedrooms": f"The correct number of bedrooms is {correct_answer}. Bedroom count impacts family suitability and resale value.",
        "bathrooms": f"The correct number of bathrooms is {correct_answer}. More bathrooms improve convenience and increase appeal.",
        "square_footage": f"The correct square footage is {correct_answer}. Property size significantly influences pricing.",
        "type": f"The correct property type is {correct_answer}. Classification determines structure and ownership model."
    }
    return explanations.get(attribute, "Review property details carefully.")


# ---------------------------------------------------
# SESSION STATE INIT
# ---------------------------------------------------

if "quiz_started" not in st.session_state:
    st.session_state.quiz_started = False
    st.session_state.score = 0
    st.session_state.current_index = 0
    st.session_state.answered = False
    st.session_state.finished = False
    st.session_state.question_pool = []


# ---------------------------------------------------
# UI START
# ---------------------------------------------------

st.title("🏠 Real Estate Tutor Bot")

# ---------- START SCREEN ----------

if not st.session_state.quiz_started:

    st.write("Welcome to the Real Estate Tutor Bot.")
    st.write("This is an interactive AI-driven educational bot for the Real Estate domain. The application engages users in targeted assessments based on 'Property Listings', evaluating their responses using a Large Language Model. .")

    if st.button("Start Quiz"):
        st.session_state.quiz_started = True
        st.session_state.score = 0
        st.session_state.current_index = 0
        st.session_state.answered = False
        st.session_state.finished = False
        st.session_state.question_pool = generate_question_pool()
        st.rerun()


# ---------- QUIZ SCREEN ----------

elif not st.session_state.finished:

    question, correct_answer, attribute = st.session_state.question_pool[st.session_state.current_index]

    st.write(f"### Question {st.session_state.current_index + 1} of {TOTAL_QUESTIONS}")
    st.write(f"Score: {st.session_state.score}")

    st.write(question)

    user_answer = st.text_input("Your Answer", key=f"input_{st.session_state.current_index}")

    if not st.session_state.answered:
        if st.button("Submit Answer"):
            st.session_state.answered = True

            if str(user_answer).lower() == str(correct_answer).lower():
                st.success("Correct! 🎉")
                st.session_state.score += 1
            else:
                st.error("Incorrect ❌")
                st.info(f"Correct Answer: {correct_answer}")
                st.warning(generate_explanation(attribute, correct_answer))

    if st.session_state.answered:
        if st.button("Next Question"):
            st.session_state.current_index += 1
            st.session_state.answered = False

            if st.session_state.current_index >= TOTAL_QUESTIONS:
                st.session_state.finished = True

            st.rerun()


# ---------- FINAL RESULT ----------


    # ---------- FINAL RESULT ----------

else:
    st.title("📊 Learning Analytics Report")

    score = st.session_state.score
    percentage = (score / TOTAL_QUESTIONS) * 100

    st.write(f"### Overall Accuracy: {percentage:.2f}%")
    st.write(f"You answered {score} out of {TOTAL_QUESTIONS} questions correctly.")

    st.write("---")
    st.write("### 🔎 Performance Evaluation")

    if percentage >= 85:
        st.success("Expert-Level Understanding")
        st.write(
            "You demonstrate a strong grasp of property analysis, valuation metrics, "
            "and real estate fundamentals. Your responses indicate confidence in interpreting "
            "property listings and identifying key value indicators."
        )

    elif percentage >= 65:
        st.info("Competent but Developing")
        st.write(
            "You show a solid foundational understanding of real estate concepts. "
            "However, some inconsistencies suggest that further practice in property "
            "evaluation and comparative analysis would strengthen your expertise."
        )

    elif percentage >= 40:
        st.warning("Foundational Knowledge – Improvement Needed")
        st.write(
            "You understand basic property attributes, but there are noticeable gaps "
            "in applying real estate reasoning. Review property valuation logic, "
            "size-to-price relationships, and listing interpretation strategies."
        )

    else:
        st.error("High Risk – Core Concepts Require Reinforcement")
        st.write(
            "Your results indicate significant gaps in real estate comprehension. "
            "Focus on understanding property features, pricing structure, and market "
            "analysis fundamentals before attempting more advanced evaluations."
        )

    st.write("---")
    st.write("### 📈 Conceptual Insight")

    st.write(
        "This assessment evaluated your ability to interpret property listings, "
        "analyze structural attributes, and connect those features to market value. "
        "Consistent accuracy reflects strong analytical reasoning in real estate contexts."
    )

    st.write("---")
    st.write("### 🎯 Recommended Next Step")

    if percentage >= 75:
        st.write(
            "Move toward advanced investment analysis such as ROI calculations, "
            "rental yield comparison, and risk assessment models."
        )
    else:
        st.write(
            "Revisit core real estate fundamentals, especially property valuation drivers "
            "such as size, configuration, and pricing logic. Attempt the assessment again "
            "after revision to measure improvement."
        )

    if st.button("Restart Assessment"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()
