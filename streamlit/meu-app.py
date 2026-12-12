"""
Estudando Streamlit para o curso técnico de Desenvolvimento de Sistemas pelo CEETEPS-SEAD - Polo Etec Itaquera II
"""

# Importando a biblioteca Streamlit
import streamlit as st

# Listas com informações de cada página
empresa = ["Empresa X", "Soluções digitais para pequenas empresas", "São Paulo-SP"]

texto_home = [
    "Criamos páginas e protótipos rápidos para apresentar sua empresa com clareza.",
    "Nosso foco é simplicidade, organização e resultado"
]

servicos = [
    "Sites institucionais (Home, Sobre, Contato)",
    "Prototipagem de sistemas (MVP) para validar ideias",
    "Painéis simples para controle interno (lista, cadastro, filtros)"
]

sobre = [
    "Somos uma equipe que transforma necessidades em soluções rápidas.",
    "Trabalhamos com protótipos para reduzir risco e acelerar decisões.",
    "Atendemos projetos educacionais e demandas reais de mercado."
]

contato = ["contato@empresax.com.br", "(17) 0000-0000", "Atendimento: seg-sex, 8h-17h"]

# Título do navegador
st.set_page_config(
    page_title=empresa[0],
    page_icon=":building_construction:",
    layout="wide"
)

# Título e descrição do aplicativo
st.title("Meu Primeiro App com Streamlit")
st.write("Este é um protótipo simples criado com Streamlit")

# Barra lateral com menu de navegação
pagina = st.sidebar.radio(
    "Menu",
    ["Home", "Serviços", "Sobre", "Contato"]
)

# Conteúdo das páginas usando condicionais
if pagina == "Home":
    st.write("Conteúdo da página inicial")
    for item in texto_home:
        st.write("- ", item)

elif pagina == "Serviços":
    st.write("Conteúdo da página de serviços")
    for item in servicos:
        st.write("- ", item)

elif pagina == "Sobre":
    st.write("Conteúdo institucional")
    for item in sobre:
        st.write("- ", item)

elif pagina == "Contato":
    st.write("Informações de contato")
    for item in contato:
        st.write("- ", item)