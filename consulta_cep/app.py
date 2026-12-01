import sys
import subprocess
import streamlit as st
from streamlit.runtime.scriptrunner import get_script_run_ctx
from consulta import buscar_cep

# se eu der play direto no VS Code, o streamlit ainda não está rodando.
# aí o programa abre sozinho com "streamlit run" e encerra esta execução
if get_script_run_ctx(suppress_warning=True) is None:
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", __file__])
    except KeyboardInterrupt:
        print("Programa encerrado.")
    sys.exit()

st.set_page_config(page_title="Consulta de CEP")

st.title("Consulta de CEP")
st.write("Digite um CEP para descobrir o endereço. Os dados vêm da API do ViaCEP.")

# o streamlit roda o arquivo inteiro a cada clique,
# então o histórico precisa ficar guardado no session_state
if "historico" not in st.session_state:
    st.session_state.historico = []

cep_digitado = st.text_input("CEP", placeholder="Ex: 01001-000")

if st.button("Consultar"):
    # deixa só os números (tira traço, ponto e espaço)
    cep = ""
    for caractere in cep_digitado:
        if caractere.isdigit():
            cep = cep + caractere

    if len(cep) != 8:
        st.warning("O CEP precisa ter 8 números.")
    else:
        dados = buscar_cep(cep)

        if dados is None:
            st.error("CEP não encontrado ou sem conexão com a internet.")
        else:
            # CEP de cidade pequena às vezes não tem rua nem bairro, por isso o "-"
            rua = dados.get("logradouro") or "-"
            bairro = dados.get("bairro") or "-"
            cidade = dados.get("localidade") or "-"
            estado = dados.get("uf") or "-"

            st.success("CEP encontrado")
            st.write(f"**Rua:** {rua}")
            st.write(f"**Bairro:** {bairro}")
            st.write(f"**Cidade:** {cidade} - {estado}")

            st.session_state.historico.append(
                {
                    "CEP": dados.get("cep"),
                    "Rua": rua,
                    "Bairro": bairro,
                    "Cidade": cidade,
                    "UF": estado,
                }
            )

st.subheader("Histórico de consultas")
if len(st.session_state.historico) == 0:
    st.write("Nenhuma consulta feita ainda.")
else:
    st.dataframe(st.session_state.historico, width="stretch")
