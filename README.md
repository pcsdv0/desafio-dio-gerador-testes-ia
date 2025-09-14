# Agente de IA para Geração de Testes Unitários com pytest

## Descrição do Projeto

Este projeto consiste em um agente de Inteligência Artificial desenvolvido em Python que utiliza o framework LangChain e os modelos de linguagem do serviço Azure OpenAI para gerar automaticamente testes unitários. O agente foi projetado para produzir código compatível com a biblioteca `pytest`.

O sistema recebe um arquivo Python como entrada, analisa as funções contidas nele e gera um arquivo de teste correspondente, incluindo casos de sucesso e de falha, seguindo as convenções padrão para desenvolvimento de testes.

### Nota sobre a Execução

Este repositório contém o código completo e funcional do agente de IA. No entanto, para a execução do script `agente.py`, são necessárias credenciais de acesso ao serviço Azure OpenAI, que são confidenciais e, por questões de segurança e acesso, não foram incluídas neste projeto.

Para demonstrar o resultado esperado da execução do agente, um **exemplo de arquivo de teste foi gerado e incluído** no repositório. Ele pode ser encontrado em `testes_gerados/test_funcoes_exemplo.py`. Este arquivo representa a saída exata que o agente produz quando configurado com as credenciais apropriadas e pode ser validado com o comando `pytest`.

## Objetivos de Aprendizagem

-   Aplicação de conceitos de Inteligência Artificial e Processamento de Linguagem Natural.
-   Utilização do framework LangChain para orquestrar interações com modelos de linguagem.
-   Integração com serviços da plataforma Azure OpenAI.
-   Automatização de tarefas de desenvolvimento de software, especificamente a geração de testes.
-   Documentação de um projeto técnico de forma clara e estruturada.
-   Utilização do GitHub para gerenciamento de código-fonte e documentação.

## Tecnologias Utilizadas

-   Python 3.10+
-   LangChain: Framework para o desenvolvimento de aplicações orientadas por LLMs.
-   Azure OpenAI: Serviço da Microsoft para acesso a modelos de linguagem avançados.
-   pytest: Biblioteca para a escrita e execução de testes em Python.
-   python-dotenv: Módulo para gerenciamento de variáveis de ambiente.

## Configuração do Ambiente (Para Execução Local)

As instruções abaixo descrevem como configurar o ambiente para rodar o agente, caso possua as credenciais do Azure OpenAI.

### 1. Clonar o Repositório

```bash
git clone [https://github.com/SEU_USUARIO/gerador-testes-pytest.git](https://github.com/SEU_USUARIO/gerador-testes-pytest.git)
cd gerador-testes-pytest
```

### 2. Criar um Ambiente Virtual

Recomenda-se o uso de um ambiente virtual para isolar as dependências do projeto.

```bash
python -m venv venv
# No Linux ou macOS:
source venv/bin/activate
# No Windows:
venv\Scripts\activate
```

### 3. Instalar as Dependências

Instale todas as bibliotecas necessárias a partir do arquivo `requirements.txt`.

```bash
pip install -r requirements.txt
```

### 4. Configurar as Variáveis de Ambiente

Para rodar o agente, é necessário criar um arquivo `.env` com as credenciais do Azure OpenAI.

a. Copie o arquivo de exemplo `.env.example` para um novo arquivo chamado `.env`:

```bash
cp .env.example .env
```

b. Edite o arquivo `.env` e preencha com suas credenciais do Azure OpenAI.

## Instruções de Uso

### 1. Geração dos Testes (Requer Credenciais)

Com o ambiente configurado, o agente seria executado com o seguinte comando para gerar os arquivos de teste:

```bash
python src/agente.py
```

### 2. Execução dos Testes (Verificação do Exemplo)

O arquivo de teste de exemplo fornecido neste repositório pode ser executado e validado usando o `pytest`. Este comando irá encontrar e rodar os testes localizados na pasta `testes_gerados/`.

```bash
pytest testes_gerados/
```

## Arquivo de Teste de Exemplo

Abaixo está o conteúdo do arquivo `testes_gerados/test_funcoes_exemplo.py`, que foi incluído no projeto para demonstrar a capacidade do agente.

```python
import pytest
from src.funcoes_exemplo import somar, subtrair, dividir

def test_somar_sucesso():
    """Testa a soma de dois números positivos."""
    assert somar(5, 3) == 8

def test_somar_com_nao_numerico():
    """Testa a soma com uma entrada não numérica, esperando um TypeError."""
    with pytest.raises(TypeError):
        somar(10, "a")

def test_subtrair_sucesso():
    """Testa a subtração padrão."""
    assert subtrair(10, 4) == 6

def test_subtrair_resultado_negativo():
    """Testa a subtração resultando em um número negativo."""
    assert subtrair(4, 10) == -6

def test_dividir_sucesso():
    """Testa a divisão padrão."""
    assert dividir(10, 2) == 5

def test_dividir_por_zero_levanta_excecao():
    """Testa a divisão por zero, esperando um ValueError."""
    with pytest.raises(ValueError):
        dividir(10, 0)
```