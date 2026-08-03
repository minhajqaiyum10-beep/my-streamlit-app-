import streamlit as st
from openai import OpenAI

# ------------------ NVIDIA API ------------------

client = OpenAI(
    api_key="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",
    base_url="https://integrate.api.nvidia.com/v1"
)

# ------------------ Streamlit UI ------------------

st.set_page_config(page_title="AI BMI Calculator", page_icon="💪")

st.title("🤖 AI BMI Calculator")

st.write("Calculate your BMI and get simple AI health advice.")

name = st.text_input("Enter Your Name")

height = st.number_input(
    "Height (cm)",
    min_value=50.0,
    max_value=250.0,
    value=170.0
)

weight = st.number_input(
    "Weight (kg)",
    min_value=10.0,
    max_value=300.0,
    value=65.0
)

# ------------------ Calculate BMI ------------------

if st.button("Calculate BMI"):

    height_m = height / 100
    bmi = weight / (height_m ** 2)

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    st.success(f"Hello {name}")
    st.write(f"### BMI : {bmi:.2f}")
    st.write(f"### Category : {category}")

    # ------------------ AI Prompt ------------------

    prompt = f"""
    A person's BMI is {bmi:.2f}.
    BMI Category: {category}

    Give:
    1. Short health advice
    2. Diet suggestion
    3. Exercise suggestion

    Keep the answer under 120 words.
    """

    with st.spinner("AI is analyzing..."):

        response = client.chat.completions.create(
            model="meta/llama-3.1-70b-instruct",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.5,
            max_tokens=200
        )

    advice = response.choices[0].message.content

    st.subheader("🤖 AI Health Advice")

    st.write(advice)