import os, sys

os.environ["QT_QPA_PLATFORM"] = "offscreen"
from PySide6 import QtWidgets as w, QtCore as c
from zangman import App

app = w.QApplication([])
a = App()
ok = []


def click():
    box = next(x for x in app.topLevelWidgets() if x.windowTitle().startswith("ZangMan"))
    print(box.windowTitle(), flush=True)
    box.findChildren(w.QLineEdit)[0].setText(sys.argv[1])
    box.findChild(w.QSpinBox).setValue(86)
    box.findChildren(w.QComboBox)[0].setCurrentText("6/8")
    w.QMessageBox.question = lambda *args: w.QMessageBox.Yes
    next(
        b for b in box.findChildren(w.QPushButton) if b.text().startswith("Toets")
    ).click()

    def check():
        s = box.findChildren(w.QLabel)[-1].text()
        if s.startswith(("Klaar", "Fout")):
            print(s)
            ok.append(s.startswith("Klaar"))
            app.quit()
        else:
            c.QTimer.singleShot(100, check)

    check()


c.QTimer.singleShot(100, click)
c.QTimer.singleShot(30000, app.quit)
a.main([])
assert ok == [True]
