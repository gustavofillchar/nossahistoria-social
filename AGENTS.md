# Projeto de estudos

Repositório de experimentos com automações em Python e GitHub Actions. Nada roda por agendamento: tudo é disparado manualmente ou por push.

## Scripts
- `scripts/ig_publish.py`: envia mídias para uma API externa a partir de `posts/`. Roda pela Action "Publicar".
  Entrada: `posts/<slug>.json` (`caption`, `alt`, `thumb_offset` em ms) e as mídias em `posts/<slug>/` (`<slug>-NN.png` ou `<slug>.mp4`).
  Para disparar: `posts/gatilho.json` = `{"slug": "<slug>", "dry_run": false}` e push. O registro fica em `posts/publicados.json`.
  Só rodar com pedido explícito. Acompanhar com `gh run list/view`.
- `scripts/gerar_voz.py`: gera áudios de fala a partir de `voz/<slug>.json`. Roda pela Action "Gerar voz". Só usar quando pedido.
- Action "Fotos do Unsplash": baixa imagens listadas em `fotos/pedidos.json` para `fotos/`. Limite de 50 requisições/hora:
  reaproveitar o que já existe em `fotos/` e pedir poucas por vez.

## Regras
- Não usar conteúdo com direitos autorais (letras de música, trechos de obras, marcas, personagens ou interfaces de terceiros).
