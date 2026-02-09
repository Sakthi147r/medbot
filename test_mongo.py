from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
print("Connected databases:", client.list_database_names())
