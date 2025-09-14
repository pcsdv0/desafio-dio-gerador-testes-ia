# src/agente.py

import os
from langchain_openai import AzureChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from dotenv import load_dotenv
import inspect

# Carregar variáveis de ambiente do arquivo .env
load_dotenv()

def gerar_testes_unitarios(caminho_arquivo: str):
    """
    Lê um arquivo Python, extrai o código de suas funções e gera testes unitários
    com pytest usando LangChain e Azure OpenAI.

    Args:
        caminho_arquivo (str): O caminho para o arquivo .py contendo as funções.
    """
    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as f:
            codigo_completo = f.read()

        # Extrai o nome do arquivo para nomear o arquivo de teste
        nome_arquivo = os.path.basename(caminho_arquivo).replace('.py', '')
        caminho_saida = f"testes_gerados/test_{nome_arquivo}.py"

        # Configuração do LLM da Azure OpenAI
        llm = AzureChatOpenAI(
            azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
            openai_api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
            temperature=0.3, # Reduz a temperatura para respostas mais determinísticas e focadas em código
        )

        # Template do prompt para a geração de testes
        template_prompt = """
        Você é um engenheiro de software sênior especializado em testes de qualidade (QA).
        Sua tarefa é criar um conjunto de testes unitários em Python usando a biblioteca pytest
        para o código-fonte fornecido abaixo.

        --- CÓDIGO-FONTE ---
        {codigo}
        --- FIM DO CÓDIGO-FONTE ---

        Siga estritamente as seguintes regras para o arquivo de teste gerado:
        1. O nome do arquivo de testes deve ser 'test_{nome_arquivo}.py'.
        2. A primeira linha do arquivo deve ser `import pytest`.
        3. Importe as funções necessárias do módulo original da seguinte forma: `from src.{nome_arquivo} import nome_da_funcao1, nome_da_funcao2`.
        4. Para cada função no código-fonte, crie pelo menos dois testes: um para um caso de sucesso (caminho feliz) e um para um caso de falha ou um caso de borda (edge case). Por exemplo, para uma função de divisão, teste uma divisão bem-sucedida e uma divisão por zero.
        5. As funções de teste devem ter nomes descritivos e começar com o prefixo `test_`, como `def test_nome_da_funcao_cenario_de_sucesso():`.
        6. Utilize `assert` para todas as verificações. Para testes de exceções, use `with pytest.raises(TipoDaExcecao):`.
        7. Gere apenas o código Python puro, sem nenhuma explicação, introdução, conclusão ou comentários adicionais no código. A saída deve ser um arquivo .py válido.
        """

        prompt = PromptTemplate(
            template=template_prompt,
            input_variables=["codigo", "nome_arquivo"]
        )

        # Criação da cadeia (Chain) do LangChain
        chain = LLMChain(llm=llm, prompt=prompt)

        # Execução da cadeia para gerar os testes
        print(f"Iniciando a geração de testes para '{caminho_arquivo}'...")
        resposta = chain.invoke({
            "codigo": codigo_completo,
            "nome_arquivo": nome_arquivo
        })

        # Salva o resultado em um arquivo
        os.makedirs("testes_gerados", exist_ok=True)
        with open(caminho_saida, 'w', encoding='utf-8') as f:
            # Acessa o texto da resposta do dicionário retornado pelo 'invoke'
            f.write(resposta['text'].strip())

        print(f"Testes gerados com sucesso em: '{caminho_saida}'")

    except FileNotFoundError:
        print(f"Erro: O arquivo '{caminho_arquivo}' não foi encontrado.")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")


if __name__ == '__main__':
    # Exemplo de uso para o arquivo de funções
    gerar_testes_unitarios('src/funcoes_exemplo.py')