# Tema Forts

As TVs com o visual do fortssistemas.com.br: fundo azul-noite `#0B0E15`, o escudo da Forts à direita com brilho
dourado `#F5C518`, uma linha dourada acima do dock, dock de vidro fosco, botões só com ícone, relógio de 24 horas
com "Forts" na saudação e o relógio sobre o papel de parede depois de 5 minutos parado.

```bash
TV_HOST=<ip da tv> tools/theme.sh themes/forts      # aplica e reinicia a tela inicial
TV_HOST=<ip da tv> tools/theme.sh --reset           # volta ao padrão
```

Para redesenhar o papel de parede: `python3 -I themes/forts/make_wallpaper.py /caminho/forts-logo-circular.png`.

O `screenshot.jpg` é uma prévia simulada (desenhada no computador), não foto da TV.
