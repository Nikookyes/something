# Projekt: Minecraft v Pythonu (pygame)

Tento projekt je jednoduchá ukázka hry inspirované Minecraftem, vytvořená v Pythonu pomocí knihovny pygame.

## Instalace

1. Vytvořte virtuální prostředí (doporučeno):
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Nainstalujte závislosti:
   ```bash
   pip install -r requirements.txt
   ```

## Spuštění

Spusťte hlavní skript:
```bash
python main.py
```

## Požadavky

## Autor
ron
## Herní režimy

Tato aplikace obsahuje dva režimy:

- **human** – ovládání pomocí klávesnice (šipky nebo WASD)
- **auto** – automatické hraní (autoplayer/AI)

Při spuštění skriptu `snake.py` budete vyzváni k volbě režimu:

```bash
python snake.py
```

Po spuštění zadejte `human` pro ruční ovládání nebo `auto` pro autoplayer.

### Ovládání
- Šipky nebo klávesy W/A/S/D pro pohyb hada
