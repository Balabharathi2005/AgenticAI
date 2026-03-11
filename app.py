import streamlit as st
from openai import OpenAI

client = OpenAI()

st.title("AI To-Do List Agent")

task_input = st.text_area("Enter your tasks")

if st.button("Generate To-Do List"):
    prompt = f"""Convert this into a clean to-do list:
{task_input}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    st.write(response.choices[0].message.content)
