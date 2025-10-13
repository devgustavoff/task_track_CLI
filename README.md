# Task Tracker CLI

Um gerenciador de tarefas via linha de comando, simples e eficiente. Persiste dados em JSON e permite controlar tarefas com status (todo, in-progress, done).

## Project source

This is a project from [Roadmap](https://roadmap.sh/)ick [this link](https://github.com/devgustavoff/task_track_CLI) to checkout the project

## Funcionalidades

- ✅ Adicionar novas tarefas
- ✅ Listar tarefas (todas ou filtradas por status)
- ✅ Atualizar descrição de tarefas
- ✅ Deletar tarefas
- ✅ Marcar tarefas como em progresso ou concluídas
- ✅ Persistência em arquivo JSON

## Requisitos

- Python 3.x

## Instalação

Clone o repositório:

```bash
git clone https://github.com/devgustavoff/task_track_CLI.git
cd task_track_CLI
```

## Uso

### Comandos Disponíveis

#### Adicionar uma tarefa

```bash
python task-cli.py add "Descrição da tarefa"
```

Exemplo:
```bash
python task-cli.py add "Estudar Python"
```

#### Listar tarefas

Listar todas as tarefas:
```bash
python task-cli.py list
```

Listar por status (todo, in-progress, done):
```bash
python task-cli.py list todo
python task-cli.py list in-progress
python task-cli.py list done
```

#### Atualizar uma tarefa

```bash
python task-cli.py update <task_id> "Nova descrição"
```

Exemplo:
```bash
python task-cli.py update 1 "Estudar Python avançado"
```

#### Deletar uma tarefa

```bash
python task-cli.py delete <task_id>
```

Exemplo:
```bash
python task-cli.py delete 1
```

#### Marcar como em progresso

```bash
python task-cli.py mark-in-progress <task_id>
```

Exemplo:
```bash
python task-cli.py mark-in-progress 1
```

#### Marcar como concluída

```bash
python task-cli.py mark-done <task_id>
```

Exemplo:
```bash
python task-cli.py mark-done 1
```

#### Ajuda

```bash
python task-cli.py help
```

## Estrutura de Dados

As tarefas são armazenadas em `data.json` com a seguinte estrutura:

```json
[
  {
    "id": 1,
    "description": "Estudar Python",
    "status": "todo",
    "createdAt": "13/10/2025 10:30",
    "updatedAt": "13/10/2025 10:30"
  }
]
```

## Exemplo de Uso

```bash
# Adicionar tarefas
python task-cli.py add "Comprar pão"
python task-cli.py add "Estudar Python"
python task-cli.py add "Fazer exercício"

# Listar todas
python task-cli.py list

# Marcar como em progresso
python task-cli.py mark-in-progress 1

# Listar apenas em progresso
python task-cli.py list in-progress

# Atualizar descrição
python task-cli.py update 2 "Estudar Python avançado"

# Marcar como concluída
python task-cli.py mark-done 1

# Deletar
python task-cli.py delete 3
```

## Tecnologias Utilizadas

- Python 3
- JSON para persistência de dados
- Argumentos de linha de comando (sys.argv)

## Autor

[devgustavoff](https://github.com/devgustavoff)

## Licença

MIT