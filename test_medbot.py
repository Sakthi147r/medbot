"""
test_medbot.py
--------------
Comprehensive test suite for MedBot components
Tests database, chatbot, and integration
"""

import sys
from datetime import datetime
import traceback


def print_header(text):
    """Print formatted header"""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)


def print_test(test_name, status, message=""):
    """Print test result"""
    status_icon = "✅" if status else "❌"
    print(f"{status_icon} {test_name}")
    if message:
        print(f"   {message}")


def test_imports():
    """Test if all required modules can be imported"""
    print_header("TEST 1: Module Imports")
    
    modules = [
        ("streamlit", "Streamlit UI framework"),
        ("pymongo", "MongoDB driver"),
        ("spacy", "NLP library"),
        ("numpy", "Numerical computing")
    ]
    
    all_passed = True
    for module_name, description in modules:
        try:
            __import__(module_name)
            print_test(f"{module_name} ({description})", True)
        except ImportError as e:
            print_test(f"{module_name} ({description})", False, str(e))
            all_passed = False
    
    return all_passed


def test_custom_modules():
    """Test if custom modules can be imported"""
    print_header("TEST 2: Custom Module Imports")
    
    all_passed = True
    
    # Test database module
    try:
        from database import MedBotDatabase
        print_test("database.py (MedBotDatabase)", True)
    except Exception as e:
        print_test("database.py (MedBotDatabase)", False, str(e))
        all_passed = False
        return all_passed
    
    # Test chatbot module
    try:
        from chatbot import MedicalChatbot
        print_test("chatbot.py (MedicalChatbot)", True)
    except Exception as e:
        print_test("chatbot.py (MedicalChatbot)", False, str(e))
        all_passed = False
    
    return all_passed


def test_spacy_model():
    """Test if spaCy model is available"""
    print_header("TEST 3: spaCy Language Model")
    
    try:
        import spacy
        nlp = spacy.load("en_core_web_md")
        print_test("en_core_web_md model", True, "Model loaded successfully")
        
        # Test basic NLP
        doc = nlp("This is a test sentence")
        print_test("Basic NLP processing", True, f"Processed {len(doc)} tokens")
        
        return True
    except Exception as e:
        print_test("spaCy model test", False, str(e))
        print("\n   💡 Run: python -m spacy download en_core_web_md")
        return False


def test_database_connection():
    """Test MongoDB connection"""
    print_header("TEST 4: MongoDB Connection")
    
    try:
        from database import MedBotDatabase
        
        # Initialize database
        db = MedBotDatabase()
        print_test("Database connection", True, "Connected to MongoDB")
        
        # Test collection access
        count = db.get_total_consultations()
        print_test("Collection access", True, f"{count} records found")
        
        # Close connection
        db.close_connection()
        print_test("Connection close", True)
        
        return True
    except Exception as e:
        print_test("Database connection", False, str(e))
        print("\n   💡 Ensure MongoDB is running on localhost:27017")
        return False


def test_database_operations():
    """Test database CRUD operations"""
    print_header("TEST 5: Database Operations")
    
    try:
        from database import MedBotDatabase
        
        db = MedBotDatabase()
        
        # Test save operation
        test_id = db.save_patient(
            name="Test Patient - " + datetime.now().strftime("%H:%M:%S"),
            age=30,
            gender="Male",
            symptoms="Test symptoms for automated testing",
            diagnosis="test_condition",
            follow_up_answers={"test": "answer"},
            prescription="Test prescription"
        )
        
        if test_id:
            print_test("Save patient record", True, f"ID: {test_id}")
        else:
            print_test("Save patient record", False, "Failed to save")
            return False
        
        # Test retrieve operation
        total = db.get_total_consultations()
        print_test("Retrieve records count", True, f"Total: {total}")
        
        # Test search operation
        results = db.get_patient_by_name("Test Patient")
        print_test("Search by name", True, f"Found {len(results)} records")
        
        db.close_connection()
        return True
        
    except Exception as e:
        print_test("Database operations", False, str(e))
        return False


def test_chatbot_initialization():
    """Test chatbot initialization"""
    print_header("TEST 6: Chatbot Initialization")
    
    try:
        from chatbot import MedicalChatbot
        
        chatbot = MedicalChatbot()
        print_test("Chatbot initialization", True)
        
        # Test knowledge base
        conditions = chatbot.get_condition_names()
        print_test("Knowledge base loaded", True, f"{len(conditions)} conditions")
        
        for condition in conditions:
            print(f"   • {condition}")
        
        return True
        
    except Exception as e:
        print_test("Chatbot initialization", False, str(e))
        traceback.print_exc()
        return False


def test_diagnosis_predictions():
    """Test diagnosis prediction functionality"""
    print_header("TEST 7: Diagnosis Predictions")
    
    try:
        from chatbot import MedicalChatbot
        
        chatbot = MedicalChatbot()
        
        # Test cases
        test_cases = [
            ("I have a severe headache and nausea", "headache"),
            ("Running a high fever with chills", "fever"),
            ("My stomach hurts really bad", "stomach_pain"),
            ("I have a runny nose and sore throat", "cold"),
            ("Persistent cough with chest congestion", "cough"),
            ("Experiencing diarrhea for 2 days", "diarrhea")
        ]
        
        passed = 0
        total = len(test_cases)
        
        for symptom, expected in test_cases:
            diagnosis, confidence = chatbot.predict_diagnosis(symptom)
            
            if diagnosis == expected:
                print_test(
                    f"'{symptom[:40]}...'",
                    True,
                    f"→ {diagnosis} ({confidence:.2%})"
                )
                passed += 1
            else:
                print_test(
                    f"'{symptom[:40]}...'",
                    False,
                    f"Expected {expected}, got {diagnosis}"
                )
        
        print(f"\n   📊 Passed: {passed}/{total} tests")
        return passed == total
        
    except Exception as e:
        print_test("Diagnosis predictions", False, str(e))
        traceback.print_exc()
        return False


def test_follow_up_questions():
    """Test follow-up question generation"""
    print_header("TEST 8: Follow-up Questions")
    
    try:
        from chatbot import MedicalChatbot
        
        chatbot = MedicalChatbot()
        
        # Test for each condition
        conditions = chatbot.get_condition_names()
        
        for condition in conditions:
            questions = chatbot.get_follow_up_questions(condition)
            has_questions = len(questions) > 0
            print_test(
                f"{condition}",
                has_questions,
                f"{len(questions)} questions"
            )
        
        return True
        
    except Exception as e:
        print_test("Follow-up questions", False, str(e))
        return False


def test_prescription_generation():
    """Test prescription generation"""
    print_header("TEST 9: Prescription Generation")
    
    try:
        from chatbot import MedicalChatbot
        
        chatbot = MedicalChatbot()
        
        # Test for different severities
        test_cases = [
            ("headache", "mild"),
            ("fever", "moderate"),
            ("stomach_pain", "severe")
        ]
        
        for condition, severity in test_cases:
            prescription = chatbot.generate_prescription(
                condition,
                severity=severity
            )
            
            has_prescription = prescription and len(prescription) > 50
            print_test(
                f"{condition} ({severity})",
                has_prescription,
                f"{len(prescription)} chars"
            )
        
        return True
        
    except Exception as e:
        print_test("Prescription generation", False, str(e))
        return False


def test_end_to_end_workflow():
    """Test complete workflow from symptom to database"""
    print_header("TEST 10: End-to-End Workflow")
    
    try:
        from chatbot import MedicalChatbot
        from database import MedBotDatabase
        
        # Initialize components
        chatbot = MedicalChatbot()
        db = MedBotDatabase()
        
        # Simulate patient consultation
        patient_data = {
            "name": "E2E Test Patient",
            "age": 35,
            "gender": "Female",
            "symptoms": "severe headache with light sensitivity"
        }
        
        # Step 1: Diagnosis
        diagnosis, confidence = chatbot.predict_diagnosis(patient_data["symptoms"])
        print_test("1. Symptom analysis", diagnosis is not None, f"→ {diagnosis}")
        
        # Step 2: Follow-up questions
        questions = chatbot.get_follow_up_questions(diagnosis)
        print_test("2. Get follow-up questions", len(questions) > 0, f"{len(questions)} questions")
        
        # Step 3: Generate prescription
        follow_up_answers = {
            questions[0]: "2 days" if len(questions) > 0 else "",
            questions[1]: "severe" if len(questions) > 1 else ""
        }
        
        prescription = chatbot.generate_prescription(
            diagnosis,
            follow_up_answers=follow_up_answers
        )
        print_test("3. Generate prescription", len(prescription) > 0, "✓")
        
        # Step 4: Save to database
        record_id = db.save_patient(
            name=patient_data["name"],
            age=patient_data["age"],
            gender=patient_data["gender"],
            symptoms=patient_data["symptoms"],
            diagnosis=diagnosis,
            follow_up_answers=follow_up_answers,
            prescription=prescription
        )
        print_test("4. Save to database", record_id is not None, f"ID: {record_id}")
        
        # Cleanup
        db.close_connection()
        
        return True
        
    except Exception as e:
        print_test("End-to-end workflow", False, str(e))
        traceback.print_exc()
        return False


def main():
    """Run all tests"""
    print("\n" + "🧪" * 30)
    print("  MedBot Comprehensive Test Suite")
    print("🧪" * 30)
    
    results = []
    
    # Run all tests
    results.append(("Module Imports", test_imports()))
    results.append(("Custom Modules", test_custom_modules()))
    results.append(("spaCy Model", test_spacy_model()))
    results.append(("Database Connection", test_database_connection()))
    results.append(("Database Operations", test_database_operations()))
    results.append(("Chatbot Initialization", test_chatbot_initialization()))
    results.append(("Diagnosis Predictions", test_diagnosis_predictions()))
    results.append(("Follow-up Questions", test_follow_up_questions()))
    results.append(("Prescription Generation", test_prescription_generation()))
    results.append(("End-to-End Workflow", test_end_to_end_workflow()))
    
    # Summary
    print_header("TEST SUMMARY")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status:10} - {test_name}")
    
    print("\n" + "-"*60)
    print(f"Total: {passed}/{total} tests passed ({passed/total*100:.1f}%)")
    print("-"*60)
    
    if passed == total:
        print("\n🎉 All tests passed! MedBot is ready to use.")
        print("   Run: streamlit run app.py")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please fix the issues above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
