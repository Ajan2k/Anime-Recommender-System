from src.vector_store import VectorStoreBuilder
from src.recommender import AnimeRecommender
from config.config import GROQ_API_KEY,MODEL_NAME
from utils.logger import get_logger
from utils.custom_exception import CustomException

logger = get_logger(__name__)

class AnimeRecommendationPipeline:
    def __init__(self,persist_dir = "chroma_db"):
        try:
        
            logger.info("Intializing Recommdation Pipeline")

            vector_builder = VectorStoreBuilder("",persist_dir=persist_dir)

            retriever = vector_builder.load_vector_store().as_retriever()

            self.recommender = AnimeRecommender(retriever=retriever,api_key=GROQ_API_KEY,model_name=MODEL_NAME)

            logger.info("pipeline intialized sucessfully...")

        except Exception as e:
            logger.error(f"failed to intialize pipeline {str(e)}")
            raise CustomException("Error during pipeline intialization : ",e)
        
    def recommend(self,query:str) -> str :
        try:
            logger.info("received a query :",query)

            recommendation = self.recommender.get_recommendation(query=query)

            logger.info("recommendation has been generated successfully")
            return recommendation
        
        except Exception as e:
            logger.error(f"failed to get recommend {str(e)}")
            raise CustomException("Error during getting recommendation : ",e)
         