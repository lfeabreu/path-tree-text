# path-tree-text

CLI em Python para gerar uma representação em texto da estrutura de diretórios, no estilo `tree`.

## ✨ Features

- 📁 Estrutura hierárquica com conectores (`├─`, `└─`)
- 🚫 Ignorar arquivos e pastas
- 📏 Limitar profundidade
- 📄 Exportar para arquivo `.txt`
- 🔍 Filtrar por extensões

---

## 📦 Instalação

Clone o repositório:

```bash
git clone https://github.com/SEU_USUARIO/path-tree-text.git
cd path-tree-text
```

---

## 🚀 Uso

```bash
python path-tree-text.py
```

### Argumentos

| Argumento      | Descrição                         |
| -------------- | --------------------------------- |
| `path`         | Caminho da pasta (default: atual) |
| `--ignore`     | Ignorar arquivos/pastas           |
| `--depth`      | Limitar profundidade              |
| `--output`     | Salvar em arquivo                 |
| `--extensions` | Filtrar extensões                 |

---

## 🧪 Exemplos

### Listar pasta atual

```bash
python path-tree-text.py
```

### Ignorar diretórios

```bash
python path-tree-text.py . --ignore .git __pycache__ .venv
```

### Limitar profundidade

```bash
python path-tree-text.py . --depth 3
```

### Filtrar extensões

```bash
python path-tree-text.py . --extensions py txt json
```

### Exportar para arquivo

```bash
python path-tree-text.py . --output estrutura.txt
```

### Uso completo

```bash
python path-tree-text.py . \
  --ignore .git __pycache__ .venv \
  --depth 4 \
  --extensions py txt json \
  --output estrutura.txt
```

---

## 📌 Exemplo de saída

```
pasta_raiz/
├─ src/
│  ├─ main.py
│  └─ utils.py
└─ README.md
```

---

## 🛠️ Tecnologias

* Python 3.10+
* pathlib
* argparse

---

## 📄 Licença

MIT