import streamlit as st
from google import genai

client = genai.Client(api_key="API_KEY_HERE")

st.title("🔥 Smart AI Assistant")

st.write("Ask anything — AI responds in your style!")

user_input = st.text_input("Enter your question:")

tone = st.selectbox(
    "Choose response style:",
    ["Normal", "Funny", "Strict Teacher", "Motivational"]
)

if st.button("Generate"):

    if user_input:

        prompt = f"Answer this question in a {tone} style: {user_input}"

        with st.spinner("Generating response..."):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

        st.success("Response generated!")
        st.write(response.text)

    else:
        st.warning("Please enter a question!")