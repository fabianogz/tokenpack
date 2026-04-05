# 🚀 TokenPack

Transforme qualquer projeto em um único contexto otimizado para IA.

O **TokenPack** percorre diretórios, limpa código, remove comentários e gera arquivos estruturados em **Markdown** e **JSON**, reduzindo drasticamente o uso de tokens em modelos de IA.

---

## 🧠 Problema

Projetos grandes possuem:

* Muito código espalhado
* Comentários desnecessários
* Arquivos inúteis (cache, build, etc.)

Isso gera:

* Alto consumo de tokens
* Custos maiores com IA
* Contexto ineficiente

---

## ⚡ Solução

O TokenPack:

* 🔍 Varre todo o projeto
* 🧹 Remove comentários automaticamente
* ✂️ Remove linhas vazias
* 🚫 Ignora arquivos irrelevantes
* 📦 Junta tudo em arquivos otimizados
* 🧠 Exporta JSON estruturado para IA

---

## 📦 Funcionalidades

* CLI interativo (via terminal)
* Suporte a múltiplas linguagens:

  * Python, JS, TS, HTML, CSS, JSON, Markdown
* Remoção automática de comentários:

  * `#`, `//`, `/* */`, `<!-- -->`
* Detecção de arquivos binários
* Divisão automática de arquivos grandes
* Exportação em:

  * `.md` (para leitura humana)
  * `.json` (para IA / embeddings)
* Ignora pastas pesadas:

  * `node_modules`, `.git`, `build`, etc.

---

## 🖥️ Como usar

### 1. Clone o projeto

```bash
git clone https://github.com/fabianogz/tokenpack.git
cd tokenpack
```

---

### 2. Execute

```bash
python tokenpack.py
```

---

### 3. Escolha uma opção

```text
1 - Usar pasta atual
2 - Escolher outra pasta
```

---

### 4. Resultado

Serão gerados:

```
contexto_1.md
contexto_2.md (se necessário)
contexto.json
```

---

## 🧠 Casos de uso

* Alimentar modelos de IA (GPT, Claude, etc.)
* Criar sistemas de RAG (Retrieval-Augmented Generation)
* Análise de código em larga escala
* Documentação automática
* Debug inteligente com IA

---

## ⚙️ Configuração

Você pode ajustar no código:

```python
TAMANHO_MAX_ARQUIVO = 200_000
TAMANHO_MAX_OUTPUT = 2_000_000
```

Ignorar pastas:

```python
IGNORAR_PASTAS = ["node_modules", ".git", "dist"]
```

---

## ⚠️ Limitações

* Remoção de comentários via regex (não é AST)
* Pode remover conteúdo em casos extremos (ex: `//` dentro de string)
* Não substitui parsers completos de linguagem

---

## 🔥 Roadmap

* [ ] Parser real (AST)
* [ ] Contagem real de tokens (GPT)
* [ ] CLI avançado com argumentos (`argparse`)
* [ ] Integração direta com APIs de IA
* [ ] Interface web

---

## 🤝 Contribuição

Pull requests são bem-vindos.
Se tiver ideias, abra uma issue.

---

## 👨‍💻 Autor

Fabiano
[https://github.com/fabianogz](https://github.com/fabianogz)
