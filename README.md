# 🏥 MedBot - AI-Powered Medical Chatbot

A complete medical chatbot application built with Python, Streamlit, spaCy NLP, and MongoDB for symptom analysis and preliminary medical guidance.

## 📋 Table of Contents
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Running the Application](#running-the-application)
- [Usage Guide](#usage-guide)
- [Supported Conditions](#supported-conditions)
- [Database Schema](#database-schema)
- [Testing](#testing)
- [Important Disclaimers](#important-disclaimers)

## ✨ Features

- **🩺 Symptom Analysis**: Natural language processing for understanding patient symptoms
- **🤖 AI-Powered Diagnosis**: Uses spaCy NLP for intelligent symptom-to-condition matching
- **❓ Dynamic Follow-up Questions**: Context-aware questions to refine diagnosis
- **💊 Personalized Prescriptions**: Severity-based medical recommendations
- **💾 MongoDB Integration**: Persistent storage of all patient consultations
- **📊 Statistics Dashboard**: Track total consultations and system usage
- **🎨 Modern UI**: Clean, responsive Streamlit interface
- **🔒 Data Privacy**: All data stored locally in MongoDB

## 🛠 Technology Stack

| Technology | Purpose |
|------------|---------|
| **Python 3.9+** | Core programming language |
| **Streamlit** | Web UI framework |
| **spaCy (en_core_web_md)** | NLP and semantic analysis |
| **MongoDB** | NoSQL database for patient records |
| **pymongo** | MongoDB driver for Python |
| **NumPy** | Numerical computations |

## 📁 Project Structure

```
medbot-mongo/
│
├── app.py                  # Streamlit UI (main application)
├── chatbot.py              # NLP and diagnosis logic
├── database.py             # MongoDB operations
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 📦 Prerequisites

Before installing MedBot, ensure you have:

1. **Python 3.9 or higher**
   ```bash
   python --version
   ```

2. **MongoDB Community Server**
   - Download from: https://www.mongodb.com/try/download/community
   - Default installation runs on `localhost:27017`

3. **pip** (Python package manager)
   ```bash
   pip --version
   ```

## 🚀 Installation

### Step 1: Clone or Download the Project

```bash
# If you have the files, navigate to the project directory
cd medbot-mongo
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Download spaCy Language Model

```bash
python -m spacy download en_core_web_md
```

This downloads the medium-sized English model (~40MB) with word vectors for semantic similarity.

### Step 5: Start MongoDB

**On Windows:**
```bash
# If MongoDB is installed as a service
net start MongoDB

# Or run manually
mongod --dbpath C:\data\db
```

**On macOS:**
```bash
# Using Homebrew
brew services start mongodb-community

# Or run manually
mongod --config /usr/local/etc/mongod.conf
```

**On Linux:**
```bash
# Using systemd
sudo systemctl start mongod

# Or run manually
mongod --dbpath /var/lib/mongodb
```

### Step 6: Verify MongoDB Connection

```bash
# Test MongoDB connection
python database.py
```

You should see:
```
✅ Successfully connected to MongoDB
📁 Database: medbot_db
📋 Collection: patient_logs
```

## 🏃 Running the Application

### Method 1: Run with Streamlit (Recommended)

```bash
streamlit run app.py
```

The application will open automatically in your browser at `http://localhost:8501`

### Method 2: Specify Port

```bash
streamlit run app.py --server.port 8080
```

### Method 3: Run in Headless Mode

```bash
streamlit run app.py --server.headless true
```

## 📖 Usage Guide

### 1. Enter Patient Information
- **Name**: Patient's full name (required)
- **Age**: Patient's age between 1-120 (required)
- **Gender**: Select from dropdown (required)

### 2. Describe Symptoms
Enter detailed symptom description in the text area. Examples:
- "I have a severe headache with nausea and light sensitivity"
- "Running a high fever with chills and body aches"
- "Persistent cough with chest congestion for 3 days"

### 3. Click "Analyze Symptoms"
The system will:
- Process symptoms using NLP
- Predict the most likely condition
- Display confidence level

### 4. Answer Follow-up Questions
Based on the diagnosis, answer specific questions like:
- Duration of symptoms
- Severity level
- Associated symptoms
- Recent activities or food intake

### 5. Review Prescription
System generates personalized recommendations including:
- Medication suggestions
- Home remedies
- Warning signs
- When to seek professional help

### 6. Save Consultation
Click "Save Consultation to Database" to store the record in MongoDB.

## 🩺 Supported Conditions

MedBot currently supports analysis for:

1. **Headache**
   - Keywords: headache, migraine, head pain, etc.
   - Severity-based prescriptions

2. **Fever**
   - Keywords: fever, high temperature, chills, etc.
   - Temperature-based guidance

3. **Common Cold**
   - Keywords: cold, runny nose, congestion, etc.
   - Symptom relief recommendations

4. **Stomach Pain**
   - Keywords: stomach ache, abdominal pain, etc.
   - Location and type-based advice

5. **Cough**
   - Keywords: cough, chest congestion, etc.
   - Dry vs. wet cough differentiation

6. **Diarrhea**
   - Keywords: diarrhea, loose stools, etc.
   - Hydration and diet guidance

## 🗄 Database Schema

### Collection: `patient_logs`

```json
{
  "_id": ObjectId("..."),
  "name": "John Doe",
  "age": 30,
  "gender": "Male",
  "symptoms": "severe headache with nausea",
  "diagnosis": "headache",
  "follow_up_answers": {
    "duration": "2 days",
    "severity": "severe"
  },
  "prescription": "Rest in dark room, take medication...",
  "timestamp": ISODate("2024-01-15T10:30:00Z"),
  "date": "2024-01-15 10:30:00"
}
```

## 🧪 Testing

### Test Individual Components

**Test Database Connection:**
```bash
python database.py
```

**Test Chatbot Logic:**
```bash
python chatbot.py
```

Expected output includes test symptom analysis and confidence scores.

### Test Full Application

1. Start MongoDB
2. Run `streamlit run app.py`
3. Enter test data:
   - Name: Test Patient
   - Age: 25
   - Gender: Male
   - Symptoms: "I have a headache and fever"
4. Verify diagnosis and prescription generation
5. Check MongoDB for saved record

## ⚠️ Important Disclaimers

### Medical Disclaimer
**MedBot is for educational and informational purposes only.**

- ❌ NOT a substitute for professional medical advice
- ❌ NOT for diagnosing medical conditions
- ❌ NOT for prescribing medication
- ✅ Always consult licensed healthcare professionals
- 🚨 In emergencies, call 911 immediately

### Data Privacy
- All data is stored locally on your machine
- No data is sent to external servers
- Ensure MongoDB is properly secured in production
- Follow HIPAA/GDPR guidelines if handling real patient data

### Limitations
- Limited to 6 common conditions
- Basic NLP matching (not deep learning diagnostic AI)
- Requires human medical professional for actual diagnosis
- Prescriptions are general guidelines only

## 🔧 Troubleshooting

### MongoDB Connection Error
```
❌ Failed to connect to MongoDB
```
**Solution**: Ensure MongoDB is running on `localhost:27017`

### spaCy Model Not Found
```
❌ spaCy model not found
```
**Solution**: Run `python -m spacy download en_core_web_md`

### Import Errors
```
ModuleNotFoundError: No module named 'streamlit'
```
**Solution**: Run `pip install -r requirements.txt`

### Port Already in Use
```
Port 8501 is already in use
```
**Solution**: Run `streamlit run app.py --server.port 8080`

## 📝 Future Enhancements

- [ ] Add more medical conditions (respiratory, cardiovascular, etc.)
- [ ] Implement deep learning models for better accuracy
- [ ] Multi-language support
- [ ] Patient history tracking
- [ ] Export consultation reports as PDF
- [ ] Integration with telemedicine APIs
- [ ] Voice input for symptoms
- [ ] Image analysis for visual symptoms

## 👨‍💻 Development

### Adding New Conditions

Edit `chatbot.py` and add to `_build_knowledge_base()`:

```python
"new_condition": {
    "keywords": ["keyword1", "keyword2"],
    "follow_up_questions": [
        "Question 1?",
        "Question 2?"
    ],
    "severity_keywords": {
        "mild": ["mild"],
        "moderate": ["moderate"],
        "severe": ["severe"]
    },
    "prescription_logic": {
        "mild": "Mild prescription",
        "moderate": "Moderate prescription",
        "severe": "Severe prescription"
    }
}
```

## 📄 License

This project is for educational purposes. Use responsibly and ethically.

## 🙏 Acknowledgments

- **spaCy**: Fast and accurate NLP library
- **Streamlit**: Excellent framework for data applications
- **MongoDB**: Flexible NoSQL database
- **Python Community**: Amazing ecosystem

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review MongoDB and spaCy documentation
3. Verify all dependencies are installed correctly

---

**Built with ❤️ for healthcare education and innovation**

**⚕️ Remember: When in doubt, always consult a real doctor!**
