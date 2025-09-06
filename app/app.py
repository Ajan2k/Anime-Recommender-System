from dotenv import load_dotenv
from pipeline.pipeline import AnimeRecommendationPipeline
import streamlit as st

load_dotenv()#used here for docker implementation

st.set_page_config(
    page_title="Anime Recommender App",
    layout="wide"
)

@st.cache_resource
def init_pipeline():
    return AnimeRecommendationPipeline()

pipeline = init_pipeline()

st.title("Anime Recommender System")

query = st.text_input("Enter the prompt here. eg:suggest me a light hearted school theamed animes")

if query:
    with st.spinner("processing your response..."):
        response = pipeline.recommend(query=query)
        st.markdown("### Recommendations")
        st.write(response)