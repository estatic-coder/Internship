import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def load_data(filepath='courses_dataset.csv'):
    """Loads the dataset and prepares the combined features for recommendation."""
    df = pd.read_csv(filepath)
    
    # Handle any missing values by replacing them with empty strings
    df.fillna('', inplace=True)
    
    # Combine relevant columns into a single 'tags' string for feature extraction
    # We combine Category, Required_Skills, Difficulty, and Description
    df['tags'] = df['Category'] + ' ' + df['Required_Skills'] + ' ' + df['Difficulty'] + ' ' + df['Description']
    
    return df

def get_recommendations(user_profile, df, top_n=5):
    """
    Given a user_profile (string combining their interests, skills, etc.),
    returns the top_n recommended courses.
    """
    # 1. Add the user profile as a temporary "course" at the end of the dataframe
    # to easily compute TF-IDF and similarity against all courses.
    user_df = pd.DataFrame([{'Title': 'User Profile', 'tags': user_profile}])
    combined_df = pd.concat([df, user_df], ignore_index=True)
    
    # 2. Vectorize the tags using TF-IDF
    tfidf = TfidfVectorizer(stop_words='english')
    tfidf_matrix = tfidf.fit_transform(combined_df['tags'])
    
    # 3. Calculate cosine similarity
    # We want the similarity of the last item (user profile) against all other items (courses)
    cosine_sim = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1])
    
    # Flatten the similarity scores
    sim_scores = cosine_sim.flatten()
    
    # 4. Get the indices of the top_n most similar courses
    # argsort sorts from lowest to highest, so we take the last top_n elements and reverse
    top_indices = sim_scores.argsort()[-top_n:][::-1]
    
    # 5. Retrieve the courses and their scores
    recommendations = []
    for idx in top_indices:
        course = df.iloc[idx]
        score = sim_scores[idx]
        
        # Only recommend if there's some level of similarity (e.g., > 0)
        if score > 0:
            recommendations.append({
                'Course_ID': course['Course_ID'],
                'Title': course['Title'],
                'Category': course['Category'],
                'Difficulty': course['Difficulty'],
                'Duration': course['Duration'],
                'Required_Skills': course['Required_Skills'],
                'Description': course['Description'],
                'Similarity_Score': round(score * 100, 2) # Convert to percentage
            })
            
    return recommendations
