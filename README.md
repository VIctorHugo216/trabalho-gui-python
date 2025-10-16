Explorando Frameworks de Interface Gráfica em Python: Gerenciador de Tarefas com PySimpleGUI


## Integrantes do Grupo
Victor Hugo Gomes Rocha, Leonardo do Nascimento Nunes e Giovana Alves Soares

## Descrição
Este projeto é uma aplicação simples de Gerenciador de Tarefas (To-Do List) desenvolvida em Python usando o framework PySimpleGUI. Ele demonstra conceitos básicos de interfaces gráficas, como inputs, botões, listas e manipulação de eventos.
A escolha do PySimpleGUI foi por sua simplicidade e integração com Tkinter, permitindo criar GUIs rapidamente sem configurações complexas.

## Requisitos

Python 3.x (recomendado: 3.8 ou superior)

Configuração do Ambiente Virtual (venv)
Recomendamos usar um ambiente virtual para isolar as dependências do projeto e evitar conflitos com instalações globais. Siga esses passos:

Crie o ambiente virtual:
python -m venv venv (ou python3 -m venv venv no Mac/Linux).

Ative o ambiente:

Windows: venv\Scripts\activate
Mac/Linux: source venv/bin/activate

Instale o PySimpleGUI (versão mais recente de servidor privado):
python -m pip install --upgrade --extra-index-url https://PySimpleGUI.net/install PySimpleGUI
(Se precisar forçar a reinstalação: python -m pip install --force-reinstall --extra-index-url https://PySimpleGUI.net/install PySimpleGUI)

## Instruções de Execução

Clone o repositório: git clone https://github.com/seu-usuario/nome-do-repo.git
Navegue para a pasta: cd nome-do-repo
Configure e ative o venv conforme acima.
Execute o script: python todo_app.py (ou python3 todo_app.py)
Na interface:

Digite uma tarefa no campo e clique em "Adicionar".
Selecione uma tarefa na lista e use "Marcar como Concluída" ou "Remover".
Clique em "Sair" para fechar.

## Frameworks Explorados

PySimpleGUI: Usado neste projeto. Vantagens: Fácil de aprender, código conciso. Desvantagens: Menos customizável que frameworks mais avançados como PyQt.

Outros frameworks mencionados no enunciado:

PyQt: Mais poderoso, baseado em Qt, ideal para apps profissionais.
wxPython: Cross-platform, nativo em aparência.
PyAutoGUI: Mais focado em automação de GUI existente, não criação de novas.