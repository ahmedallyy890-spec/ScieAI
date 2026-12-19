
#import moduls

import streamlit as st
from groq import Groq

#side bar

page_sidebar = st.sidebar

with page_sidebar:

    st.title("ScieAI 🔬")

    name = st.text_input(label="Enter your name:", value="John Doe")
    api_key = st.text_input(label="Enter your Groq API key:", type="password")

#main page

st.set_page_config(
    page_title="Science AI",
    page_icon="🔬"
)

st.title("ScienceAI 🔬")
st.write("That you can search in scientific way without distractions.")


tab1, tab2, tab3, tab4 = st.tabs([
    "Physics ⚛️",
    "Biology 🧬",
    "Chemistry 🧪",
    "Math & Geometry ➗"
])

#main function

def ai_answer():

    client = Groq(api_key=api_key)
    model = "openai/gpt-oss-20b"


    instructions = (f"\n\nThis is from ScienceAI app from {name} in {category} category,"

    f"In {edu_level} level With {details_level} details."

    f"Answer with {tone} tone."

    f"if the question not about {category} don't answer and let a "

    f"message say that {name} has to ask about the category.")


    if not question:
        return 

    elif (name == "") or (name == "John Doe") or (name == "Jane Doe"):

        st.error("Please Enter your name")

    elif not api_key:

        st.error("Please Enter the API key")

    else:

        try:

            response = client.chat.completions.create(

                        model=model,

                        messages=[{"role": "user", "content": question + instructions}]

                )


            st.header("AI Assisant answer:")
            st.write(response.choices[0].message.content)
        except Exception as error:
            st.error(f"Error: {error}")


#tabs & columns

edu_levels = ["Joniur 🤓", "Senior 🧑‍🎓", "Staff 🔨"]
tones =      ["Friendly 😊", "Authoritative 📚"]
details =    ["Low 🔑", "Detailed 📖"]




with tab1:

    st.header("Physics ⚛️")

    col1, col2 = st.columns(2)

    with col1:

        edu_level = st.selectbox(label="Choose your academic level:", options=edu_levels, key="phy_levels")
        details_level = st.selectbox(label="Choose details level:", options=details, key="phy_detailss")

    with col2:

        tone = st.selectbox(label="Choose the tone:", options=tones, key="phy_tones")

    question = st.text_area(label="Enter your question:", key="phy_ask")

    if st.button("Send", key="phy_key"):
        category="Physics"
        ai_answer()



with tab2:

    st.header("Biology 🧬")

    col1, col2 = st.columns(2)

    with col1:

        edu_level = st.selectbox(label="Choose your academic level:", options=edu_levels, key="biology_levels")
        details_level = st.selectbox(label="Choose details level:", options=details, key="biology_details")

    with col2:

        tone = st.selectbox(label="Choose the tone:", options=tones, key="biology_tones")

    question = st.text_area(label="Enter your question:", key="biology_ask")

    if st.button("Send", key="biology_key"):

        category="Biology"
        ai_answer()




with tab3:

    st.header("Chemistry 🧪")

    col1, col2 = st.columns(2)

    with col1:

        edu_level = st.selectbox(label="Choose your academic level:", options=edu_levels, key="chem_levels")
        details_level = st.selectbox(label="Choose details level:", options=details, key="chem_details")


    with col2:

        tone = st.selectbox(label="Choose the tone:", options=tones, key="chem_tones")

    question = st.text_area(label="Enter your question:", key="chem_ask")

    if st.button("Send", key="chem_key"):

        category="Chemistry"
        ai_answer()




with tab4:

    st.header("Math & Geometry ➗")

    col1, col2 = st.columns(2)

    with col1:

        edu_level = st.selectbox(label="Choose your academic level:", options=edu_levels, key="math_levels")
        details_level = st.selectbox(label="Choose details level:", options=details, key="math_details")


    with col2:

        tone = st.selectbox(label="Choose the tone:", options=tones, key="math_tones")

    question = st.text_area(label="Enter your question:", key="math_ask")

    if st.button("Send", key="math_key"):

        category="Mathematics & Geometry"
        ai_answer()
