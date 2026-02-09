"""
database.py
-----------
MongoDB database operations for MedBot
Handles all database connections and CRUD operations
"""

from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
from datetime import datetime
import sys


class MedBotDatabase:
    """
    MongoDB database handler for MedBot application
    """
    
    def __init__(self, connection_string="mongodb://localhost:27017/", 
                 db_name="medbot_db", collection_name="patient_logs"):
        """
        Initialize MongoDB connection
        
        Args:
            connection_string (str): MongoDB connection URI
            db_name (str): Database name
            collection_name (str): Collection name for patient logs
        """
        self.connection_string = connection_string
        self.db_name = db_name
        self.collection_name = collection_name
        self.client = None
        self.db = None
        self.collection = None
        
        # Establish connection
        self._connect()
    
    def _connect(self):
        """
        Establish connection to MongoDB and create database/collection if needed
        """
        try:
            # Create MongoDB client with timeout
            self.client = MongoClient(
                self.connection_string,
                serverSelectionTimeoutMS=5000
            )
            
            # Test the connection
            self.client.admin.command('ping')
            
            # Access/create database and collection
            self.db = self.client[self.db_name]
            self.collection = self.db[self.collection_name]
            
            print(f"✅ Successfully connected to MongoDB")
            print(f"📁 Database: {self.db_name}")
            print(f"📋 Collection: {self.collection_name}")
            
        except (ConnectionFailure, ServerSelectionTimeoutError) as e:
            print(f"❌ Failed to connect to MongoDB: {e}")
            print("⚠️  Please ensure MongoDB is running on localhost:27017")
            print("   Start MongoDB with: mongod --dbpath /path/to/data")
            sys.exit(1)
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            sys.exit(1)
    
    def save_patient(self, name, age, gender, symptoms, diagnosis, 
                    follow_up_answers=None, prescription=None):
        """
        Save patient consultation data to MongoDB
        
        Args:
            name (str): Patient name
            age (int): Patient age
            gender (str): Patient gender
            symptoms (str): Patient symptoms description
            diagnosis (str): Predicted diagnosis
            follow_up_answers (dict): Follow-up question answers
            prescription (str): Medical prescription/advice
            
        Returns:
            str: Inserted document ID or None if failed
        """
        try:
            # Create patient document
            patient_document = {
                "name": name,
                "age": age,
                "gender": gender,
                "symptoms": symptoms,
                "diagnosis": diagnosis,
                "follow_up_answers": follow_up_answers or {},
                "prescription": prescription or "No prescription generated",
                "timestamp": datetime.now(),
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            # Insert document into collection
            result = self.collection.insert_one(patient_document)
            
            print(f"✅ Patient record saved with ID: {result.inserted_id}")
            return str(result.inserted_id)
            
        except Exception as e:
            print(f"❌ Error saving patient data: {e}")
            return None
    
    def get_all_patients(self, limit=100):
        """
        Retrieve all patient records
        
        Args:
            limit (int): Maximum number of records to retrieve
            
        Returns:
            list: List of patient documents
        """
        try:
            patients = list(self.collection.find().sort("timestamp", -1).limit(limit))
            return patients
        except Exception as e:
            print(f"❌ Error retrieving patient data: {e}")
            return []
    
    def get_patient_by_name(self, name):
        """
        Retrieve patient records by name
        
        Args:
            name (str): Patient name to search
            
        Returns:
            list: List of matching patient documents
        """
        try:
            patients = list(self.collection.find({"name": {"$regex": name, "$options": "i"}}))
            return patients
        except Exception as e:
            print(f"❌ Error searching patient data: {e}")
            return []
    
    def get_total_consultations(self):
        """
        Get total number of consultations
        
        Returns:
            int: Total consultation count
        """
        try:
            return self.collection.count_documents({})
        except Exception as e:
            print(f"❌ Error counting documents: {e}")
            return 0
    
    def close_connection(self):
        """
        Close MongoDB connection
        """
        if self.client:
            self.client.close()
            print("🔌 MongoDB connection closed")


# Test the database connection when run directly
if __name__ == "__main__":
    print("Testing MedBot Database Connection...")
    print("-" * 50)
    
    # Initialize database
    db = MedBotDatabase()
    
    # Test save operation
    print("\n🧪 Testing save operation...")
    test_id = db.save_patient(
        name="Test Patient",
        age=30,
        gender="Male",
        symptoms="headache and fever",
        diagnosis="Common Flu",
        follow_up_answers={"duration": "2 days"},
        prescription="Rest and drink plenty of fluids"
    )
    
    if test_id:
        print(f"✅ Test record saved successfully: {test_id}")
    
    # Get total consultations
    total = db.get_total_consultations()
    print(f"\n📊 Total consultations in database: {total}")
    
    # Close connection
    db.close_connection()
