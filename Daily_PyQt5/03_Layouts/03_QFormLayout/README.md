# Ders 09 — QFormLayout

AI destekli özgün eğitim içeriği. Hedef: 25 dakikada etiket ve giriş alanlarını eşleştirmek, dar pencerelerde satır davranışını yönetmek ve cihaz ayarlarını okumak. Donanım bağlantısı yoktur.

| API | Parametre ve görev |
|---|---|
| QFormLayout(parent) | Verilen QWidget üzerinde ana form yerleşimini kurar. |
| addRow(text, field) | Etiketi otomatik oluşturur ve giriş alanıyla eşleştirir. |
| addRow(widget) | İki sütunu kaplayan tek eleman ekler. |
| addRow(text, layout) | Bir etiketin karşısına alt yerleşim ekler. |
| insertRow(row, text, field) | Sıfır tabanlı konuma satır ekler. |
| rowCount() | Formdaki satır sayısını döndürür. |
| setRowWrapPolicy(policy) | WrapLongRows dar alanda uzun satırları böler; WrapAllRows her etiketi alanın üstüne taşır. |
| setFieldGrowthPolicy(policy) | AllNonFixedFieldsGrow büyümeye izin veren alanları genişletir. |
| setLabelAlignment(alignment) | Qt.AlignRight gibi hizalama bayraklarını kullanır. |

QGridLayout genel amaçlıdır; QFormLayout etiket–alan çiftleri için koordinat yazma ihtiyacını kaldırır. addRow metnindeki & karakteri klavye kısayolu tanımlayabilir.

## Çalıştırma
Daily_PyQt5 içinde python -m pip install -r requirements.txt; ardından ders klasöründe:
```bash
python lesson.py
python examples.py 1
python examples.py 2
python examples.py 3
```
Temel uygulama cihaz adı ve örnekleme frekansını ekrana özetler. Örnek 1 satır ekleme, örnek 2 satır sarma ve hizalama, örnek 3 simüle edilmiş güç hesabı gösterir. Pencereyi daraltıp genişlet. Python sözdizimi ve GUI çalıştırma testi yapılmadı.

## Kaynaklar
- [Qt 5.15 QFormLayout referans aynası](https://www.qthub.com/static/doc/qt5/qtwidgets/qformlayout.html)
- [Riverbank PyQt5](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Python sys](https://docs.python.org/3/library/sys.html)
- [Florida State University Qt ders notu — genel layout ek okuması](https://www.cs.fsu.edu/~jayarama/python2sp22/Slides/Qt.pdf)
