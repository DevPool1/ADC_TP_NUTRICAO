# 🥑 NutriApp - Projeto ADC 2025

## 📚 Objetivo do Trabalho

**NutriApp** é uma aplicação de consola em Python destinada a ajudar os utilizadores a monitorizar a sua ingestão nutricional diária. O projeto foca-se na implementação de funcionalidades CRUD (Create, Read, Update, Delete) para gerir utilizadores, alimentos e registos diários de refeições.
De acordo com o enunciado da TP2, temos de :

1. **Implementar uma aplicação em Python** que permita gerir utilizadores, alimentos e registos diários de refeições.
2. **Documentar o código e o funcionamento da aplicação** para facilitar a manutenção e a utilização pela equipa.
3. **Utilizar Git e GitHub** para controlar versões, trabalhar com ramos e aplicar boas práticas de desenvolvimento colaborativo.

Este ramo cumpre estes requisitos com uma aplicação de consola completa, documentação detalhada e um conjunto de testes automatizados.

## 🛠️ Funcionalidades Principais

- Gestão de utilizadores (registo, autenticação, atualização de perfil e listagem).
- Gestão de alimentos (criação, listagem, atualização e eliminação).
- Registo de refeições diárias associadas a cada utilizador com cálculo automático de calorias ingeridas.
- Interface de consola em português com menus intuitivos para apoiar a correção do trabalho prático.

* **Linguagem:** Python
* **Base de Dados:** SQLite3
* **Gestão de Versões:** Git & GitHub

## 📂 Estrutura do Projeto

```
├── docs/                # Documentação complementar (diagramas, anexos, ...)
├── src/
│   ├── crud_alimentos.py   # Operações CRUD para alimentos
│   ├── crud_login.py       # Operações CRUD para utilizadores e autenticação
│   ├── crud_registos.py    # Operações CRUD para registos diários
│   ├── database.py         # Helpers de base de dados (SQLite)
│   ├── main.py             # Ponto de entrada da aplicação de consola
│   └── utils.py            # Funções utilitárias (hashing, limpar ecrã)
├── tests/
│   ├── conftest.py         # Fixtures partilhadas para os testes
│   ├── test_alimentos_registos.py
│   └── test_crud_login.py
└── README.md
```

## ▶️ Como Executar a Aplicação

- **Executar a aplicação de consola:**

   ```bash
   python -m src.main
   ```

   O programa cria automaticamente as tabelas necessárias em `data/nutricao.db` (ou noutro caminho se definires `NUTRIAPP_DB_PATH`).


## 📖 Documentaçãoo Interna (Wiki)

Para detalhes aprofundados sobre a arquitetura, esquema da base de dados e o nosso fluxo de trabalho Git, por favor consulte a [**Wiki oficial do Projeto**](https://github.com/DevPool1/ADC_TP_NUTRICAO/wiki).