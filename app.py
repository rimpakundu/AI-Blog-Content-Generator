import streamlit as st
from langchain_openai import ChatOpenAI

st.title("✍️ AI Blog Content Generator")

topic = st.text_input("Enter blog topic")

if st.button("Generate Article"):
    if topic:
        llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

        prompt = f'''
        Create a professional blog article about:
        {topic}

        Include:
        1. Title
        2. Introduction
        3. Main sections
        4. Conclusion
        '''

        response = llm.invoke(prompt)

        st.write(response.content)
    else:
        st.warning("Please enter a topic")
