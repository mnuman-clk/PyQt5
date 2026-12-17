# Ders 04 – QCheckBox ve QRadioButton

17 Aralık 2026 · 25 dakika · AI destekli özgün örnekler.

QCheckBox bağımsız aç/kapat tercihleri, QRadioButton ise birbirini dışlayan seçenekler için kullanılır. Aynı parent içindeki radyo butonları varsayılan olarak tek seçimlidir; ayrı QButtonGroup nesneleriyle bağımsız gruplar kurulur.

| API | Görev |
|---|---|
| QCheckBox(text, parent) | Bağımsız seçim kutusu |
| QRadioButton(text, parent) | Tekli seçim butonu |
| isChecked() | bool seçim durumu |
| setChecked(bool) | Programdan seçim ayarlama |
| toggled(bool) | Seçim değiştiğinde sinyal |
| stateChanged(int) | Checkbox durumu: 0 boş, 1 kısmi, 2 seçili; kısmi durum için setTristate(True) gerekir |
| QButtonGroup(parent) | Görsel olmayan seçim grubu |
| addButton(button, id) | Butonu kimlikle gruba ekler |
| setExclusive(bool) | Tekli seçim kuralı |
| checkedId() | Seçili kimlik; yoksa -1 |

Kurulum: Daily_PyQt5 dizininde python -m pip install -r requirements.txt. Ders dizininde:

```bash
python lesson.py
python examples.py 1
python examples.py 2
python examples.py 3
```

Beklenen: temel panelde kayıt tercihi bağımsız, gerilim/akım seçimi tekli. Örnek 1 iki bağımsız kanal; örnek 2 DC/AC seçimi; örnek 3 iki bağımsız radyo grubu. Bunlar yalnızca arayüz simülasyonlarıdır. Sinyallerin ayrıntıları ileride ele alınacak. GUI ve Python sözdizimi testi bu yayımlamada yapılmadı.

## Kaynaklar
- https://www.riverbankcomputing.com/static/Docs/PyQt5/
- https://qthub.com/static/doc/qt5/qtwidgets/qcheckbox.html (Qt 5.15.1 dokümantasyon aynası)
- https://qthub.com/static/doc/qt5/qtwidgets/qradiobutton.html
- https://qthub.com/static/doc/qt5/qtwidgets/qbuttongroup.html
- https://docs.python.org/3/library/sys.html
- https://dosen.upi-yai.ac.id/v5/dokumen/materi/050056/212_20251217085919_Pert%2013%20LayOut%20PYQT5.pdf#page=5 (üniversite sitesindeki ek okuma)
