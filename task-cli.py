import sys
import os
import json
from datetime import datetime

# Uma task precisa de uma 'description', 'id'
# Estatus inicial é 'todo'
# Data e hora que foi add
# Data e hora que foi update

# Constante que armazena o arquivo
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
            'createdAt' : self.createdAt.strftime('%d/%m/%Y %H:%M'),
            'updatedAt' : self.updatedAt.strftime('%d/%m/%Y %H:%M')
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

def remove_task(task_id):
    # Carrega arquivo JSON em uma lista
    task_list = load_tasks(TASKS_FILE)
    
    # list comprehension
    task_list = [task for task in task_list if task['id'] != task_id]

    return task_list

def update_task(task_id, new_description):
    # Carrega lista
    task_list = load_tasks(TASKS_FILE)
    
    for index, task in enumerate(task_list):
        if task['id'] == task_id:
            task_list[index]['description'] = new_description
            date_update = datetime.now()
            task_list[index]['updatedAt'] = date_update.strftime('%d/%m/%Y %H:%M')

    return task_list

if sys.argv[1] == 'add':
    
    # Instanciando um objeto task
    task = Task(sys.argv[2])
    
    # Carrega arquivo JSON em uma lista
    task_list = load_tasks(TASKS_FILE)
    
    # Gera o id da nova taks
    task.id = get_next_id(task_list)
    
    # Adiciona as infos do objeto task na lista de task_list
    task_list.append(task.to_dict())
    
    # Sala a lista de tasks no arquivo JSON
    save_tasks(task_list)
    
    print("Task add successfuly (ID: {})".format(task_list[-1]['id']))

elif sys.argv[1] == 'delete':
    # Pega o id digitado no terminal
    task_id = int(sys.argv[2])

    save_tasks(remove_task(task_id))

elif sys.argv[1] == 'update':
    # Pega o id digitado no terminal
    task_id = int(sys.argv[2])

    save_tasks(update_task(task_id, sys.argv[3]))

    print('update task')
elif sys.argv[1] == 'list':
    print('list tasks')

elif sys.argv[1] == 'mark-in-progress':
    pass

elif sys.argv[1] == 'mark-done':
    pass
