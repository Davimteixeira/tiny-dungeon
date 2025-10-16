
````markdown
# 🧙‍♂️ Tiny Dungeon (Pygame Zero)

Um mini jogo **Roguelike em visão superior**, desenvolvido em **Python** com **Pygame Zero**, respeitando as regras do desafio:  
somente os módulos **`math`**, **`random`** e **`Rect`** foram utilizados além da engine.

---

## 🕹️ Conceito do jogo

Em **Tiny Dungeon**, você controla um pequeno herói que explora um calabouço cheio de slimes!  
Cada inimigo patrulha seu próprio território, e uma colisão com eles resulta em **Game Over**.  
O objetivo é **sobreviver** e **navegar pelo mapa** com cuidado e precisão.

Este projeto foi criado para demonstrar:
- O uso de **sprites animados** com `Actor`
- O controle de **movimento suave** entre células (tiles)
- A troca de **estados de jogo** (`menu`, `playing`, `gameover`)
- A implementação de **sons e música de fundo**
- A movimentação e colisão de **inimigos inteligentes**

---

## ⚙️ Tecnologias e recursos

| Categoria | Tecnologia |
|------------|-------------|
| Engine 2D  | **Pygame Zero** |
| Linguagem  | **Python 3.10+** |
| Lógica e movimentação | `math`, `random` |
| Colisão | `Rect` (do módulo `pygame`) |
| Áudio | `pgzero.music` e `pgzero.sounds` |

---

## 🚀 Instalação e execução

### 1️⃣ Preparar o ambiente

Clone o projeto ou extraia o arquivo `.zip` para uma pasta local:

```bash
cd tiny-dungeon
````

Crie e ative um ambiente virtual (recomendado):

```bash
python -m venv venv
venv\Scripts\activate  # Windows
# ou
source venv/bin/activate  # Linux/macOS
```

### 2️⃣ Instalar as dependências

```bash
pip install -r requirements.txt
```

Conteúdo do `requirements.txt`:

```
pgzero==1.2.1
```

### 3️⃣ Rodar o jogo

```bash
pgzrun main.py
```

> ⚠️ Execute o comando dentro da pasta onde estão as pastas `images/`, `sounds/` e `music/`.

---

## 🎮 Controles

| Ação                | Tecla                   |
| ------------------- | ----------------------- |
| Mover para cima     | ⬆️ ou **W**             |
| Mover para baixo    | ⬇️ ou **S**             |
| Mover para esquerda | ⬅️ ou **A**             |
| Mover para direita  | ➡️ ou **D**             |
| Iniciar o jogo      | **ENTER** ou **ESPAÇO** |
| Voltar ao menu      | **ESC**                 |

💡 **Dica:** Mantenha distância dos slimes! Eles se movimentam aleatoriamente, mas dentro de áreas delimitadas.

---

## 🗂️ Estrutura do projeto

```
tiny-dungeon/
│
├── main.py               # Código principal
├── requirements.txt      # Dependências
├── README.md             # Documentação do projeto
│
├── images/               # Sprites e animações
│   ├── hero_idle_0.png
│   ├── hero_move_1.png
│   ├── slime_move_0.png
│   ├── floor.png
│   └── wall.png
│
├── sounds/               # Efeitos sonoros
│   ├── step.wav
│   ├── hit.wav
│
└── music/                # Trilha sonora
    └── bgm.wav
```

---

## 🔊 Solução de problemas

| Problema                     | Solução                                                                            |
| ---------------------------- | ---------------------------------------------------------------------------------- |
| `No music found like 'bgm'`  | Verifique se há um arquivo `bgm.wav` ou `bgm.mp3` dentro da pasta `music/`.        |
| Sons ou imagens não aparecem | Confira se os nomes dos arquivos correspondem exatamente aos usados no código.     |
| Som da música cortando       | Prefira o formato `.ogg` convertido com **libvorbis** para melhor compatibilidade. |
| Pygame Zero não encontrado   | Reinstale com `pip install pgzero` e execute novamente.                            |

---

## 👩‍💻 Autor

**Desenvolvido por:**  Davi Magalhães Teixeira
**Finalidade:** Projeto de demonstração técnica para avaliação de tutoria Python (2025).
**Foco:** Clareza de código, simplicidade e aderência às boas práticas (PEP8).

---

## 🧡 Créditos

* Engine: [Pygame Zero](https://github.com/lordmauve/pgzero)
* Sons e sprites: criados ou adaptados a partir de recursos públicos (Kenney.nl / OpenGameArt).
* Todo o código foi desenvolvido de forma original e independente.

---

🎯 **Tiny Dungeon** — Um pequeno grande passo para dominar jogos em Python!

```
```
