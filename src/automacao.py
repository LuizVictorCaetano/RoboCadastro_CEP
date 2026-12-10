from playwright.sync_api import sync_playwright
from src.api import pessoa_com_endereco

resultados = []

generos = {
    "Feminino": "gender-female",
    "Masculino": "gender-male"
}   

hobbies = {
    "Leitura":"hobby-reading",
    "Ciclismo":"hobby-cycling",
    "Jogos":"hobby-gaming",
}

def automacao():
    with sync_playwright() as p:
        
        navegador = p.chromium.launch(
            headless=False,
            args=["--disable-features=Translate"]
        )
        pagina = navegador.new_page()
        pagina.goto("https://testyard.onrender.com/practice/inputs")
        
        for pessoa  in pessoa_com_endereco:

            primeiro_nome = pessoa["primeiro_nome"]
            ultimo_nome = pessoa["ultimo_nome"]
            email = pessoa["email"]
            idade = pessoa["idade"]
            cep = pessoa["CEP"]
            senha = pessoa["senha"]
            
            genero = generos[pessoa["genero"]]
            hobbie = hobbies[pessoa["hobbies"]]

            telefone = pessoa["telefone"]
            pais = pessoa["pais"]

            localizar_primeiro_nome = pagina.locator("#firstName").fill(primeiro_nome)
            localizar_ultimo_nome = pagina.locator("#lastName").fill(ultimo_nome)
            localizar_email = pagina.locator("#email").fill(email)
            localizar_telefone = pagina.locator("#phone").fill(str(telefone))
            localizar_senha  = pagina.locator("#password").fill(str(senha))
            localizar_idade = pagina.locator("#age").fill(str(idade))
            localizar_cep = pagina.locator("#address").fill(str(cep))
            
            localizar_gereno = pagina.get_by_test_id(genero).check()
            localizar_hobbie = pagina.get_by_test_id(hobbie).check()
            
            localizar_pais = pagina.locator("#country").select_option(label="Brazil")

            pagina.get_by_test_id("submit").click()

            nome_completo = primeiro_nome + " " + ultimo_nome
            
            resultados.append({
                "nome":nome_completo,
                "email":email,
                "idade":idade,
                "telefone":telefone,
                "cep":cep,
                "Status":"Sucesso",
            })

        input("enter")
        navegador.close()

    print(resultados)
