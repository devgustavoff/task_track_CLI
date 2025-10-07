import sys
import os
import json
from datetime import datetime

# Uma task precisa de uma 'description', 'id'
# Estatus inicial é 'todo'
# Data e hora que foi add
# Data e hora que foi update

TASKS_FILE = 'data.json'

class Task:
    def __init__(self, description):
        self.id = 0
        self.description = description
        self.status = 'todo'
        self.createdAt = datetime.now()
        self.updatedAt = datetime.now()
    
    def to_dict(self):
        return {
            'id' : self.id,
            'description' : self.description,
            'status' : self.status,
            'createdAt' : self.createdAt.strftime('%d/%m/%Y %H/%M'),
            'updatedAt' : self.updatedAt.strftime('%d/%m/%Y %H/%M')
        }

# Carrega arquivo JSON
def load_tasks(TASKS_FILE):
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, 'r') as f:
            task_list = json.load(f)
    else:
        task_list = []
    
    return task_list

# Salva todas as tasks no arquivo JSON 
def save_tasks(task_list):
    with open(TASKS_FILE, 'w') as f:
        json.dump(task_list, f)

# Gera o proximo id da task
def get_next_id(task_list):
    if task_list == []:
        return 1
    
    biggest_id = 0

    for task in task_list:
        if task['id'] > biggest_id:
            biggest_id = task['id']
    
    next_id = biggest_id + 1

    return next_id


if sys.argv[1] == 'add':
    task = Task(sys.argv[2])

    task_list = load_tasks(TASKS_FILE)

    task.id = get_next_id(task_list)

    task_list.append(task.to_dict())

    save_tasks(task_list)

elif sys.argv[1] == 'delete':
    print('delete task')
elif sys.argv[1] == 'update':
    print('update task')
elif sys.argv[1] == 'list':
    print('list tasks')

