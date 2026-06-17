# Word Chain / 单词接龙

A bilingual console word-chain game written with the Python standard library.

一个使用 Python 标准库编写的双语控制台单词接龙小游戏。

## Features / 功能

- Build a chain where each word starts with the last letter of the previous word.
- Built-in word banks for easy, normal, and hard modes.
- No repeated words.
- Hint command suggests possible next words.
- Bilingual UI: English and Chinese.
- Persistent JSON settings and top scores.
- Optional terminal bell sound with adjustable volume.
- Automated tests for core logic, persistence modules, sound, and menu gameplay.

## Requirements / 环境要求

- Python 3.9+
- No third-party dependencies.

## Run / 启动

```bash
python3 game.py
```

## Test / 测试

```bash
python3 -m py_compile game.py word_chain.py i18n.py settings.py score.py sound.py
python3 tests/run_tests.py
```

## How to Play / 玩法

1. Choose Play from the main menu.
2. Read the starting word.
3. Enter a valid word that starts with the previous word's last letter.
4. Do not repeat words.
5. Type `hint` for possible words.
6. Type `done` to finish early or `q` to quit.

## Difficulty / 难度

| Difficulty | Rounds | Score bonus |
| --- | ---: | ---: |
| easy | 6 | 1x |
| normal | 8 | 2x |
| hard | 10 | 3x |

## Files / 文件

- `game.py` — console UI and menus.
- `word_chain.py` — core validation, hints, scoring, and rating logic.
- `i18n.py` — bilingual strings.
- `settings.py` — JSON settings persistence.
- `score.py` — JSON score persistence.
- `sound.py` — terminal bell sound helper.
- `tests/` — automated unit tests.
