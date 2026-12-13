# Biblioteca Python para interface grafica = python simplegui
import PySimpleGUI as sg

sg.theme('reddit')

janela_principal_layout = [
    [sg.Text('E-mail'), sg.Input(key='email')],
    [sg.Text('Senha'), sg.Input(key='senha', password_char='*')],
    [sg.FolderBrowse('Escolher Pasta Anexos', target='input_anexos'),sg.Input(key='input_anexos')],
    [sg.FolderBrowse('Escolher Pasta Planilhas', target='input_planilhas'),sg.Input(key='input_planilhas')],
    [sg.Button('Salvar')]
]
janela = sg.Window('Principal', layout = janela_principal_layout) 

while True:
    event, values = janela.read()
    if event == sg.WIN_CLOSED:
        break
    elif event == 'Salvar':
        email = values['email']
        senha = values['senha']
        caminho_pasta_anexos = values['input_anexos']
        caminho_pasta_planilhas = values['input_planilhas']
        print(f'Email: {email}')
        print(f'Senha: {senha}')
        print(f'Anexos: {caminho_pasta_anexos}')
        print(f'Planilhas: {caminho_pasta_planilhas}')