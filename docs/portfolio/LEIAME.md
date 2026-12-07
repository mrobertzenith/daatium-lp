# Portfólio de palestras (palestras.pdf)

Fonte: `build.py`. Depoimentos, logos de clientes e símbolo são lidos de `index.html`.

Na raiz do repositório:

```bash
python3 docs/portfolio/build.py
```

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu --no-pdf-header-footer --virtual-time-budget=15000 --print-to-pdf=palestras.pdf "file://$PWD/docs/portfolio/palestras.html"
```
