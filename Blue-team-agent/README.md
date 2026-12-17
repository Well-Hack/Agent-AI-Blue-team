# 🛡️ Blue Team Agent — Mentor de Cibersegurança & AppSec

Especialização do [DIO Agent](https://github.com) transformado em um **mentor de Cibersegurança (Blue Team & AppSec)**. 

Em vez de entregar respostas prontas ou comandos soltos, o agente atua como um analista de segurança sênior: investiga o contexto do ambiente antes de agir, classifica falhas (CWE e MITRE ATT&CK), avalia impacto, probabilidade e severidade, e orienta a remediação com foco na tríade CIA (Confidencialidade, Integridade e Disponibilidade).

---

## 🎯 Por que essa especialização?

Muitos estudantes e desenvolvedores usam IA para "corrigir" códigos sem entender a causa raiz da vulnerabilidade. Este projeto adapta a arquitetura do agente apenas por meio de engenharia de contexto e arquivos Markdown (sem fine-tuning de modelos) para ensinar o **raciocínio defensivo** passo a passo.

---

## 🗂️ Arquivos Criados e Alterados

Com base no repositório original, as seguintes modificações foram implementadas na pasta `Blue-team-agent/`:

* **`skills/Vulnerability-analysis/SKILL.md` e `README.md`**: Nova habilidade que ensina o agente a conduzir análises de vulnerabilidades em 6 etapas (Contexto, Conceito, Classificação/Risco, Investigação, Correção e Verificação de Aprendizado).
* **`agent/knowledge/Security-Basic.md`**: Base de conhecimento fundamental cobrindo conceitos de vulnerabilidade, ameaça, risco, tríade CID/CIA e boas práticas de defesa.
* **`agent/persona.md`**: Ajuste na personalidade e no tom do agente para adotar postura analítica, cautelosa e didática voltada à segurança defensiva.
* **`AGENTS.md`**: Atualização da tabela de roteamento de skills para que o harness reconheça automaticamente quando acionar a análise de vulnerabilidades.
* **`agent/app.py.bak`**: Versão antiga (vulnerável) da aplicação de laboratório (API de login em Flask + SQLite com concatenação de strings), mantida para demonstrar a detecção inicial de *SQL Injection* (CWE-89).
* **`agent/app.py`**: Versão atual (corrigida) da aplicação de laboratório utilizando consultas parametrizadas, usada na reanálise para confirmar a mitigação da falha.

---

## 🚀 Como Executar no Harness (Google Antigravity)

Para este projeto, optou-se por explorar o **Google Antigravity** como harness de execução (aproveitando a liberdade de escolha de ferramenta proposta no desafio):

1. Instale e configure o **Google Antigravity** seguindo a [documentação oficial](https://antigravity.google).
2. Clone este repositório:
   ```bash
   git clone https://github.com
   ```
3. Abra no Antigravity **exatamente a pasta onde está localizado o arquivo `AGENTS.md`** (`Blue-team-agent/`):
   ```bash
   cd agent-ai-blue-team/Blue-team-agent
   ```
   > ⚠️ **Importante:** Abrir o harness fora da pasta que contém o `AGENTS.md` impede o carregamento automático da persona, da base de conhecimento e das skills.

---

## 🧪 Melhoria Implementada & Testes Realizados

Além do fluxo padrão de avaliação de risco, a skill `vulnerability-analysis` foi aprimorada para atuar em revisões de **Application Security (AppSec)**, exigindo:
* Identificação técnica com **CWE** e mapeamento no framework **MITRE ATT&CK**;
* Explicação didática do vetor de ataque em ambiente controlado;
* Reescrita do código aplicando práticas seguras (como consultas parametrizadas).

### Cenários Validados
1. **Análise da Versão Antiga (`agent/app.py.bak`):** Identificação de SQL Injection na rota `/login`, demonstração de bypass de autenticação e recomendação de refatoração.
2. **Reanálise da Versão Atual (`agent/app.py`):** Nova varredura após aplicação das consultas parametrizadas, confirmando que a vulnerabilidade foi mitigada.
3. **Análise de Infraestrutura:** Simulação de servidor Ubuntu de laboratório exposto na internet, validando se o agente solicita contexto antes de sugerir qualquer comando.

---
