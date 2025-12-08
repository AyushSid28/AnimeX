import sys
from pathlib import Path

# Add parent directory to path to allow imports from pipeline, src, utils, and config
# Use resolve() to get absolute path - important for Streamlit
parent_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(parent_dir))

import streamlit as st
from pipeline.pipeline import AnimeRecommendationPipeline
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Anime Recommender",layout="wide")

@st.cache_resource
def init_pipeline():
    # Use resolve() to get absolute path
    project_root = Path(__file__).resolve().parent.parent
    return AnimeRecommendationPipeline(persist_dir=str(project_root / "chroma_db"))


pipeline=init_pipeline()

st.title("Anime Recommender")

query=st.text_input("Enter your anime preference:")

if query:
    with st.spinner("Fetching recommendation for you..."):
        response=pipeline.recommend(query)
        st.markdown("### Recommendations:")
        st.write(response)