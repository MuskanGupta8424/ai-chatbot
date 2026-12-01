
import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from pydantic import BaseModel
from typing import List,Optional

class movie(BaseModel):
    title:str
    release_year:Optional[int]
    genere:List[str]
    director:Optional[str]
    cast:List[str]
    rating:Optional[float]
    summary:str


load_dotenv()

# Page Configuration
st.set_page_config(
    page_title="Movie Information Extractor",
    page_icon="🎬",
    layout="wide"
)

# Initialize Model
chat_model = ChatOllama(
    model="mistral",
)

# Prompt Template
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an intelligent movie information
        extraction and summarization assistant.

        Analyze the given paragraph and extract all useful
        movie-related information.

        Instructions:

        1. Identify the content type.

        2. Extract relevant information:
           - Movie Name
           - Release Year
           - Director
           - Writers
           - Cast Members and their Roles
           - Genre
           - Story / Plot
           - Setting
           - Organizations
           - Important Locations
           - Main Topics
           - Important Events
           - Key Facts
           - Main Themes
           - Relevant Keywords

        3. Generate a quick summary in 2-3 sentences.

        4. Provide 3-5 important key takeaways.

        5. Identify the overall tone or sentiment.

        Important Rules:
        - Extract only information from the paragraph.
        - Never invent facts.
        - If information is unavailable, write "Not mentioned".
        - Avoid unnecessary explanations.
        - Keep the output concise and readable.

        Return your response using these headings:

        CONTENT TYPE:
        BASIC INFORMATION:
        IMPORTANT PEOPLE:
        CATEGORIES / GENRES:
        KEY FACTS:
        MAIN TOPICS AND THEMES:
        KEYWORDS:
        QUICK SUMMARY:
        KEY TAKEAWAYS:
        TONE:
        MISSING INFORMATION:
        """
    ),
    (
        "human",
        "Analyze the following paragraph:\n\n{context}"
    )
])

# Custom CSS
st.markdown("""
<style>
/* Hide Streamlit toolbar */
[data-testid="stToolbar"] {
    visibility: hidden;
}

/* Hide Deploy button */
[data-testid="stAppDeployButton"] {
    display: none;
}

/* Hide top-right menu */
#MainMenu {
    visibility: hidden;
}

/* Hide footer */
footer {
    visibility: hidden;
}
    .main {
        background-color: #0E1117;
    }

    .block-container {
        max-width: 1050px;
        padding-top: 2.5rem;
        padding-bottom: 3rem;
    }

    .main-title {
        font-size: 38px;
        font-weight: 700;
        color: #FFFFFF;
        text-align: center;
        margin-bottom: 8px;
    }

    .sub-title {
        text-align: center;
        color: #A0A5B1;
        font-size: 16px;
        margin-bottom: 35px;
    }

    .section-title {
        font-size: 20px;
        font-weight: 600;
        color: #FFFFFF;
        margin-bottom: 10px;
    }

    .result-box {
        background-color: #1C212B;
        border: 1px solid #303744;
        border-radius: 12px;
        padding: 20px;
        margin-top: 12px;
        color: #E5E7EB;
        line-height: 1.7;
    }

    .stButton > button {
        width: 100%;
        background-color: #7C5CFC;
        color: white;
        border: none;
        border-radius: 8px;
        height: 48px;
        font-size: 16px;
        font-weight: 600;
    }

    .stButton > button:hover {
        background-color: #6845E8;
        color: white;
    }

    textarea {
        border-radius: 10px !important;
    }
    /* Main application background */
.stApp {
    background-color: #0E1117;
    color: #FFFFFF;
}

/* All normal text */
.stApp p,
.stApp label,
.stApp span,
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #FFFFFF;
}

/* Text area */
.stTextArea textarea {
    background-color: #1C212B !important;
    color: #FFFFFF !important;
    border: 1px solid #303744 !important;
}

/* Placeholder */
.stTextArea textarea::placeholder {
    color: #A0A5B1 !important;
    opacity: 1;
}
</style>
""", unsafe_allow_html=True)


# Header
st.markdown(
    '<div class="main-title">🎬 Movie Information Extractor</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">'
    'Extract movie details, key facts, themes and summaries using AI'
    '</div>',
    unsafe_allow_html=True
)


# Input Section
st.markdown(
    '<div class="section-title">Enter Movie Information</div>',
    unsafe_allow_html=True
)

para = st.text_area(
    label="Movie Paragraph",
    placeholder="Paste a movie description or paragraph here...",
    height=230,
    label_visibility="collapsed"
)

# Extraction Button
extract_button = st.button("✨ Extract Movie Information")

if extract_button:

    if not para.strip():
        st.warning("Please enter a movie paragraph first.")

    else:
        try:
            with st.spinner("Analyzing movie information using Mistral AI..."):

                final_prompt = prompt.invoke({
                    "context": para
                })

                result = chat_model.invoke(final_prompt)

                extracted_info = result.content

            st.success("Movie information extracted successfully!")

            st.markdown("---")

            st.markdown(
                '<div class="section-title">Extraction Results</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="result-box">{extracted_info}</div>',
                unsafe_allow_html=True
            )

        except Exception as e:
            st.error(f"Something went wrong: {str(e)}")


# Footer
st.markdown("---")
st.markdown(
    "<center style='color:#858B98;font-size:13px;'>"
    "Powered by LangChain & Ollama (Mistral)"
    "</center>",
    unsafe_allow_html=True
)
