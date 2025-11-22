# Scriptum - Sistema de Gerenciamento de Acervo de Livros

## Descrição

O projeto **Scriptum** foi criado para auxiliar funcionários de livrarias a organizar e gerenciar seu inventário de forma prática e eficiente. É um sistema simples, desenvolvido em Python, que utiliza SQLite para armazenar dados localmente.

## Características

- Sistema leve e prático
- Interface de linha de comando colorida e intuitiva
- Design moderno com cores e formatação visual
- Banco de dados SQLite integrado
- Operações básicas de CRUD (Create, Read, Update, Delete)
- Geração de relatórios estatísticos com gráficos visuais

## Funcionalidades

O Scriptum possui 5 funções principais:

1. **Cadastrar livro**: Solicita dados do livro (título, autor, gênero, status) e grava no repositório.
2. **Consultar livros**: Exibe todos os livros cadastrados, permitindo filtros por autor, gênero ou status.
3. **Atualizar dados do livro**: Permite alterar informações de um livro específico, como título, autor ou status.
4. **Excluir livro**: Remove um livro do acervo do sistema.
5. **Gerar relatórios**: Exibe estatísticas do acervo, como total de livros cadastrados, quantos estão emprestados e disponíveis, e quantidade de livros por gênero.

## Requisitos

- Python 3.6 ou superior
- SQLite3 (incluído no Python)
- Terminal que suporta códigos ANSI (Windows 10+, Linux, macOS)

**Nota:** A interface utiliza códigos ANSI para cores. No Windows, certifique-se de estar usando o PowerShell ou Terminal do Windows 10+ para melhor experiência visual.

## Instalação

1. Certifique-se de ter o Python instalado em seu sistema.
2. Baixe ou clone os arquivos do projeto.
3. Não é necessário instalar dependências adicionais, pois o projeto utiliza apenas bibliotecas padrão do Python.

## Como Usar

1. Execute o arquivo principal:
   ```bash
   python scriptum.py
   ```

2. O sistema exibirá um menu com as opções disponíveis.

3. Escolha a opção desejada digitando o número correspondente.

4. Siga as instruções na tela para cada operação.

## Estrutura do Projeto

```
scriptum/
├── scriptum.py      # Arquivo principal com a interface e lógica do sistema
├── database.py      # Módulo de gerenciamento do banco de dados SQLite
├── ui.py            # Módulo de interface visual (cores, formatação, elementos visuais)
├── scriptum.db      # Banco de dados SQLite (criado automaticamente)
└── README.md        # Este arquivo
```

## Banco de Dados

O sistema utiliza SQLite e cria automaticamente o arquivo `scriptum.db` na primeira execução. A tabela `livros` possui os seguintes campos:

- `id`: Identificador único (chave primária)
- `titulo`: Título do livro
- `autor`: Autor do livro
- `genero`: Gênero do livro
- `status`: Status do livro (Disponível ou Emprestado)

## Desenvolvimento

Este projeto foi desenvolvido seguindo metodologias ágeis, com entregas frequentes, revisões constantes e prototipagem de telas e funcionalidades, garantindo que o sistema fosse útil e fácil de usar.

## Objetivos

- Tornar o controle de inventário mais ágil
- Reduzir erros em registros
- Facilitar o acesso à informação
- Tornar o trabalho do dia a dia mais organizado

## Licença

Este projeto foi desenvolvido como trabalho acadêmico do primeiro semestre do curso de Engenharia de Software.

