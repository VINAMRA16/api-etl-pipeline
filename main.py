import os
from dotenv import load_dotenv

from extractor import extract_data
from transformer import transform_data
from loader import load_data

load_dotenv()

def run_pipeline():

    try:
        USERS_URL = os.getenv('API_USERS_URL')
        POSTS_URL = os.getenv('API_POSTS_URL')

        raw_users = extract_data(USERS_URL)
        raw_posts = extract_data(POSTS_URL)

        clean_df = transform_data(raw_users, raw_posts)

        load_data(clean_df)

        print("Pipeline executed successfully")

    except Exception as e:
        print(f"Pipeline failed: {e}")