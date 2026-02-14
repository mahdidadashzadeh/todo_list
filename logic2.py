import repository2

empty_todo_error = repository2.EmptyTodoListError
not_found_error = repository2.NotFoundError
works_done_empty_error = repository2.worksDoneEmptyError

def create_todo(title, description, priority):
    return repository2.create_todo(title, description, priority)

def get_todo(id_):
    found_todo = repository2.find_todo(id_)
    return found_todo

def get_all_todos():
    return repository2.all_todos()

def update_todo(id_, title, description, priority):
    return repository2.update_todo(id_, title, description, priority)

def delete_todo(id_):
        return repository2.delete_todo(id_)

def update_todo_situation(id_,situation):
    return repository2.update_todo_situation(id_, situation)

def get_highest_priority():
     return repository2.get_highest_priority()

def get_works_done():
    return repository2.get_works_done()