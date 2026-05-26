import pandas as pd

def transform_data(users_data, posts_data):

    user_df = pd.DataFrame(users_data)[['id', 'name', 'email']]
    user_df.columns = ['User_ID', 'User_Name', 'Email']

    post_df = pd.DataFrame(posts_data)[['id', 'userId', 'title', 'body']]
    post_df.columns = ['Post_ID', 'Author_ID', 'Title', 'Content']

    merged_df = pd.merge(
        post_df,
        user_df,
        left_on='Author_ID',
        right_on='User_ID',
        how='inner'
    )

    merged_df.drop(columns=['Author_ID', 'User_ID'], inplace=True)

    merged_df = merged_df[
        merged_df['Email'].str.endswith('.net')
    ]

    merged_df = merged_df[
        ['Post_ID', 'User_Name', 'Email', 'Title', 'Content']
    ]

    merged_df.to_excel(
        "backups/user_posts_backup.xlsx",
        index=False
    )

    print("Backup generated")

    return merged_df