import requests

# api gratuita de CEP, não precisa de cadastro
URL_BASE = "https://viacep.com.br/ws"


def buscar_cep(cep):
    # recebe o cep só com números (8 dígitos) e devolve um dicionário com o endereço
    # se der erro (cep não existe, sem internet) devolve None
    url = f"{URL_BASE}/{cep}/json/"

    try:
        resposta = requests.get(url, timeout=5)
        resposta.raise_for_status()
        dados = resposta.json()
    except (requests.RequestException, ValueError):
        return None

    # cep com formato certo mas que não existe: a api devolve {"erro": true}
    if "erro" in dados:
        return None

    return dados
