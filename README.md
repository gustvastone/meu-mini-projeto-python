# Gerenciador de Tarefas — Python CLI

![Python](https://img.shields.io/badge/Python-7C3AED?style=flat-square&logo=python&logoColor=white)
![Projeto de estudo](https://img.shields.io/badge/Status-Projeto%20de%20estudo-312E53?style=flat-square)

Gerenciador de tarefas no terminal (CLI), criado para praticar lógica de programação, estruturas de dados, funções e versionamento com Git.

## Funcionalidades

- Cadastro de tarefas com ID sequencial e status pendente ou concluído.
- Listagem de tarefas.
- Busca parcial e filtro exato por título, ignorando acentos e maiúsculas/minúsculas.
- Atualização de status e remoção por ID.
- Validação de status e entradas numéricas.

## Como executar

Requisitos: Python 3 e Git (caso prefira clonar o repositório). O programa utiliza apenas a biblioteca padrão do Python.

```bash
git clone https://github.com/gustvastone/meu-mini-projeto-python.git
cd meu-mini-projeto-python
python gerenciador_tarefas_cli.py
```

No Windows, também é possível usar `py gerenciador_tarefas_cli.py`.

## Menu

```text
[1] Adicionar tarefa
[2] Listar tarefas
[3] Buscar tarefas por titulo
[4] Filtrar tarefas por titulo
[5] Atualizar status de uma tarefa
[6] Remover tarefa
[0] Sair
```

Experimente cadastrar uma tarefa, listar pelo menu e alterar seu status usando o ID exibido.

## Conceitos praticados

Listas, dicionários, funções, laços, condicionais, tratamento de exceções, compreensão de listas e normalização de texto com `unicodedata`.

## Limitações e próximos passos

Os dados ficam em memória e são descartados quando o programa termina. Possíveis melhorias: persistência em JSON, validação adicional de títulos e testes automatizados.

## Autor

Gustavo Rodrigues — [GitHub](https://github.com/gustvastone) · [HMR Lab](https://www.instagram.com/gustavohmr.lab/)
