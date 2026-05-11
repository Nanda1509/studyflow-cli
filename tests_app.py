import os
import json
from src.app import add_task, load_tasks, complete_task

def setup_function():
    if os.path.exists("tasks.json"):
        os.remove("tasks.json")

def test_add_task():
    add_task("Estudar Python")
    tasks = load_tasks()
    assert tasks[0]["task"] == "Estudar Python"

def test_empty_task():
    try:
        add_task("")
    except ValueError:
        assert True

def test_complete_task():
    add_task("Teste")
    complete_task(0)
    tasks = load_tasks()
    assert tasks[0]["done"] == True

from src import consultar_cep

def test_consultar_cep():
    resultado = consultar_cep("01001000")

    assert resultado["cidade"] == "São Paulo"
    assert resultado["estado"] == "SP"