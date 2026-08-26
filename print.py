import sys
from PyQt6.QtWidgets import QApplication
from ui import BarcodeApp

def main():
    app = QApplication(sys.argv)
    
    # Global styling if needed
    font = app.font()
    font.setFamily("Verdana")
    font.setPointSize(10)
    app.setFont(font)

    window = BarcodeApp()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
