# Sistema de Controle de Farmácia

Aplicação web desenvolvida com **Python, Flask e SQL Server**, com o objetivo de auxiliar no gerenciamento de uma farmácia por meio de funcionalidades de cadastro, controle de estoque e registro de vendas.

O projeto foi desenvolvido para praticar conceitos de desenvolvimento Backend, integração com banco de dados e construção de aplicações web.

## 🛠️ Tecnologias utilizadas

- **Python:** linguagem principal da aplicação.
- **Flask:** desenvolvimento da aplicação web e gerenciamento de rotas.
- **SQL Server:** gerenciamento e armazenamento dos dados.
- **PyODBC:** conexão entre Python e SQL Server.
- **Python-dotenv:** gerenciamento de variáveis de ambiente.
- **HTML5:** estrutura das páginas.
- **CSS3:** estilização e organização visual da interface.

##  Funcionalidades

### Gerenciamento de usuários
- Cadastro de usuários.
- Login no sistema.

### Gerenciamento de medicamentos
- Cadastro de medicamentos.
- Organização das informações dos medicamentos.

###  Controle de estoque
- Gerenciamento do estoque de medicamentos.
- Controle das quantidades disponíveis.

###  Gerenciamento de vendas
- Registro de vendas de medicamentos.
- Controle das operações de venda.

##  Banco de dados

O projeto utiliza **Microsoft SQL Server** para armazenar e gerenciar as informações da aplicação.

A comunicação entre Python e o banco de dados é realizada utilizando a biblioteca PyODBC.

##  Como executar o projeto

### 1. Pré-requisitos

Antes de executar a aplicação, é necessário ter instalado:

- Python 3.
- Microsoft SQL Server.
- Git.
- Driver ODBC compatível com SQL Server.

### 2. Clone o repositório

```bash
git clone URL_DO_REPOSITORIO
```

### 3. Acesse a pasta do projeto

```bash
cd NOME_DA_PASTA
```

### 4. Instale as dependências

```bash
pip install flask pyodbc python-dotenv
```

### 5. Configure o banco de dados

Configure a conexão com o SQL Server de acordo com as configurações utilizadas pelo projeto.

### 6. Execute a aplicação

```bash
python app.py
```

Após iniciar o Flask, acesse o endereço local informado no terminal.

##  Conhecimentos praticados

- Desenvolvimento Backend com Python e Flask.
- Criação e organização de rotas.
- Integração entre Python e SQL Server.
- Operações de cadastro e gerenciamento de dados.
- Controle de estoque.
- Registro de vendas.
- Conexão com banco de dados utilizando PyODBC.
- Organização de aplicações web.

##  Melhorias futuras

- [ ] Aprimorar o gerenciamento de medicamentos.
- [ ] Implementar relatórios de vendas.
- [ ] Desenvolver indicadores de estoque.
- [ ] Melhorar a interface administrativa.
- [ ] Implementar testes automatizados.
- [ ] Aprimorar as validações e o tratamento de erros.

##  Autor

**Eduardo Costa Borges**

Estudante de Análise e Desenvolvimento de Sistemas, com foco em Desenvolvimento Backend.

- **GitHub:** [EduardoCosta71](https://github.com/EduardoCosta71)
- **LinkedIn:** [Eduardo Costa Borges](https://www.linkedin.com/in/eduardocostaborges/)

---

*Projeto desenvolvido para fins de aprendizado e prática de desenvolvimento Backend com Python, Flask e SQL Server.*
