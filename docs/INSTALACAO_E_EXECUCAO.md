# Guia de Instalação e Execução

Este documento apresenta os passos necessários para configurar o ambiente e executar o projeto localmente.

## 1. Pré-requisitos

Antes de começar, você precisará de:

- Python instalado.
- Git instalado.
- Uma chave de API do Google Gemini.

## 2. Baixando o projeto

Clone o repositório:

```bash
git clone https://github.com/v-cybersecurity/Hybrid-Browser-Automation-and-AI
```

Entre na pasta do projeto:

```bash
cd Hybrid-Browser-Automation-and-AI
```

## 3. Criando o ambiente virtual

Crie um ambiente virtual para instalar as dependências:

```bash
python -m venv .venv
```

Ative o ambiente no Windows:

```bash
.venv\Scripts\activate
```

## 4. Instalando as dependências

Com o ambiente virtual ativado, execute:

```bash
pip install -r requirements.txt
```

## 5. Configurando a API Gemini

Crie uma cópia do arquivo `.env.example` com o nome `.env`.

No arquivo `.env`, substitua o valor de exemplo pela sua própria chave:

```env
GEMINI_API_KEY=sua_chave_aqui
```

**Importante:** não compartilhe ou publique sua chave de API.

## 6. Executando o projeto

Acesse a pasta `src`:

```bash
cd src
```

Execute:

```bash
python main.py
```

Quando solicitado, informe o caminho da imagem que deseja analisar.

## 7. Observações

- O projeto utiliza a API Gemini para analisar imagens e gerar respostas estruturadas.
- É necessário possuir uma chave de API válida.
- Esta versão pública trabalha com imagens fornecidas localmente.
- A automação específica de navegação da plataforma utilizada durante o desenvolvimento não faz parte desta versão pública.


