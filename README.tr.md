# Şifre Üretici

[English](README.md)

Rastgele şifre üreten küçük bir masaüstü penceresi. İnternetsiz çalışır, Python dışında bir şey istemez.

![Pencere](docs/window.png)

## Kullanım

Python 3.9 ya da üstü gerekir.

```bash
git clone https://github.com/tayronuk/password-generator-gui.git
cd password-generator-gui
python main.py
```

Linux'ta önce Tkinter kurman gerekebilir: `sudo apt install python3-tk`.

## Nasıl çalışıyor

- Şifreler, bu iş için yapılmış olan Python `secrets` modülünden gelir.
- İşaretlediğin her gruptan (A-Z, 0-9, semboller) en az bir karakter bulunur.
- Güç, uzunluktan ve olası karakter sayısından hesaplanır, tahmin edilmez.
- Kopyaladıktan 30 saniye sonra şifre hâlâ panodaysa silinir. Windows pano geçmişi (Win+V) kendi kopyasını tutar, senin için önemliyse onu kapat.
- Hiçbir şey kaydedilmez. Şifreyi bir şifre yöneticisine koy.

## Lisans

MIT
