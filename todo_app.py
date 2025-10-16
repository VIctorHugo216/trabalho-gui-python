import PySimpleGUI as sg

# Lista inicial de tarefas
tarefas = []

# Layout da interface
layout = [
    [sg.Text("Gerenciador de Tarefas", font=("Helvetica", 16))],
    [sg.Input(key="-TAREFA-", size=(40, 1)), sg.Button("Adicionar")],
    [sg.Listbox(values=tarefas, size=(50, 10), key="-LISTA-", enable_events=True)],
    [sg.Button("Marcar como Concluída"), sg.Button("Remover"), sg.Button("Sair")]
]

# Cria a janela
window = sg.Window("To-Do List com PySimpleGUI", layout)

# Loop de eventos
while True:
    event, values = window.read()
    
    if event == sg.WINDOW_CLOSED or event == "Sair":
        break
    
    if event == "Adicionar":
        nova_tarefa = values["-TAREFA-"].strip()
        if nova_tarefa:
            tarefas.append(nova_tarefa)
            window["-LISTA-"].update(tarefas)
            window["-TAREFA-"].update("")
    
    if event == "Marcar como Concluída":
        if values["-LISTA-"]:
            index = tarefas.index(values["-LISTA-"][0])
            tarefas[index] = f"[Concluída] {tarefas[index]}"
            window["-LISTA-"].update(tarefas)
    
    if event == "Remover":
        if values["-LISTA-"]:
            tarefas.remove(values["-LISTA-"][0])
            window["-LISTA-"].update(tarefas)

window.close()