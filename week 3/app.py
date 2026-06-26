import streamlit as st
import recommender

# Set up the page layout
st.set_page_config(page_title="Course Recommendation System", layout="wide", page_icon="🎓")

# Load the dataset
@st.cache_data
def load_course_data():
    return recommender.load_data('courses_dataset.csv')

df = load_course_data()

# App Title
st.title("🎓 Intelligent Course Recommendation System")
st.markdown("Find the perfect courses tailored to your skills, experience, and career goals!")

st.sidebar.header("Your Profile")

# Input Form in the sidebar
with st.sidebar.form("user_profile_form"):
    experience_level = st.selectbox(
        "Experience Level",
        ["Beginner", "Intermediate", "Advanced"]
    )
    
    interests = st.text_input(
        "What are you interested in?",
        placeholder="e.g., Deep Learning, Web Dev, Data Analysis"
    )
    
    current_skills = st.text_input(
        "What skills do you already have?",
        placeholder="e.g., Python, SQL, Math"
    )
    
    goals = st.text_area(
        "What is your career goal?",
        placeholder="e.g., Become a Data Scientist, Build Mobile Apps"
    )
    
    submitted = st.form_submit_button("Get Recommendations")

if submitted:
    if not interests and not current_skills and not goals:
        st.warning("Please provide some information about your interests or skills to get recommendations!")
    else:
        st.subheader("🎯 Your Top Recommendations")
        
        # Combine user inputs into a single profile string
        user_profile = f"{experience_level} {interests} {current_skills} {goals}"
        
        # Get recommendations
        recommendations = recommender.get_recommendations(user_profile, df, top_n=5)
        
        if not recommendations:
            st.info("We couldn't find any exact matches. Try broadening your interests!")
        else:
            for rec in recommendations:
                with st.container():
                    st.markdown(f"### {rec['Title']}")
                    
                    # Columns for metadata
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.markdown(f"**Category:** {rec['Category']}")
                    with col2:
                        st.markdown(f"**Difficulty:** {rec['Difficulty']}")
                    with col3:
                        st.markdown(f"**Duration:** {rec['Duration']}")
                    with col4:
                        st.markdown(f"**Match:** {rec['Similarity_Score']}%")
                    
                    st.markdown(f"**Required Skills:** {rec['Required_Skills']}")
                    st.markdown(f"{rec['Description']}")
                    
                    # Explainability: Why was this recommended?
                    st.info(f"**Why Recommended?** This {rec['Difficulty'].lower()} level course in {rec['Category']} strongly matches your profile based on keywords like: {', '.join(set(interests.split() + current_skills.split()).intersection(set(rec['Description'].split() + rec['Required_Skills'].split() + rec['Category'].split())))} and its overall semantic similarity ({rec['Similarity_Score']}%).")
                    
                    st.divider()

# Footer
st.markdown("---")
st.markdown("*Built with Streamlit & Scikit-Learn for AI/ML Internship Week 3*")
