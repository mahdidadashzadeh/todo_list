todos = []
class EmptyTodoListError(Exception):
    def __init__(self, message = "todo is empty"):
        self.message = message
        super().__init__(self.message)

class NotFoundError(Exception):
    def __init__(self, message = "user is not found"):
        self.message = message
        super().__init__(self.message)

class worksDoneEmptyError(Exception):
    def __init__(self, message = "There is no work done") -> None:
        self.message = message
        super().__init__(self.message)

class Todo:
    todo_situation = "in_progress"
    def __init__(self, id_, title, description, priority , todo_situation = "in_progress") -> None:
        self.id = id_
        self.title = title
        self.description = description
        self.priority = priority
        self.todo_situation = todo_situation

    def __repr__(self) -> str:
        return self.title

id_counter = 0
def create_todo(title, description, priority) -> Todo:
    global id_counter
    id_counter += 1
    todo = Todo(id_counter, title, description, priority)
    todos.append(todo)

    return todo

def find_todo(id_):
    if len(todos) == 0:
        raise  EmptyTodoListError  
    
    for todo in todos:
        if todo.id == id_:
            return todo
        
    raise NotFoundError

def all_todos():
    if len(todos) == 0:
        raise EmptyTodoListError
    all_todos_dict = {}
    key_for_todo = 1
    for todo in todos:
        todo_data = {
            "title":todo.title,
            "description":todo.description,
            "priority":todo.priority,
            "id":todo.id,
            "situation":todo.todo_situation

        }
        all_todos_dict[str(key_for_todo)] = todo_data
        key_for_todo += 1
    return all_todos_dict


def update_todo(id_, title, description, priority):
    if len(todos) == 0:
        raise EmptyTodoListError
    for todo in todos:
        if todo.id == id_:
            todo.title = title
            todo.description = description
            todo.priority = priority
            return todo
    raise NotFoundError

def delete_todo(id_):
    if len(todos) == 0:
        raise EmptyTodoListError
    for todo in todos:
        if todo.id == id_:
            todos.remove(todo)
            return {"result":f"Todo with id {id_} was successfully deleted"}
    raise NotFoundError

def update_todo_situation(id_, situation):
    if len(todos) == 0:
        raise EmptyTodoListError
    for todo in todos:
        if todo.id == id_:
            todo.todo_situation = situation
            return todo 
    raise NotFoundError

def get_highest_priority():
    if len(todos) == 0:
        raise EmptyTodoListError

    highest = todos[0].priority
    highest_priority_obj = todos[0]
    for todo in todos: 
        if todo.priority < highest:
            highest = todo.priority
            highest_priority_obj = todo
    return highest_priority_obj
def get_works_done():
    if len(todos) == 0:
        raise EmptyTodoListError
    
    todo_works_done = []
    for todo in todos:
        if todo.todo_situation == "done":
            todo_works_done.append(todo)

    if len(todo_works_done) == 0:
        raise worksDoneEmptyError
    
    return todo_works_done    
        
