import mysql.connector
import os

def load_data(merged_df):

    db_conn = mysql.connector.connect(
        host=os.getenv('DB_HOST'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD')
    )

    cursor = db_conn.cursor()

    cursor.execute("CREATE DATABASE IF NOT EXISTS etl_pipeline_db")
    cursor.execute("USE etl_pipeline_db")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_posts(
        Post_ID INT PRIMARY KEY,
        User_Name VARCHAR(255),
        Email VARCHAR(255),
        Title VARCHAR(255),
        Content TEXT
    )
    """)

    records = [tuple(row) for row in merged_df.to_numpy()]

    insert_query = """
    INSERT IGNORE INTO user_posts
    (Post_ID, User_Name, Email, Title, Content)
    VALUES (%s, %s, %s, %s, %s)
    """

    cursor.executemany(insert_query, records)

    db_conn.commit()

    cursor.close()
    db_conn.close()

    print("Data loaded successfully")