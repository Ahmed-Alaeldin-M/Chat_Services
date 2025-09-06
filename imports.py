from pymongo import MongoClient
from pydantic import BaseModel,EmailStr,model_validator
from typing_extensions import Self
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv, find_dotenv
import os
from datetime import datetime
from bson import ObjectId
load_dotenv(find_dotenv())
db = MongoClient(host=os.environ.get("MongoDB"))
