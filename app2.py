from flask import Flask, jsonify, request
import logic2
from marshmallow import Schema, fields, ValidationError

# validation for json input with marshmallow
class validation(Schema):
    title = fields.String(required=True)
    description = fields.String(required=True)
    priority = fields.Int(required = True)

class situationValidation(Schema):
    situation = fields.String(required = True)

class situationValueError(Exception):
    def __init__(self, message = "situation value must be 'done' or 'in_progress'") -> None:
        self.message = message
        super().__init__(self.message)

def situation_value_validation(situation_value):
    if situation_value != "done" and situation_value !="in_progress":
        raise situationValueError
    
app = Flask(__name__)

def data_gen(todo):
    datas = {
        "id" : todo.id,
        "title": todo.title,
        "description":todo.description,
        "priority":todo.priority,
        "situation": todo.todo_situation
    }
    return datas

@app.route("/create", methods = ["POST"])
def todo_creator():
    # serialization & validation
    try:
        schema = validation()
        data = schema.load(request.get_json())
    except ValidationError as err:
        return jsonify(err.messages), 400

    todo = logic2.create_todo(data["title"], data["description"], data["priority"])

    return jsonify(data_gen(todo))

@app.route("/get-todo/<int:id_>", methods = ["GET"])
def get_todo(id_):
    try:
        found_todo = logic2.get_todo(id_)
    except logic2.empty_todo_error as err:
        return jsonify({"erorr":err.message})
    except logic2.not_found_error as err:
        return jsonify({"error":err.message})
    return jsonify(data_gen(found_todo))

@app.route("/get-all-todos")
def get_all_todos():
    try:
        all_todos = logic2.get_all_todos()
    except logic2.empty_todo_error as err:
        return jsonify({"result":err.message})
    return jsonify(all_todos)

@app.route("/update/<int:id_>", methods = ["PUT"])
def update_todo(id_):
    try:
        schema = validation()
        data = schema.load(request.get_json())
        update_data = logic2.update_todo(id_, title = data["title"], description = data["description"], priority = data["priority"])
    except ValidationError as err:
        return jsonify({"error":err.messages})
    except logic2.empty_todo_error as err:
        return jsonify({"error":err.message})
    except logic2.not_found_error as err:
        return jsonify({"error":err.message})
    return jsonify(data_gen(update_data))

@app.route("/delete/<int:id_>", methods = ["DELETE"])
def delete_todo(id_):
    try:
        result = logic2.delete_todo(id_)
        return result
    except logic2.empty_todo_error as err:
        return jsonify({"result":err.message})
    except logic2.not_found_error as err:
        return jsonify({"result":err.message})

@app.route("/update-situation/<int:id_>", methods = ["PATCH"])
def update_todo_situation(id_):
    try:
        schema = situationValidation()
        situation_data = schema.load(request.get_json())
        situation_value_validation(situation_data["situation"])
        update_todo = logic2.update_todo_situation(id_, situation = situation_data["situation"])
        return {"successful":data_gen(update_todo)}
    except situationValueError as err:
        return jsonify({"error":err.message})
    except ValidationError as err:
        return jsonify({"error":err.messages})
    except logic2.empty_todo_error as err:
        return jsonify({"error":err.message})
    except logic2.not_found_error as err:
        return jsonify({"error":err.message})
    
@app.route("/highest-priority")
def get_highest_priority():
    try:
        todo_highest_priority = logic2.get_highest_priority()
        return jsonify({"result":data_gen(todo_highest_priority)})
    except logic2.empty_todo_error as err:
        return jsonify({"error":err.message})
    
@app.route("/works-done")
def get_works_done():
    number_for_key = 1
    all_works_done = {}
    try:
        todos_works_done_list = logic2.get_works_done()
        for todo in todos_works_done_list:
            all_works_done[str(number_for_key)] = data_gen(todo)
            number_for_key += 1
        return jsonify(all_works_done)
    except logic2.empty_todo_error as err:
        return jsonify({"error":err.message})
    except logic2.works_done_empty_error as err:
        return jsonify({"error":err.message})