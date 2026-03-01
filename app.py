import streamlit as st
import requests
from bs4 import BeautifulSoup
import time

# Configuração da página
st.set_page_config(page_title="RubinOT Checker", page_icon="⚔️")

def get_headers():
    return {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Content-Type': 'application/x-www-form-urlencoded'
    }

def check_player_status(name):
    url = 'https://rubinot.com.br/?subtopic=characters'
    payload = {'name': name}
    try:
        response = requests.post(url, data=payload, headers=get_headers(), timeout=10)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            page_text = soup.get_text().lower()
            
            if "does not exist" in page_text or "não existe" in page_text:
                return "❌ Não Encontrado"
            
            tds = soup.find_all('td')
            for td in tds:
                text = td.get_text().strip().lower()
                if text == "online":
                    return "🟢 Online"
                elif text == "offline":
                    return "🔴 Offline"
            
            if "online" in page_text:
                return "🟢 Online"
            else:
                return "🔴 Offline"
        return "⚠️ Erro no servidor"
    except:
        return "⚠️ Erro de conexão"

# Interface Visual do Site
st.title("⚔️ Verificador de Status - RubinOT")
st.write("Descubra rapidamente quem está online no servidor!")

# Caixa de texto para o usuário digitar os nomes
nomes_input = st.text_area(
    "Digite os nomes dos jogadores (um por linha):", 
    "Slatz Amargao\nMatersito\nCochiloco\nNastt",
    height=150
)

# Botão de ação
if st.button("Verificar Status 🔍"):
    # Limpa espaços vazios e cria a lista
    jogadores = [nome.strip() for nome in nomes_input.split('\n') if nome.strip()]
    
    if jogadores:
        st.info("Consultando o servidor do RubinOT... Aguarde.")
        
        # Barra de progresso
        progress_bar = st.progress(0)
        resultados = []
        
        # Faz a varredura
        for i, jogador in enumerate(jogadores):
            status = check_player_status(jogador)
            resultados.append({"Jogador": jogador, "Status": status})
            
            # Atualiza a barra de progresso
            progress_bar.progress((i + 1) / len(jogadores))
            
            # Pausa para não derrubar o servidor do jogo
            time.sleep(1.5) 
            
        st.success("✅ Verificação concluída!")
        
        # Mostra o resultado em uma tabela bonita
        st.table(resultados)
    else:
        st.warning("Por favor, digite pelo menos um nome na caixa de texto.")