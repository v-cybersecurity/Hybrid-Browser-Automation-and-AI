# Hybrid-Browser-Automation-and-AI
An educational task analysis project using Python, Selenium and Google Gemini.

> **Quer testar o projeto?**
> Consulte o [Guia de Instalação e Execução](docs/INSTALACAO_E_EXECUCAO.md)
> para configurar o ambiente e executar a aplicação localmente.

# Automação Híbrida de Navegador e IA

Projeto desenvolvido em Python que integra automação de navegador e Inteligência Artificial para auxiliar na análise de atividades educacionais.

A aplicação utiliza Selenium para automatizar etapas de navegação em uma plataforma educacional e a API do Google Gemini para interpretar questões a partir de capturas de tela, organizar as informações em JSON e apresentar sugestões de respostas no terminal.

## Objetivo

O projeto surgiu da ideia de transformar tarefas repetitivas em uma oportunidade de aprendizado, explorando como a automação de processos e a Inteligência Artificial podem trabalhar em conjunto.

A proposta foi desenvolver um protótipo capaz de automatizar etapas iniciais de navegação e utilizar IA multimodal para auxiliar na interpretação de questões educacionais.

## Tecnologias utilizadas

- **Python:** linguagem principal do projeto.
- **Selenium:** automação e interação com o navegador.
- **Google Gemini API:** interpretação de imagens e textos por Inteligência Artificial.
- **Pillow (PIL):** carregamento e manipulação de imagens.
- **JSON:** organização e conversão dos dados retornados pela IA.
- **Regex (Expressões Regulares):** identificação e extração do conteúdo JSON presente na resposta do modelo.

## Arquitetura e fluxo de funcionamento

O fluxo abaixo representa as principais etapas da aplicação, desde a inicialização até a apresentação dos resultados.

```mermaid
flowchart TD
    A["Inicialização do Python"] --> B["Importação das bibliotecas e configurações"]
    B --> C["Selenium inicia o navegador"]
    C --> D["Login e navegação automatizada"]
    D --> E["Acesso às tarefas"]
    E --> F["Intervenção do usuário: CAPTCHA e posicionamento da questão"]
    F --> G["Captura de tela"]
    G --> H["Carregamento e processamento da imagem com Pillow"]
    H --> I["Envio da imagem e do prompt ao Gemini"]
    I --> J["Recebimento da resposta textual"]
    J --> K["Extração do conteúdo JSON com Regex"]
    K --> L["Conversão do JSON com json.loads()"]
    L --> M["Identificação do tipo de questão e extração das respostas"]
    M --> N["Apresentação dos resultados no terminal"]
    N --> O["Encerramento do navegador"]
```

## Principais funcionalidades

- Inicialização e controle do navegador por meio do Selenium.
- Automatização de etapas de login e navegação na plataforma.
- Captura de tela da questão selecionada pelo usuário.
- Extração de texto da página para complementar o contexto enviado à IA.
- Envio da imagem e do texto para o Google Gemini.
- Identificação do formato da questão, como múltipla escolha, preenchimento de lacunas e ordenação.
- Organização da resposta recebida em uma estrutura JSON.
- Apresentação das sugestões de resposta no terminal.

## Integração com Inteligência Artificial

A integração com o Gemini é uma das partes centrais do projeto.

A aplicação envia uma captura de tela acompanhada de um prompt com instruções para que o modelo identifique o tipo de questão e organize as respostas em um formato JSON.

Em seguida, o Python utiliza expressões regulares para localizar o conteúdo JSON na resposta textual. Com `json.loads()`, esse conteúdo é convertido em um dicionário Python, permitindo acessar os dados e trabalhar com eles por meio de condicionais.

## Tratamento de erros

O projeto também possui um tratamento específico para erros relacionados à cota ou ao limite de requisições da API do Gemini.

Quando identifica erros como `429` ou `RESOURCE_EXHAUSTED`, a aplicação alterna para outra chave de API configurada.

Essa implementação representa uma tentativa de manter a continuidade do fluxo, embora ainda existam limitações no mecanismo de repetição das requisições.

## Limitações conhecidas

O projeto ainda está em fase de protótipo e possui limitações:

- A automação foi desenvolvida com base em uma plataforma educacional específica.
- A resolução do CAPTCHA e o posicionamento inicial da questão dependem da intervenção do usuário.
- A interação automatizada com os elementos de resposta ainda não funciona de maneira confiável.
- O tratamento de erros e a comunicação com a API podem ser aprimorados.

Atualmente, o foco está na automação da navegação, na interpretação das questões pela IA e na apresentação das sugestões no terminal.

## Aprendizados

Durante o desenvolvimento, tive contato prático com diferentes conceitos e ferramentas:

- Automação de navegadores com Selenium.
- Localização e interação com elementos HTML.
- Captura e manipulação de imagens.
- Integração com APIs de Inteligência Artificial.
- Envio de dados multimodais para modelos de IA.
- Expressões regulares e manipulação de JSON.
- Tratamento de exceções e organização de fluxos em Python.

## Considerações finais

Este projeto foi desenvolvido ao longo de quatro dias, partindo de conhecimentos iniciais em Python e sem experiência prévia com automação de navegadores.

Durante o processo, a Inteligência Artificial foi utilizada como ferramenta de apoio ao desenvolvimento, auxiliando na exploração de bibliotecas, implementação de funcionalidades e compreensão de conceitos técnicos.

Mais do que o resultado final, o projeto representa uma experiência prática de aprendizado e integração entre diferentes tecnologias.


## Demonstração do projeto

### 1. Inicialização e captura da questão

A aplicação solicita que o usuário posicione a questão na tela e inicia a captura dos dados.

![Inicialização](docs/images/Inicio.png)

### 2. Resposta recebida do Gemini

O modelo analisa a imagem e retorna uma resposta estruturada em JSON.

![Resposta do Gemini](docs/images/JSON.png)

### 3. Interpretação das respostas pelo Python

O Python interpreta o JSON, identifica o tipo de questão e extrai as respostas sugeridas.

![Respostas](docs/images/Respostas.png)


## Observação sobre a demonstração

Foram utilizadas capturas de tela do terminal para demonstrar o funcionamento do projeto. Não foi produzido um vídeo de execução para evitar a exposição da plataforma educacional utilizada durante o desenvolvimento e possíveis problemas relacionados às suas políticas de uso e privacidade.

As imagens foram selecionadas para apresentar as etapas técnicas da aplicação sem revelar informações da plataforma ou dados pessoais.

Escopo da versão pública: esta versão disponibiliza os módulos de análise de imagens, integração com a API Gemini e processamento de respostas JSON. A automação específica de navegação utilizada no protótipo original não está incluída. Para testar a aplicação, o usuário fornece uma imagem local e configura sua própria chave de API.
