````markdown
# 🛒 Sistema de Carrinho de Compras em Python

Este projeto é um sistema de mercado simples desenvolvido em Python no terminal.

O programa permite:

- Adicionar produtos ao carrinho
- Remover produtos do carrinho
- Visualizar produtos
- Finalizar compras
- Validar entradas do usuário
- Calcular o valor total automaticamente

---

# 📌 Funcionalidades

## ➕ Adicionar Produtos

O usuário pode:

- Visualizar o catálogo
- Escolher produtos
- Definir quantidades
- Adicionar mais unidades de um produto já existente no carrinho

---

## ➖ Remover Produtos

O sistema permite:

- Remover quantidades específicas
- Excluir totalmente um produto do carrinho
- Validar se o produto realmente existe no carrinho

---

## 🧾 Finalizar Compra

Ao finalizar:

- O sistema mostra os produtos do carrinho
- Calcula o valor total automaticamente
- Reinicia o carrinho para uma nova compra

---

## ✅ Tratamento de Erros

O programa possui validações para evitar falhas:

- Valores inválidos
- Letras no lugar de números
- Quantidades menores ou iguais a zero
- Produtos inexistentes

---

# 🧠 Conceitos Utilizados

Este projeto utiliza:

- Dicionários (`dict`)
- Estruturas de repetição (`while`)
- Estruturas condicionais (`if`, `match case`)
- Tratamento de exceções (`try/except`)
- Manipulação de dados
- Lógica de programação

---

# 📁 Estrutura do Código

## 📦 Catálogo de Produtos

```python
catalogo_produtos = {
    "leite": 4.50,
    "pão": 5.00,
    "arroz": 10.00,
    "café": 90.00
}
````

---

## 🛒 Carrinho

O carrinho armazena:

* Nome do produto
* Quantidade
* Valor unitário

Exemplo:

```python
carrinho = {
    "leite": {
        "quant": 2,
        "valor": 4.50
    }
}
```

---

# ▶️ Como Executar

## 1️⃣ Instale o Python

Baixe o Python em:

[Python Oficial](https://www.python.org?utm_source=chatgpt.com)

---

## 2️⃣ Execute o arquivo

```bash
python main.py
```

---

# 💻 Exemplo de Uso

## Menu Inicial

```text
1-Adicionar produtos ao carrinho
2-Remover produtos do carrinho
3-Finalizar compra
```

---

## Adicionando Produto

```text
Produto: leite
Quantidade: 2
```

---

## Finalizando Compra

```text
leite {'quant': 2, 'valor': 4.5}

Total:
9.0
```

---

# 🚀 Possíveis Melhorias

* Sistema de estoque
* Cadastro de produtos
* Interface gráfica
* Banco de dados
* Sistema de login
* Cupom de desconto
* Salvar compras em arquivo
* Geração de nota fiscal

---

# 📚 Objetivo do Projeto

Este projeto foi desenvolvido para praticar:

* Estruturas de dados
* Manipulação de dicionários
* Loops
* Validação de entrada
* Organização lógica
* Simulação de sistemas reais

---

# 👨‍💻 Autor

Projeto desenvolvido para estudo de lógica de programação em Python.

```

Baseado no código enviado pelo usuário. :contentReference[oaicite:1]{index=1}
```
