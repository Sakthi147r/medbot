"""
app.py
------
MedBot - Medical Chatbot Streamlit Application
Main UI for symptom analysis and diagnosis
"""

import streamlit as st
from datetime import datetime
import sys
import traceback

# Import custom modules
try:
    from chatbot import MedicalChatbot
    from database import MedBotDatabase
except ImportError as e:
    st.error(f"Error importing modules: {e}")
    st.stop()


# Page configuration
st.set_page_config(
    page_title="MedBot - Medical Assistant",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .success-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        margin: 1rem 0;
    }
    .warning-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #fff3cd;
        border: 1px solid #ffeeba;
        margin: 1rem 0;
    }
    .info-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)


# Initialize session state
def init_session_state():
    """Initialize session state variables"""
    if 'chatbot' not in st.session_state:
        st.session_state.chatbot = None
    if 'database' not in st.session_state:
        st.session_state.database = None
    if 'diagnosis' not in st.session_state:
        st.session_state.diagnosis = None
    if 'confidence' not in st.session_state:
        st.session_state.confidence = 0.0
    if 'follow_up_answers' not in st.session_state:
        st.session_state.follow_up_answers = {}
    if 'prescription' not in st.session_state:
        st.session_state.prescription = None
    if 'analysis_complete' not in st.session_state:
        st.session_state.analysis_complete = False


def initialize_components():
    """Initialize chatbot and database components"""
    try:
        if st.session_state.chatbot is None:
            with st.spinner("Loading Medical AI Model..."):
                st.session_state.chatbot = MedicalChatbot()
        
        if st.session_state.database is None:
            with st.spinner("Connecting to Database..."):
                st.session_state.database = MedBotDatabase()
        
        return True
    except Exception as e:
        st.error(f"❌ Initialization Error: {str(e)}")
        st.error("Please check that MongoDB is running and spaCy model is installed.")
        st.code("python -m spacy download en_core_web_md")
        return False


def main():
    """Main application function"""
    
    # Initialize session state
    init_session_state()
    
    # Header
    st.markdown('<h1 class="main-header">🏥 MedBot</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">AI-Powered Medical Assistant for Symptom Analysis</p>', 
                unsafe_allow_html=True)
    
    # Initialize components
    if not initialize_components():
        st.stop()
    
    # Sidebar - Information and Statistics
    with st.sidebar:
        st.image("https://img.icons8.com/color/96/000000/chatbot.png", width=100)
        st.title("ℹ️ About MedBot")
        st.write("""
        MedBot is an AI-powered medical assistant that helps analyze symptoms 
        and provides preliminary health guidance.
        """)
        
        st.markdown("---")
        
        # Statistics
        st.subheader("📊 Statistics")
        try:
            total_consultations = st.session_state.database.get_total_consultations()
            st.metric("Total Consultations", total_consultations)
        except:
            st.metric("Total Consultations", "N/A")
        
        st.markdown("---")
        
        # Supported conditions
        st.subheader("🩺 Supported Conditions")
        conditions = st.session_state.chatbot.get_condition_names()
        for condition in conditions:
            st.write(f"• {condition.replace('_', ' ').title()}")
        
        st.markdown("---")
        
        # Disclaimer
        st.warning("""
        ⚠️ **Medical Disclaimer**
        
        This tool provides preliminary guidance only. 
        Always consult a licensed healthcare professional 
        for proper diagnosis and treatment.
        """)
    
    # Main content area
    st.markdown("---")
    
    # Patient Information Section
    st.header("👤 Patient Information")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        patient_name = st.text_input("Full Name*", placeholder="John Doe")
    
    with col2:
        patient_age = st.number_input("Age*", min_value=1, max_value=120, value=25)
    
    with col3:
        patient_gender = st.selectbox("Gender*", ["Male", "Female", "Other", "Prefer not to say"])
    
    st.markdown("---")
    
    # Symptoms Section
    st.header("🩺 Symptom Analysis")
    
    symptoms_input = st.text_area(
        "Describe your symptoms in detail*",
        placeholder="Example: I have a severe headache with nausea and sensitivity to light...",
        height=120,
        help="Be as descriptive as possible. Include duration, intensity, and any other relevant details."
    )
    
    # Analyze button
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        analyze_button = st.button("🔍 Analyze Symptoms", type="primary", use_container_width=True)
    
    # Process analysis
    if analyze_button:
        # Validation
        if not patient_name or not symptoms_input:
            st.error("❌ Please fill in all required fields (Name and Symptoms)")
        elif len(symptoms_input.strip()) < 10:
            st.error("❌ Please provide more detailed symptom description (at least 10 characters)")
        else:
            # Perform diagnosis
            with st.spinner("🔄 Analyzing symptoms..."):
                diagnosis, confidence = st.session_state.chatbot.predict_diagnosis(symptoms_input)
                
                if diagnosis:
                    st.session_state.diagnosis = diagnosis
                    st.session_state.confidence = confidence
                    st.session_state.follow_up_answers = {}
                    st.session_state.prescription = None
                    st.session_state.analysis_complete = False
                    
                    st.success(f"✅ Analysis Complete!")
                else:
                    st.error("❌ Unable to identify condition. Please consult a healthcare professional.")
                    st.session_state.diagnosis = None
    
    # Display diagnosis results
    if st.session_state.diagnosis:
        st.markdown("---")
        st.header("📋 Diagnosis Results")
        
        # Display diagnosis with confidence
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown(f"### Predicted Condition: **{st.session_state.diagnosis.replace('_', ' ').title()}**")
        
        with col2:
            confidence_percent = st.session_state.confidence * 100
            st.metric("Confidence Level", f"{confidence_percent:.1f}%")
        
        # Confidence interpretation
        if st.session_state.confidence >= 0.7:
            st.info("🟢 High confidence match based on symptom analysis")
        elif st.session_state.confidence >= 0.4:
            st.warning("🟡 Moderate confidence match - please answer follow-up questions for better accuracy")
        else:
            st.warning("🟠 Low confidence match - consider consulting a healthcare professional")
        
        st.markdown("---")
        
        # Follow-up Questions Section
        st.header("❓ Follow-up Questions")
        st.write("Please answer these questions to help refine the diagnosis:")
        
        follow_up_questions = st.session_state.chatbot.get_follow_up_questions(
            st.session_state.diagnosis
        )
        
        # Create form for follow-up questions
        with st.form("follow_up_form"):
            for i, question in enumerate(follow_up_questions):
                answer = st.text_input(
                    f"**Q{i+1}:** {question}",
                    key=f"followup_{i}",
                    placeholder="Your answer..."
                )
                if answer:
                    st.session_state.follow_up_answers[question] = answer
            
            submit_followup = st.form_submit_button(
                "📝 Submit Answers & Generate Prescription",
                type="primary",
                use_container_width=True
            )
            
            if submit_followup:
                if len(st.session_state.follow_up_answers) < len(follow_up_questions):
                    st.warning("⚠️ Please answer all follow-up questions for accurate prescription")
                else:
                    # Generate prescription
                    with st.spinner("🔄 Generating personalized prescription..."):
                        prescription = st.session_state.chatbot.generate_prescription(
                            st.session_state.diagnosis,
                            follow_up_answers=st.session_state.follow_up_answers
                        )
                        st.session_state.prescription = prescription
                        st.session_state.analysis_complete = True
                        st.success("✅ Prescription generated successfully!")
        
        # Display Prescription
        if st.session_state.prescription:
            st.markdown("---")
            st.header("💊 Medical Prescription & Recommendations")
            
            # Display prescription in a nice box
            st.markdown(
                f'<div class="info-box">{st.session_state.prescription}</div>',
                unsafe_allow_html=True
            )
            
            # Save to Database Button
            st.markdown("---")
            col1, col2, col3 = st.columns([1, 1, 1])
            
            with col2:
                save_button = st.button(
                    "💾 Save Consultation to Database",
                    type="primary",
                    use_container_width=True
                )
                
                if save_button:
                    try:
                        # Save to MongoDB
                        record_id = st.session_state.database.save_patient(
                            name=patient_name,
                            age=patient_age,
                            gender=patient_gender,
                            symptoms=symptoms_input,
                            diagnosis=st.session_state.diagnosis,
                            follow_up_answers=st.session_state.follow_up_answers,
                            prescription=st.session_state.prescription
                        )
                        
                        if record_id:
                            st.success(f"✅ Consultation saved successfully! Record ID: {record_id}")
                            st.balloons()
                        else:
                            st.error("❌ Failed to save consultation to database")
                    
                    except Exception as e:
                        st.error(f"❌ Database Error: {str(e)}")
    
    # Footer
    st.markdown("---")
    st.markdown("""
        <div style='text-align: center; color: #666; padding: 2rem 0;'>
            <p><strong>MedBot v1.0</strong> | Powered by spaCy NLP & MongoDB</p>
            <p>🏥 For educational and informational purposes only</p>
            <p>⚠️ In case of emergency, call 911 or visit the nearest emergency room</p>
        </div>
    """, unsafe_allow_html=True)


# Run the app
if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        st.error(f"❌ Application Error: {str(e)}")
        st.error("Stack trace:")
        st.code(traceback.format_exc())
