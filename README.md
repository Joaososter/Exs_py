# Tratamento de Exceções em Python 

Este repositório contém anotações e exemplos práticos sobre como lidar com erros (**exceções**) em Python. O objetivo é ter um material de consulta rápido e fácil de entender para me ajudar nos estudos.

---

## 🚦 O que são Exceções?

Em Python, uma exceção é um **evento anômalo que ocorre durante a execução do programa** e que afeta o seu comportamento normal. O **tratamento de exceções** é o "plano B" que preparamos para que o programa saiba o que fazer quando algo der errado.

* **Propósito:** O principal objetivo é separar o código que detecta e lida com o erro da lógica principal do programa, tornando o código mais claro e fácil de manter.
* **Analogia:** É como o carro que para por falta de gasolina; a execução é interrompida, e você precisa lidar com a situação para continuar a "viagem".

---

## 🛠️ A Estrutura do Tratamento: `try`, `except`, `else` e `finally`

A estrutura de controle **`try / except`** em Python permite capturar e tratar exceções de forma clara e concisa.

| Bloco | Propósito | Regra de Execução |
| :--- | :--- | :--- |
| **`try`** | Onde se coloca o código que **pode lançar uma exceção**. | O programa tenta executar este bloco normalmente. |
| **`except`** | Contém o código para **tratar a exceção lançada**. | Executa **apenas** se uma exceção for lançada no `try`. |
| **`else`** | Contém o código que depende da execução bem-sucedida. | Executa **apenas** se **nenhuma exceção** for lançada no `try`. |
| **`finally`** | Usado para **garantir que um trecho de código será executado**. | Executa **sempre**, independentemente de uma exceção ter sido lançada ou não. |

---

## 🔍 Tipos Comuns de Erros (Tipos de Exceção)

O **`Exception Type`** é uma informação específica sobre a natureza do erro que ocorreu, permitindo que você trate erros específicos de uma maneira específica.

| Nome do Erro | Descrição | Exemplo |
| :--- | :--- | :--- |
| **`Exception`** | A classe base para **todas** as exceções em Python. | Usada genericamente para capturar **qualquer** erro (desencorajado). |
| **`ValueError`** | Gerado quando uma função recebe um argumento com um **tipo válido, mas valor inapropriado**. | Tentar `int("abc")`. |
| **`ZeroDivisionError`** | Gerado quando você tenta dividir por zero. | Tentar calcular $5 / 0$. |
| **`TypeError`** | Gerado ao tentar executar uma operação em um objeto de um **tipo inapropriado**. | Tentar adicionar uma string e um número. |
| **`IndexError`** | Gerado ao tentar acessar um índice de uma lista ou outra estrutura de dados que **não existe**. | Acessar o $10^{\circ}$ item de uma lista com 9 elementos. |
| **`KeyError`** | Gerado ao tentar acessar uma chave que **não existe** em um dicionário. | `dicionario["chave-inexistente"]`. |

---

## 📣 Lançando e Propagando Erros com `raise`

O comando **`raise`** é a forma de forçar a ocorrência de uma exceção, permitindo que o programador controle o fluxo do programa em caso de erros.

* **Lançar com Mensagem:** Você pode usar `raise` para personalizar a mensagem de erro, fornecendo mais informações sobre o problema.
    * *Exemplo:* `raise ValueError("Idade não pode ser menor que 0")`.
* **Propagar:** O `raise` permite que você processe uma exceção (ex: registrar o erro) e, em seguida, **a lance novamente** (`raise` sem argumentos) para ser tratada em outro lugar no código.

---

## 🧑‍💻 Exceções Personalizadas

Quando uma situação de erro não é comum (ex: idade superior a 125 anos), você pode criar sua própria exceção.

1.  **Classe Base:** Sua nova exceção deve herdar da classe base **`Exception`**.
2.  **Mensagem Personalizada:** É comum sobrepor o método especial **`__str__`** na nova classe para fornecer uma mensagem mais informativa e específica para o erro.

```python
class IdadeMaximaExcedida(Exception):
    # Ao ser lançada, esta é a mensagem que será exibida:
    def __str__(self):
        return "A idade não pode ser superior a 125 anos."

# Exemplo de uso no código:
# if idade > 125:
#     raise IdadeMaximaExcedida
