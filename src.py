import json
import os
import requests

FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)

def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def add_task(task):
    if not task:
        raise ValueError("Task cannot be empty")
    tasks = load_tasks()
    tasks.append({"task": task, "done": False})
    save_tasks(tasks)

def list_tasks():
    tasks = load_tasks()
    for i, t in enumerate(tasks):
        status = "✔" if t["done"] else "✘"
        print(f"{i} - {t['task']} [{status}]")

def complete_task(index):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        save_tasks(tasks)
    else:
        raise IndexError("Invalid index")

def remove_task(index):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks.pop(index)
        save_tasks(tasks)
    else:
        raise IndexError("Invalid index")

def consultar_cep(cep):
    cep = cep.replace("-", "").strip()

    if len(cep) != 8 or not cep.isdigit():
        raise ValueError("CEP inválido")

    url = f"https://viacep.com.br/ws/{cep}/json/"
    response = requests.get(url, timeout=10)

    if response.status_code != 200:
        raise ConnectionError("Erro ao consultar API ViaCEP")

    data = response.json()

    if data.get("erro"):
        raise ValueError("CEP não encontrado")

    return {
        "cep": data.get("cep"),
        "logradouro": data.get("logradouro"),
        "bairro": data.get("bairro"),
        "cidade": data.get("localidade"),
        "estado": data.get("uf")
    }


def mostrar_endereco():
    cep = input("Digite o CEP: ")
    endereco = consultar_cep(cep)

    print("\nEndereço encontrado:")
    print(f"CEP: {endereco['cep']}")
    print(f"Rua: {endereco['logradouro']}")
    print(f"Bairro: {endereco['bairro']}")
    print(f"Cidade: {endereco['cidade']}")
    print(f"Estado: {endereco['estado']}")

if __name__ == "__main__":
    while True:
        print("\n1. Add | 2. List | 3. Done | 4. Remove | 5. Consult CEP | 6. Exit")
        choice = input("Choose: ")

        try:
            if choice == "1":
                task = input("Task: ")
                add_task(task)
            elif choice == "2":
                list_tasks()
            elif choice == "3":
                i = int(input("Index: "))
                complete_task(i)
            elif choice == "4":
                i = int(input("Index: "))
                remove_task(i)
            elif choice == "5":
                mostrar_endereco()
            elif choice == "6":
                break
            else:
                print("Invalid option")
        except Exception as e:
            print(f"Error: {e}")