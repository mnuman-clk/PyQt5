# Ders 13 — Menü, araç ve durum çubukları

AI destekli özgün eğitim içeriği. Süre: 25 dakika. Amaç: aynı QAction nesnesini menü, araç çubuğu ve klavye kısayolunda kullanmak. PyQt5 / Qt 5; gerçek donanım bağlantısı yoktur.

| API | Açıklama |
|---|---|
| QAction(text, parent) | Komut adı ve sahibi |
| menuBar().addMenu(title) | Menü oluşturur, QMenu döndürür |
| addToolBar(title) | QToolBar oluşturur ve döndürür |
| addAction(action) | Mevcut komutu ilgili menü veya araç çubuğuna ekler |
| triggered(bool) | Komut tetiklendiğinde yayımlanır |
| setShortcut(sequence) | Klavye kısayolu |
| setStatusTip(text) | Durum açıklaması |
| statusBar().showMessage(text, timeout) | Mesaj; timeout milisaniye, 0 kalıcı |
| setCheckable(bool), toggled(bool) | Seçilebilir komut ve durum değişimi |

QAction bir düğme değildir; bir komutu temsil eder. Aynı nesne farklı arayüzlerde paylaşılabilir. Böylece iş mantığı tekrarlanmaz.

## Çalıştırma
Önce Daily_PyQt5 altında python -m pip install -r requirements.txt çalıştır. Sonra bu ders klasöründe:

```bash
python lesson.py
python examples.py 1
python examples.py 2
```

Beklenen: menü, araç çubuğu veya Ctrl+M ile örnek sayısı bir artar ve 5.00 V görünür; durum mesajı 2 saniye sonra silinir. Örnek 1 etiketi temizler; örnek 2 menü ve araç çubuğundaki seçili durumu eşzamanlı değiştirir.

Test: otomatik sözdizimi ve GUI testi yapılmadı. Yerel kontrol için python -m py_compile lesson.py examples.py kullan.

## Kaynaklar
- [Riverbank PyQt5](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt 5.15 ana pencere referansı (ayna)](https://www.qthub.com/static/doc/qt5/qtwidgets/mainwindow.html)
- [Télécom ParisTech, Qt ders notları, s.34 (C++ kavramsal kaynak)](https://perso.telecom-paristech.fr/elc/qt/Qt-en.pdf#page=34)
- [Python sys](https://docs.python.org/3/library/sys.html)
