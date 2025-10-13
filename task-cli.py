import sys
import os
import json
from datetime import datetime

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

    return max([task['id'] for task in task_list]) + 1

def remove_task(task_id):
    # Carrega arquivo JSON em uma lista
    task_list = load_tasks(TASKS_FILE)
    
    for task in task_list:
        if task['id'] == task_id:
            # list comprehension
            task_list = [task for task in task_list if task['id'] != task_id]
            save_tasks(task_list)
            break
    else:    
        return print('ID not found in list of tasks')
        

def update_task(task_id, new_description):
    # Carrega lista
    task_list = load_tasks(TASKS_FILE)
    
    for index, task in enumerate(task_list):
        if task['id'] == task_id:
            task_list[index]['description'] = new_description
            date_update = datetime.now()
            task_list[index]['updatedAt'] = date_update.strftime('%d/%m/%Y %H:%M')
            save_tasks(task_list)
            break
    else:
        return print('ID not found in list of tasks')

def mark_status_task(task_id, status):
    task_list = load_tasks(TASKS_FILE)

    for index, task in enumerate(task_list):
        if task['id'] == task_id:
            task_list[index]['status'] = status
            date_update = datetime.now()
            task_list[index]['updatedAt'] = date_update.strftime('%d/%m/%Y %H:%M')
            save_tasks(task_list)
            break
    else:
        return print('Task not found')
    
def show_help():
    help_text = """
    Task Tracker CLI - Ajuda

    Comandos disponíveis:

    add <description>
        Adiciona uma nova task
        Exemplo: python task-cli.py add "Estudar Python"

    list [status]
        Lista todas as tasks ou filtra por status
        Status válidos: todo, in-progress, done
        Exemplo: python task-cli.py list done

    update <task_id> <new_description>
        Atualiza a descrição de uma task
        Exemplo: python task-cli.py update 1 "Nova descrição"

    delete <task_id>
        Deleta uma task
        Exemplo: python task-cli.py delete 1

    mark-done <task_id>
        Marca uma task como concluída
        Exemplo: python task-cli.py mark-done 1

    mark-in-progress <task_id>
        Marca uma task como em progresso
        Exemplo: python task-cli.py mark-in-progress 1

    help
        Mostra esta mensagem de ajuda
    """
    return print(help_text)

def list_all_task(status):
    task_list = load_tasks(TASKS_FILE)

    # Validar o status
    valid_statuses = ['todo', 'done', 'in-progress']
    if status and status not in valid_statuses:
        return print(f"Invalid status: {status}")
    
    if status:
        filtered = [task for task in task_list if task['status'] == status]
    else:
        filtered = task_list

    if not filtered:
        print("No tasks found")
        return
    
    for task in filtered:
        print(f"{task['id']} | {task['description']} | {task['status']}")


if sys.argv[1] == 'help':
    show_help()

elif sys.argv[1] == 'add':
    
    # Instanciando um objeto task
    task = Task(sys.argv[2])
    
    # Carrega arquivo JSON em uma lista
    task_list = load_tasks(TASKS_FILE)
    
    # Gera o id do novo objeto task
    task.id = get_next_id(task_list)
    
    # Adiciona as infos do objeto task na lista de task_list
    task_list.append(task.to_dict())
    
    # Sala a lista de tasks no arquivo JSON
    save_tasks(task_list)
    
    print("Task add successfuly (ID: {})".format(task_list[-1]['id']))

elif sys.argv[1] == 'delete':
    try:
        # Pega o id digitado no terminal
        task_id = int(sys.argv[2])
        remove_task(task_id)
    except IndexError:
        print("Usage: delete <task_id>")
    except ValueError:
        print("Task ID must be a number")

elif sys.argv[1] == 'update':
    try:
        # Pega o id digitado no terminal
        task_id = int(sys.argv[2])
        update_task(task_id, sys.argv[3])
    except IndexError:
        print("Usage: update <task_id> <new_description>")
    

elif sys.argv[1] == 'list':
    try:
        filter = sys.argv[2]
    except IndexError:
        filter = None

    list_all_task(filter)


elif sys.argv[1] in ['mark-done', 'mark-in-progress']:
    try:
        task_id = int(sys.argv[2])
        if sys.argv[1] == 'mark-done':
            mark_status_task(task_id, 'done')
        else:
            mark_status_task(task_id, 'in-progress')
    except IndexError:
        print("Usage: mark-done or mark-in-progress <task_id>")    
    