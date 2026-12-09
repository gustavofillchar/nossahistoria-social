# Arte dos posts do destravel

Scripts em Python (Pillow) que desenham as artes no padrão da marca.

- `kit.py`: peças reutilizáveis (foto com degradê, logo, etiqueta, títulos, cartões). Fonte Figtree em `fonts/` (licença OFL).
- Um script por post, com o nome do slug. Cada um grava os PNGs em `posts/<slug>/`.

Para rodar: `pip install pillow cairosvg`, depois `python3 arte/<slug>.py` a partir da raiz do repo.
As fotos vêm de `fotos/` (Action "Fotos do Unsplash").
