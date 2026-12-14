# 💌 Site de aniversário

## 1. Personalizar
- Abre `index.html` e edita só o bloco `CONFIG` no topo (nome, datas, legendas, momentos, razões, carta).
- Põe as fotos na pasta `fotos/` com os nomes `1.jpg`, `2.jpg`, … (ou muda os caminhos no CONFIG).
  Comprime-as antes (ex.: squoosh.app) para ficarem abaixo de ~500 KB cada.
- A música (`musica.mp3`) já está configurada e começa quando ela abre o envelope.

## 2. Publicar no GitHub Pages
```bash
git init && git add . && git commit -m "Para ti 💌"
git branch -M main
git remote add origin https://github.com/Chi-C4-Dev/kalo.git
git push -u origin main
```
No GitHub: **Settings → Pages → Source: Deploy from a branch → main / (root) → Save**.
Em 1–2 minutos fica em `https://chi-c4-dev.github.io/kalo/`.

> Dica: o repositório público fica visível para quem o procurar no teu perfil. O nome `kalo` já é discreto
> e não ponhas nada muito íntimo nas fotos/textos.

## 3. Gerar o QR code
```bash
pip install "qrcode[pil]"
python gerar_qr.py https://chi-c4-dev.github.io/kalo/
```
Imprime o `qrcode.png` com pelo menos **3 × 3 cm** e **testa com o telemóvel antes** de fechar o cartão.
