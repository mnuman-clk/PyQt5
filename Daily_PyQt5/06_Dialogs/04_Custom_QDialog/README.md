# Ders 17 — Özel QDialog

AI destekli özgün eğitim içeriği. Süre: 25 dakika. Gerçek donanım bağlantısı yoktur.

## Amaç
Birden fazla ayarı tek modal pencerede düzenlemek, OK ile uygulamak ve Cancel ile eski değerleri korumak.

## API
- QDialog(parent): sahip pencereye bağlı özel diyalog.
- QDialogButtonBox(buttons): standart düğmeler; Ok | Cancel iki bayrağı birleştirir.
- accepted/rejected: düğme rollerine göre yayılan sinyaller; accept()/reject() ile bağlanır.
- exec_(): modal diyalogun sonuç kodunu döndürür; QDialog.Accepted veya QDialog.Rejected.
- QFormLayout.addRow(label, widget): etiketli giriş alanı ekler.
- value(): spinbox sayısını döndürür.

## Çalıştırma
```bash
python lesson.py
python examples.py 1
python examples.py 2
python examples.py 3
```
Beklenen sonuç: ana pencere 5 V ve 10 örnek ile başlar. OK yeni değerleri uygular, Cancel ve Esc eski değerleri korur. Örnek 1 onay sonucunu, örnek 2 boş kanal adı doğrulamasını, örnek 3 ayarların yeniden kullanımını gösterir.

## Kaynaklar
- https://www.riverbankcomputing.com/static/Docs/PyQt5/
- https://doc.qt.io/archives/qt-5.15/qdialog.html
- https://www.qthub.com/static/doc/qt5/qtwidgets/qdialogbuttonbox.html
- https://docs.python.org/3/library/sys.html
- https://www.pythonguis.com/tutorials/pyqt-dialogs/

GUI ve otomatik sözdizimi testi yapılmadı.
