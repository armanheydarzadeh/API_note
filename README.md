# API_note
Notes REST API

A simple RESTful API developed using Python, Flask, and Flask-RESTful. This project demonstrates the fundamentals of API development, HTTP methods, JSON data handling, and request processing.

Features

- GET: Retrieve all stored notes.
- POST: Create new notes.
- UUID: Generate unique identifiers for each note.
- Request Parsing: Extract and validate incoming request data.
- Error Handling: Return HTTP 400 when note content is missing.
- JSON Responses: Exchange data using JSON format.
- HTTP Status Codes: Return appropriate status codes, including 201 for successful note creation.

Technologies Used

- Python
- Flask
- Flask-RESTful
- REST API
- JSON
- UUID

Installation

Install the required libraries:

pip install flask flask-restful

Running the Project

Run the application:

python main.py

The API will be available at:

http://127.0.0.1:5000

API Endpoints

Method| Endpoint| Description
GET| "/notes"| Retrieve all notes
POST| "/notes"| Create a new note

Example POST Request

{
    "content": "Learning Python REST API"
}

Example Response

{
    "detail": "note created successfully"
}

Status Code: "201 Created"

Learning Objectives

This project was developed to practice RESTful API development, understand client-server communication, work with HTTP methods, process JSON data, and apply Python object-oriented programming concepts.

Note

This project uses an in-memory list for data storage. Notes are not permanently stored and will be lost when the application stops.
