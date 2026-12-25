# 🛡️ Desafio DIO Agent: Mentor de Cibersegurança com Hermes Agent

Este repositório documenta a evolução do **DIO Agent** (repositório base: [`digitalinnovationone/dio-agent`](https://github.com/digitalinnovationone/dio-agent)) executado localmente através do **Hermes Agent** (Nous Research) no terminal do VS Code.

O objetivo do projeto é transformar o agente educacional da DIO em um **mentor de cibersegurança defensiva**, capaz de analisar vulnerabilidades como um profissional de segurança — entendendo o contexto antes de responder, avaliando impacto, probabilidade e severidade, e orientando a correção de forma didática, sem entregar respostas prontas ou instruções ofensivas.

> **Importante:** Nenhum modelo de IA foi treinado. O agente aprende e adapta seu comportamento exclusivamente através dos arquivos de conhecimento, *skills* e diretrizes em Markdown.

> **Nota sobre os arquivos no repositório:**
> * Ao término do projeto, o arquivo `app.py` foi movido para a **pasta raiz do projeto** (`desafio-dio-agent/app.py`) para facilitar a visualização e documentação final.
> * Os arquivos de instalação e execução do **Hermes Agent** são muito grandes para serem enviados ao GitHub; por isso, ele foi utilizado localmente apenas para demonstração prática da execução e dos testes do agente.

## 📁 Estrutura de Arquivos do Projeto

A organização do repositório segue exatamente a estrutura local da pasta `desafio-dio-agent`:

```text
desafio-dio-agent/
├── arquivos/                         # Arquivos auxiliares do desafio
├── dio-agent-main/                   # Projeto principal do DIO Agent
│   ├── agent/
│   │   ├── knowledge/
│   │   │   ├── dio-platform.md       # Conhecimento sobre a plataforma DIO
│   │   │   ├── learning-experiences.md # Tipos de experiências educacionais
│   │   │   └── security-basics.md    # [Criado] Fundamentos de Segurança da Informação
│   │   └── persona.md                # [Alterado] Persona com especialização em Segurança
│   ├── docs/                         # Documentação de apoio (glossário e MCP)
│   ├── skills/
│   │   ├── ai-builder-path/
│   │   ├── explain-concept/
│   │   ├── portfolio-review/
│   │   ├── study-plan/
│   │   ├── unblock-challenge/
│   │   ├── vulnerability-analysis/   # [Criada] Nova Skill de Análise de Vulnerabilidades
│   │   │   ├── README.md             # Documentação e fluxo da skill para humanos
│   │   │   └── SKILL.md              # Roteiro defensivo com name e description
│   │   └── web-search/
│   ├── .gitignore
│   ├── AGENTS.md                     # [Alterado] Diretrizes centrais e tabela de Security Skills
│   ├── CLAUDE.md
│   └── README.md
├── imagens/                          # Capturas de tela em .png (evidências de todas as etapas)
├── app.py                            # Código Python auditado e corrigido (movido para a raiz ao final)
├── dio-agent-main.zip                # Arquivo compactado original do repositório DIO
└── README.md                         # Documentação completa do desafio (este arquivo)
```

---

## 🧭 Passo a Passo Completo com Evidências (`imagens/*.png`)

### 1. Download, extração e abertura inicial do DIO Agent

1. Acesso ao repositório base `digitalinnovationone/dio-agent` no GitHub e download do pacote `dio-agent-main.zip`.
   ![Download do DIO Agent no GitHub](imagens/download_agente_dio.png)

2. Organização do ambiente local dentro de `Documentos\Desafio dio\Desafio dio agent mentor cyberseguranca\`, separando as pastas `arquivos`, `dio-agent-main` e `imagens`, e extração do ZIP.
   ![Extração do DIO Agent](imagens/extracao-agente.png)

3. Abertura do projeto no **VS Code** e inspeção do arquivo `AGENTS.md`, que define o papel do agente, a base de conhecimento em `agent/knowledge/` e a referência ao `agent/persona.md`.
   ![Configuração do agente no VS Code](imagens/configuracao-agente-vscode.png)

---

### 2. Instalação do Hermes Agent e resolução de dependências no Windows

1. Acesso ao site oficial do **Hermes Agent** (`hermesagent-nousresearch.com`) e cópia do comando de instalação via PowerShell:
   ```powershell
   irm https://hermes-agent.nousresearch.com/install.ps1 | iex
   ```
   ![Site oficial do Hermes Agent](imagens/site-hermes-agent.png)

2. Execução do instalador no terminal integrado do VS Code enquanto os arquivos `persona.md` e `app.py` eram revisados.
   ![Instalação inicial do Hermes Agent](imagens/instalacao-hermes-agent.png)

3. Desativação temporária da proteção em tempo real e da proteção na nuvem no **Segurança do Windows (Microsoft Defender)** durante a extração de dependências (com recomendação de reativação após concluir).
   ![Antivírus desabilitado temporariamente](imagens/antivirus-desabilitado.png)

4. Falhas de extração/integridade do Git embutido (`pinned git extracted without git-remote-https`), levando a novas tentativas de instalação.
   ![Segunda tentativa de instalação do Hermes Agent](imagens/instalacao-hermes-agent-2.png)
   ![Erro na instalação do Hermes Agent](imagens/erro-instalacao-hermes-agent.png)

5. Instalação do **Git for Windows** (`Git 2.56.1.2 Setup`) via `winget` para resolver a dependência.
   ![Instalação do Git via winget](imagens/instalacao-git.png)

6. Reexecução do instalador do Hermes Agent, concluindo o *bootstrap* do Python (`v1.1.1`) e o descompactamento de dependências como `ffmpeg` e `node`.
   ![Reinstalação do Hermes Agent](imagens/reinstalacao-hermes-agent.png)

7. Confirmação da conclusão da instalação e execução inicial do comando `hermes` no terminal.
   ![Execução inicial do Hermes Agent](imagens/execucao-hermes-agent.png)

---

### 3. Auditoria, correção e validação do `app.py` (AppSec)

1. Organização da pasta do desafio como `desafio-dio-agent`, abertura do `app.py` vulnerável (`fazer_login` montando SQL por interpolação direta) e envio do *prompt* pedindo atuação como especialista em **AppSec**.
   ![Prompt para correção de código no Hermes](imagens/promt-hermes-correcao-codigo.png)

2. Acompanhamento da varredura inicial do agente no projeto.
   ![Execução da auditoria do app.py](imagens/execucao-hermes-app-py.png)

3. Identificação de bloqueio no **Segurança do Windows** (*Acesso a pastas controladas* bloqueando `python.exe` dentro da pasta sincronizada pelo OneDrive).
   ![Permissão de execução no Segurança do Windows](imagens/permitindo-execucao-hemes.png)

4. Continuação da execução do agente, incluindo testes automatizados em banco temporário (`teste_auth.db`) validando credencial válida, senha incorreta, entrada com sintaxe SQL e tipo inválido (`None`).
   ![Continuação da execução do Hermes](imagens/continuando-execucao-hermes.png)

5. Refinamento do escopo do *prompt* apontando `app.py` na pasta `agent` e revisão das explicações e do *diff* de correção (`?`, `LIMIT 1`, `finally`, `logging`).
   ![Execução Hermes Agent 1](imagens/execucao-hermes-agent-1.png)
   ![Execução Hermes Agent 2](imagens/execucao-hermes-agent-2.png)
   ![Execução Hermes Agent 3](imagens/execucao-hermes-agent-3.png)
   ![Execução Hermes Agent 4](imagens/execucao-hermes-agent-4.png)
   ![Execução Hermes Agent 5](imagens/execucao-hermes-agent-5.png)

6. Confirmação da aplicação direta em `dio-agent-main/agent/app.py`, explicação do risco de *bypass* de autenticação sem *payload* pronto e classificação formal da falha (**CWE-89 / OWASP Top 10 2021: A03**; mapeamento complementar **MITRE ATT&CK T1190**).
   ![Execução Hermes Agent 6](imagens/execucao-hermes-agent-6.png)
   ![Execução Hermes Agent 7](imagens/execucao-hermes-agent-7.png)
   ![Execução Hermes Agent 8](imagens/execucao-hermes-agent-8.png)
   ![Falha identificada pelo Hermes](imagens/falha-identificada-pelo-hermes.png)

7. Conferência do `app.py` comentado (com geração de `log.txt` na raiz). Ao final do projeto, o arquivo `app.py` foi movido para a raiz do repositório (`desafio-dio-agent/app.py`) para documentação.
   ![Código corrigido e comentado](imagens/codigo-corrigido-comentado.png)

---

### 4. Criação da especialização defensiva (Skill, Conhecimento, Persona e `AGENTS.md`)

1. Criação e abertura de `dio-agent-main/skills/vulnerability-analysis/SKILL.md` com o roteiro defensivo (`name: vulnerability-analysis` e `description`).
   ![Skill vulnerability-analysis SKILL.md](imagens/skill-agent-dio.png)

2. Criação e abertura de `dio-agent-main/skills/vulnerability-analysis/README.md` documentando objetivo e fluxo em 5 etapas.
   ![README da skill vulnerability-analysis](imagens/readme-skill-agent-dio.png)

3. Criação de `dio-agent-main/agent/knowledge/security-basics.md` com vulnerabilidade, ameaça, risco e tríade **CID**.
   ![Base de conhecimento security-basics.md](imagens/security-basics-dio-agent.png)

4. Adição da seção `# Especialização em Segurança` em `dio-agent-main/agent/persona.md`.
   ![Especialização em segurança no persona.md](imagens/skill-adicionada-agent-dio-especialista-em-seguranca.png)

5. Referência a `vulnerability-analysis` na seção `## Security Skills` do `AGENTS.md`.
   ![Skill adicionada no AGENTS.md](imagens/skill-adicionada-agent-md-dio.png)

---

### 5. Testes práticos da skill no Hermes e conferência final

1. Execução do `hermes` **dentro da pasta do projeto** (`dio-agent-main/`) e simulação de um cenário de servidor Ubuntu de laboratório exposto na internet.
   ![Testando skills 1](imagens/testando-skills.png)

2. Verificação do carregamento de `vulnerability-analysis`, `persona.md` e `SKILL.md`, com solicitação de inventário local (`lsb_release -a`, `sudo ss -tulpn`, `sudo ufw status verbose`, `apt list --upgradable`) e perguntas de contexto uma por vez.
   ![Testando skills 2](imagens/testando-skills-2.png)
   ![Testando skills 3](imagens/testando-skills-3.png)
   ![Testando skills 4](imagens/testando-skills-4.png)
   ![Testando skills 5](imagens/testando-skills-5.png)
   ![Testando skills 6](imagens/testando-skills-6.png)
   ![Testando skills 7](imagens/testando-skills-7.png)

3. Condução até um exemplo hipotético de triagem profissional (Ubuntu 22.04, SSH exposto, preservação de evidências com *snapshot*, contenção, reconstrução por imagem confiável e ordem de investigação).
   ![Testando skills 8](imagens/testando-skills-8.png)
   ![Testando skills 9](imagens/testando-skills-9.png)
   ![Testando skills 10](imagens/testando-skills-10.png)

4. Conferência final da estrutura de pastas no Explorador de Arquivos (`arquivos`, `dio-agent-main`, `imagens` atualizada e `dio-agent-main.zip`).
   ![Estrutura final de pastas do projeto](imagens/estrutura-final-pastas.png)

---

## 💻 Código Auditado e Corrigido (`app.py` na raiz do projeto)

```python
import logging
import sqlite3

# Caminho do arquivo SQLite usado para validar as credenciais.
DB_PATH = "banco_de_dados.db"
# Logger do módulo para registrar falhas sem expor detalhes ao usuário.
logger = logging.getLogger(__name__)


def fazer_login(usuario, senha):
    """Valida usuário e senha e retorna o resultado do acesso."""
    # Confere os tipos antes de usar os valores na consulta ao banco.
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    # Conecta ao SQLite e procura uma linha com as credenciais informadas.
    try:
        conexao = sqlite3.connect(DB_PATH)
        try:
            # Usa parâmetros separados para tratar os dados como valores, não como SQL.
            resultado = conexao.execute(
                "SELECT 1 FROM usuarios "
                "WHERE username = ? AND password = ? LIMIT 1",
                (usuario, senha),
            ).fetchone()
        finally:
            # Fecha a conexão mesmo se a consulta falhar.
            conexao.close()
    except sqlite3.Error:
        # Não exponha detalhes do banco nem credenciais ao cliente.
        logger.exception("Falha ao consultar autenticação")
        return "Acesso Negado."

    # Converte a existência de um resultado em uma resposta simples ao chamador.
    return "Acesso Permitido!" if resultado else "Acesso Negado."
```

> **Nota de segurança para produção:** além da parametrização da consulta SQL, em sistemas reais as senhas devem ser armazenadas e verificadas com *hashes* seguros (como **Argon2** ou **bcrypt**) em vez de texto simples.

---

## ⚙️ Como Executar o Agente no Harness (Hermes Agent)

> **Cuidado importante:** sempre abra o terminal **dentro da pasta do projeto** (`dio-agent-main/`) para que o agente encontre o `AGENTS.md`, o `persona.md`, a base de conhecimento e as *skills*. O Hermes Agent não está incluído neste repositório por conta do seu tamanho, sendo necessário instalá-lo localmente caso deseje reproduzir a demonstração.

```bash
cd "dio-agent-main"
hermes
```

---

## 🚀 Melhorias Escolhidas e Próximos Passos

* **Formato padronizado de análise:** garantir que toda análise de vulnerabilidade apresente **Impacto**, **Probabilidade** e **Severidade** para facilitar a comparação entre casos.
* **Novas skills defensivas:** expandir o projeto com uma skill de testes de segurança defensivos e/ou trilha de estudos em cibersegurança.
* **Integração DevSecOps:** levar a revisão de código seguro para o fluxo de desenvolvimento antes da produção.

---

## ✅ Checklist Antes de Submeter na DIO

* [x] A skill nova (`vulnerability-analysis`) tem o `SKILL.md` com `name` e `description` e aparece no `AGENTS.md`.
* [x] Os testes usam apenas código (`app.py`) e servidores próprios, de laboratório.
* [x] Todo arquivo e toda pasta citada no `README.md` existem e têm conteúdo.
* [x] Evidências (prints da análise do `app.py` e das perguntas de contexto do agente) salvas na pasta `imagens/` em `.png`.
* [ ] Confirmar que o repositório no GitHub está **público**, na sua conta, com nome legível em minúsculas e sem acentos.
* [ ] Enviar o **link do repositório** (e não de um arquivo específico) na entrega do desafio.

---

## 📄 Licença

Projeto desenvolvido para fins educacionais no âmbito do desafio da **DIO (Digital Innovation One)**.
