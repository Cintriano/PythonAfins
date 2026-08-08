from playwright.sync_api import sync_playwright


def salvar_sessao_google():
    with sync_playwright() as p:
        # Abrimos o navegador visível para o senhor fazer o login
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Substitua pela URL do site onde o senhor quer fazer o login com Google
        page.goto("https://ac3949.mannesoftprime.com.br/webaluno/")

        print("Senhor, por favor, faça o login com sua conta Google no navegador.")
        print("Após concluir o login e a página carregar, feche o navegador.")

        # O bot vai pausar e esperar o senhor fechar a janela do navegador
        page.wait_for_event("close", timeout=0)

        # Assim que o senhor fechar, eu salvo tudo neste arquivo mágico!
        context.storage_state(path="estado_login.json")
        print("✓ Sessão salva com sucesso! O arquivo estado_login.json foi criado.")

        browser.close()


def baixar_boletos():
    with sync_playwright() as p:
        # Iniciamos o navegador lendo o arquivo que criamos no Passo 1!
        browser = p.chromium.launch(headless=True)  # Pode ser invisível agora

        # Aqui está o segredo: injetamos o estado salvo
        context = browser.new_context(storage_state="estado_login.json")
        page = context.new_page()

        # Quando ele acessar a página, o senhor já estará logado!
        page.goto("https://ac3949.mannesoftprime.com.br/webaluno/")

        print("✓ Acessei o painel logado! Pronta para extrair os boletos, senhor.")

        # ... aqui entrará o código para clicar e baixar os boletos ...

        browser.close()



if __name__ == "__main__":
    #salvar_sessao_google()
    baixar_boletos()