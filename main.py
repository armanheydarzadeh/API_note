from flask import Flask
from flask_restful import Resource, Api , reqparse , abort
import uuid

app = Flask(__name__)
api = Api(app)

notes = [{"id" : "610e83c1-fa8b-48a2-8d95-30858c3e7205" , "content" : "test content"}]

parser = reqparse.RequestParser()
parser.add_argument("content")


class NoteList(Resource):
    def get(self):
        return notes
    def post(self):
        args = parser.parse_args()
        if not args.get("content"):
            abort(400 , message = "there was no content in the payload")

        notes.append({"id" : str(uuid.uuid4()) , "content" : args.get("content") })
        return {"detail" : "note created successfully" }, 201

api.add_resource(NoteList, '/notes')