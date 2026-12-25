# 🛡️ Desafio DIO Agent: Mentor de Cibersegurança com Hermes Agent

Este repositório documenta a evolução do **DIO Agent** (repositório base: [`digitalinnovationone/dio-agent`](https://github.com/digitalinnovationone/dio-agent)) executado localmente através do **Hermes Agent** (Nous Research) no terminal do VS Code.

O objetivo do projeto é transformar o agente educacional da DIO em um **mentor de cibersegurança defensiva**, capaz de analisar vulnerabilidades como um profissional de segurança — entendendo o contexto antes de responder, avaliando impacto, probabilidade e severidade, e orientando a correção de forma didática, sem entregar respostas prontas ou instruções ofensivas.

> **Importante:** Nenhum modelo de IA foi treinado. O agente aprende e adapta seu comportamento exclusivamente através dos arquivos de conhecimento, *skills* e diretrizes em Markdown.

---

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
│   │   ├── app.py                    # Código Python auditado e corrigido (SQLite)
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
├── imagens/                          # Capturas de tela (evidências de todas as etapas)
├── dio-agent-main.zip                # Arquivo compactado original do repositório DIO
└── README.md                         # Documentação completa do desafio (este arquivo)
```

---

## 🧭 Passo a Passo Completo (Cronologia das Evidências)

### 1. Download, extração e abertura inicial do DIO Agent
1. Acesso ao repositório base `digitalinnovationone/dio-agent` no GitHub e download do pacote `dio-agent-main.zip`.
2. Organização do ambiente local dentro de `Documentos\Desafio dio\desafio-dio-agent\`, separando as pastas `arquivos`, `dio-agent-main` e `imagens`.
3. Abertura do projeto no **VS Code** e inspeção do arquivo `AGENTS.md`, que define o papel do agente, a base de conhecimento em `agent/knowledge/` e a referência ao `agent/persona.md`.

### 2. Instalação do Hermes Agent e resolução de dependências no Windows
1. Acesso à documentação oficial do **Hermes Agent** (`hermesagent-nousresearch.com`) e cópia do comando de instalação via PowerShell:
   ```powershell
   irm https://hermes-agent.nousresearch.com/install.ps1 | iex
   ```
2. Execução do instalador no terminal integrado do VS Code enquanto os arquivos `persona.md` e `app.py` eram preparados.
3. Desativação temporária da proteção em tempo real e da proteção na nuvem no **Segurança do Windows (Microsoft Defender)** durante a extração de dependências (com recomendação de reativação após concluir).
4. **Resolução de erro de dependência:** o instalador exibiu falhas de extração do Git embutido (`pinned git extracted without git-remote-https` / `pinned git is incomplete; reinstalling`). O problema foi resolvido instalando o **Git for Windows** (`Git 2.56.1.2 Setup`) via `winget`.
5. Reexecução do instalador do Hermes Agent, concluindo o *bootstrap* do Python (`v1.1.1`) e o descompactamento de dependências como `ffmpeg` e `node`.
6. Confirmação da instalação com sucesso e execução inicial do comando `hermes` no terminal.

### 3. Auditoria, correção e validação do `app.py` (AppSec)
1. Criação do arquivo `dio-agent-main/agent/app.py` com uma função `fazer_login(usuario, senha)` intencionalmente vulnerável (montando a query SQL por interpolação direta via f-string).
2. Envio de um *prompt* ao Hermes solicitando atuação como **especialista em AppSec** para ler o `app.py`, identificar falhas críticas, explicar como um atacante poderia explorá-las, citar a técnica de mitigação e reescrever o código.
3. Monitoramento da varredura do agente no projeto e identificação de bloqueio no **Segurança do Windows** (*Acesso a pastas controladas* bloqueando o `python.exe` dentro da pasta sincronizada pelo OneDrive).
4. Execução de testes automatizados pelo agente em banco temporário (`teste_auth.db`) validando:
   - Credencial válida (`Acesso Permitido!`);
   - Senha incorreta (`Acesso Negado.`);
   - Tentativa de entrada com sintaxe SQL (`Acesso Negado.`);
   - Tipo de entrada inválido (`None`) (`Acesso Negado.`).
5. Aplicação da refatoração diretamente em `dio-agent-main/agent/app.py` com:
   - Consultas parametrizadas (`?`);
   - Validação de tipos (`isinstance(..., str)`);
   - `LIMIT 1` na consulta;
   - Fechamento seguro da conexão em bloco `finally`;
   - Tratamento de `sqlite3.Error` com `logging` (sem expor detalhes internos ao cliente).
6. Solicitação de explicação sobre o risco de exploração (recebendo análise didática de *bypass* de autenticação sem exposição de *payload* pronto) e classificação formal da falha:
   - **Tipo:** Injeção SQL (*SQL Injection* / SQLi)
   - **CWE:** `CWE-89` (*Improper Neutralization of Special Elements used in an SQL Command*)
   - **OWASP Top 10 (2021):** `A03 – Injection`
   - **MITRE ATT&CK (mapeamento complementar):** Tática *Initial Access* — `T1190: Exploit Public-Facing Application`

### 4. Criação da especialização defensiva (Skill, Conhecimento, Persona e `AGENTS.md`)
1. **Skill (`dio-agent-main/skills/vulnerability-analysis/SKILL.md`):** criação do roteiro defensivo contendo cabeçalho YAML (`name: vulnerability-analysis` e `description`) e processo estruturado para análises de segurança.
2. **Documentação da Skill (`dio-agent-main/skills/vulnerability-analysis/README.md`):** explicação para humanos com objetivo e fluxo em 5 etapas (*Entender o cenário*, *Coletar informações*, *Explicar o risco*, *Apresentar melhorias* e *Ensinar prevenção*).
3. **Base de Conhecimento (`dio-agent-main/agent/knowledge/security-basics.md`):** documentação de fundamentos essenciais (vulnerabilidade, ameaça, risco = probabilidade × impacto, e tríade **CID**: Confidencialidade, Integridade e Disponibilidade).
4. **Persona (`dio-agent-main/agent/persona.md`):** adição da seção `# Especialização em Segurança`, orientando o agente a agir como mentor, explicar conceitos, fazer perguntas antes de responder e priorizar boas práticas defensivas.
5. **Diretrizes Centrais (`dio-agent-main/AGENTS.md`):** adição da seção `## Security Skills`, referenciando `vulnerability-analysis` para que o agente saiba exatamente quando acioná-la.

### 5. Testes práticos da skill no Hermes e conferência final
1. Execução do comando `hermes` **dentro da pasta do projeto** (`dio-agent-main/`) para garantir o carregamento correto dos arquivos locais.
2. Simulação de cenário real em laboratório:
   > *"Quero analisar uma vulnerabilidade em um servidor meu de laboratório, que roda Ubuntu e que está exposto na internet, não sei por onde começar."*
3. Confirmação de que o agente carregou automaticamente `skills/vulnerability-analysis/SKILL.md` e `agent/persona.md`, conduzindo a conversa com:
   - **Perguntas de contexto (uma por vez)** antes de sugerir qualquer intervenção (serviço principal, exposição e período conectado);
   - **Inventário defensivo local:** comandos seguros (`lsb_release -a`, `sudo ss -tulpn`, `sudo ufw status verbose`, `apt list --upgradable`);
   - **Preservação de evidências:** orientação para criar *snapshot*/backup antes de alterar ou atualizar o sistema, e alerta para não expor senhas, chaves ou IP público.
4. Solicitação de um **exemplo hipotético de triagem profissional** (Ubuntu 22.04 com SSH exposto e acesso desconhecido nos logs), demonstrando a mudança de escopo de *checagem preventiva* para *investigação de possível incidente*, priorizando contenção no firewall, reconstrução por imagem confiável e rotação de credenciais.
5. Conferência final da estrutura de pastas no Explorador de Arquivos (`arquivos`, `dio-agent-main`, `imagens` e `dio-agent-main.zip`).

---

## 💻 Código Auditado e Corrigido (`dio-agent-main/agent/app.py`)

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

> **Cuidado importante:** sempre abra o terminal **dentro da pasta do projeto** (`dio-agent-main/`) para que o agente encontre o `AGENTS.md`, o `persona.md`, a base de conhecimento e as *skills*.

```powershell
cd "dio-agent-main"
hermes
```

---

## 🚀 Melhorias Escolhidas e Próximos Passos

- **Formato padronizado de análise:** garantir que toda análise de vulnerabilidade apresente **Impacto**, **Probabilidade** e **Severidade** para facilitar a comparação entre casos.
- **Novas skills defensivas:** expandir o projeto com uma skill de testes de segurança defensivos e/ou trilha de estudos em cibersegurança.
- **Integração DevSecOps:** levar a revisão de código seguro para o fluxo de desenvolvimento antes da produção.

---

## ✅ Checklist Antes de Submeter na DIO

- [x] A skill nova (`vulnerability-analysis`) tem o `SKILL.md` com `name` e `description` e aparece no `AGENTS.md`.
- [x] Os testes usam apenas código (`app.py`) e servidores próprios, de laboratório.
- [x] Todo arquivo e toda pasta citada no `README.md` existem e têm conteúdo.
- [x] Evidências (prints da análise do `app.py` e das perguntas de contexto do agente) salvas na pasta `imagens/`.
- [ ] Confirmar que o repositório no GitHub está **público**, na sua conta, com nome legível em minúsculas e sem acentos.
- [ ] Enviar o **link do repositório** (e não de um arquivo específico) na entrega do desafio.

---

## 📄 Licença

Projeto desenvolvido para fins educacionais no âmbito do desafio da **DIO (Digital Innovation One)**.