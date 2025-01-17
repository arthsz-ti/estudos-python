import flet as ft

# Função principal para rodar o aplicativo
def rodar_app(pagina: ft.Page):  # Função principal
    # Título
    titulo_app = ft.Text("AthenaTalk")

    # WebSocket para enviar mensagens
    def enviar_mensagem_chat(mensagem):
        # Adicionar a mensagem ao chat para todos os usuários
        texto_mensagem = ft.Text(mensagem)
        chat_mensagens.controls.append(texto_mensagem)
        pagina.update()

    pagina.pubsub.subscribe(enviar_mensagem_chat)

    # Função para enviar a mensagem do usuário
    def enviar_mensagem_usuario(evento):
        nome_usuario = campo_nome.value
        mensagem_texto = campo_texto_mensagem.value
        mensagem_completa = f"{nome_usuario}: {mensagem_texto}"
        pagina.pubsub.send_all(mensagem_completa)

        # Limpar o campo de texto
        campo_texto_mensagem.value = ""
        pagina.update()

    campo_texto_mensagem = ft.TextField(label="Digite sua mensagem", on_submit=enviar_mensagem_usuario)

    botao_enviar_mensagem = ft.ElevatedButton("Enviar", on_click=enviar_mensagem_usuario)

    linha_enviar = ft.Row([campo_texto_mensagem, botao_enviar_mensagem])

    chat_mensagens = ft.Column()

    # Função para o usuário entrar no chat
    def entrar_no_chat(evento):
        # Fechar o popup
        popup_entrada.open = False
        # Remover título da página
        pagina.remove(titulo_app)
        # Remover o botão inicial
        pagina.remove(botao_inicio)
        # Adicionar a área do chat
        pagina.add(chat_mensagens)
        pagina.add(linha_enviar)
        
        # Notificar que o usuário entrou no chat
        nome_usuario = campo_nome.value
        mensagem_boas_vindas = f"{nome_usuario} entrou no chat"
        pagina.pubsub.send_all(mensagem_boas_vindas)
        pagina.update()

    # Criar o Popup de boas-vindas
    titulo_popup_entrada = ft.Text("Bem-vindo ao AthenaTalk")
    campo_nome = ft.TextField(label="Digite seu nome")
    botao_entrada_chat = ft.ElevatedButton("Entrar no Chat", on_click=entrar_no_chat)

    popup_entrada = ft.AlertDialog(title=titulo_popup_entrada, content=campo_nome, actions=[botao_entrada_chat])

    # Botão inicial
    def abrir_popup_entrada(evento):
        pagina.dialog = popup_entrada
        popup_entrada.open = True
        pagina.update()

    botao_inicio = ft.ElevatedButton("Iniciar Chat", on_click=abrir_popup_entrada)

    # Colocar elementos na página
    pagina.add(titulo_app)
    pagina.add(botao_inicio)


# Executar a função com o flet
ft.app(rodar_app, view=ft.WEB_BROWSER)
