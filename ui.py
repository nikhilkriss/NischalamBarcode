from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QLabel, QComboBox, QSpinBox, QPushButton, QFrame, QMessageBox, QCompleter
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from data_manager import DataManager
from printer_interface import get_printer
import datetime

from styles import get_modern_theme

class BarcodeApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Nischalam Barcode Printer")
        self.resize(550, 450)
        self.setStyleSheet(get_modern_theme())
        
        # Init logic
        try:
            self.data_manager = DataManager()
            self.items = self.data_manager.get_all_items()
            self.printer = get_printer()
        except Exception as e:
            QMessageBox.critical(self, "Initialization Error", str(e))
            self.close()
            return

        self.selected_item = None
        self.setup_ui()

    def setup_ui(self):
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout(main_widget)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(25, 25, 25, 25)

        # Header
        header = QLabel("Nischalam Barcode Printing")
        header.setObjectName("Header")
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(header)

        # 1. Product Selection
        select_frame = QFrame()
        select_layout = QVBoxLayout(select_frame)
        
        lbl_select = QLabel("Select Product:")
        lbl_select.setObjectName("DetailLabel")
        
        self.combo_products = QComboBox()
        self.combo_products.setEditable(True)
        self.combo_products.setInsertPolicy(QComboBox.InsertPolicy.NoInsert)
        self.combo_products.setPlaceholderText("Start typing to search...")
        
        # Enable substring matching
        self.combo_products.addItem("-- Select Product --")
        self.combo_products.addItems(self.data_manager.get_labels())
        
        completer = QCompleter(self.data_manager.get_labels())
        completer.setFilterMode(Qt.MatchFlag.MatchContains)
        completer.setCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        self.combo_products.setCompleter(completer)
        
        # Filtering logic
        self.combo_products.currentTextChanged.connect(self.on_product_selected)
        
        select_layout.addWidget(lbl_select)
        select_layout.addWidget(self.combo_products)
        main_layout.addWidget(select_frame)

        # 2. Details and Settings Area
        details_frame = QFrame()
        details_layout = QVBoxLayout(details_frame)
        details_layout.setSpacing(10)
        
        # Helper to create styled rows
        def create_detail_row(label_text):
            row = QHBoxLayout()
            lbl = QLabel(label_text)
            lbl.setObjectName("DetailLabel")
            val = QLabel("-")
            val.setObjectName("DetailValue")
            row.addWidget(lbl)
            row.addStretch()
            row.addWidget(val)
            return row, val

        # Code Row
        row_code, self.lbl_code = create_detail_row("Reference Code:")
        details_layout.addLayout(row_code)
        
        # MRP Row
        row_mrp, self.lbl_mrp = create_detail_row("MRP:")
        details_layout.addLayout(row_mrp)
        
        # Expiry Row
        row_exp, self.lbl_expiry = create_detail_row("Expiry Date:")
        details_layout.addLayout(row_exp)
        
        main_layout.addWidget(details_frame)
        
        # Quantity Area
        qty_frame = QFrame()
        qty_layout = QHBoxLayout(qty_frame)
        
        lbl_qty = QLabel("Labels to Print:")
        lbl_qty.setObjectName("DetailValue") # Make it bold/white
        
        # Custom Quantity Control ([-] [Value] [+])
        self.qty_value = 2
        
        btn_minus = QPushButton("-")
        btn_minus.setFixedSize(40, 40)
        btn_minus.clicked.connect(self.decrement_qty)
        btn_minus.setStyleSheet("font-size: 20px; font-weight: bold; background-color: #444; border: 1px solid #555;")
        
        self.qty_spin = QSpinBox()
        self.qty_spin.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.qty_spin.setButtonSymbols(QSpinBox.ButtonSymbols.NoButtons)
        self.qty_spin.setRange(1, 1000)
        self.qty_spin.setValue(self.qty_value)
        self.qty_spin.setFixedWidth(60)
        self.qty_spin.setStyleSheet("font-size: 18px; font-weight: bold; border: 1px solid #555; border-radius: 4px; background-color: #333; color: white;")
        self.qty_spin.valueChanged.connect(self.on_qty_changed)
        
        btn_plus = QPushButton("+")
        btn_plus.setFixedSize(40, 40)
        btn_plus.clicked.connect(self.increment_qty)
        btn_plus.setStyleSheet("font-size: 20px; font-weight: bold; background-color: #444; border: 1px solid #555;")
        
        qty_layout.addWidget(lbl_qty)
        qty_layout.addStretch()
        qty_layout.addWidget(btn_minus)
        qty_layout.addWidget(self.qty_spin)
        qty_layout.addWidget(btn_plus)
        main_layout.addWidget(qty_frame)

        # 3. Actions
        self.btn_print = QPushButton("PRINT LABELS")
        self.btn_print.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_print.setMinimumHeight(55)
        self.btn_print.clicked.connect(self.on_print_clicked)
        self.btn_print.setEnabled(False)
        
        main_layout.addWidget(self.btn_print)
        
        # Status Bar (styled via general QMainWindow/QLabel styles)
        self.status_label = QLabel("Ready")
        self.status_label.setStyleSheet("color: #888; margin-left: 10px;")
        self.statusBar().addWidget(self.status_label)

    def on_product_selected(self, text):
        if not text or text == "-- Select Product --":
            self.selected_item = None
            self.lbl_code.setText("Code: -")
            self.lbl_mrp.setText("MRP: -")
            self.lbl_expiry.setText("Expiry Logic: -")
            self.btn_print.setEnabled(False)
            return

        item = self.data_manager.get_item_by_label(text)
        if item:
            self.selected_item = item
            self.lbl_code.setText(f"Code: {item.get('Code', 'N/A')}")
            self.lbl_mrp.setText(f"MRP: {item.get('MRP', 'N/A')}")
            self.lbl_expiry.setText(f"Expiry: {item.get('Expiry', 'N/A')}")
            self.btn_print.setEnabled(True)
        else:
            self.selected_item = None
            self.btn_print.setEnabled(False)

    def on_qty_changed(self, val):
        self.qty_value = val

    def increment_qty(self):
        self.qty_spin.setValue(self.qty_spin.value() + 1)

    def decrement_qty(self):
        self.qty_spin.setValue(self.qty_spin.value() - 1)

    def on_print_clicked(self):
        if not self.selected_item:
            return

        total_copies = self.qty_value
        
        mfd_date_obj = datetime.date.today()
        mfd_date = mfd_date_obj.strftime("%d-%b-%Y")
        batch_no = f"NIS{mfd_date_obj.strftime('%d%m%y')}"
        
        exp_date = self.data_manager.compute_expiry(self.selected_item['Expiry'])
        cost_per_unit = self.data_manager.compute_cost_per_unit(
            self.selected_item['Label'], self.selected_item['MRP']
        )
        
        extra_data = {
            'mfd_date': mfd_date,
            'exp_date': exp_date,
            'cost_per_unit': cost_per_unit,
            'batch_no': batch_no
        }
        
        # Hardware logic: The printer setup (2 columns) means 1 "page" prints 2 labels.
        # If user wants N labels, we need to send ceil(N/2) as the command copy number.
        # The original code did: num_copies//2 + (1 if odd else 0)
        printer_copies = total_copies // 2 + (1 if total_copies % 2 != 0 else 0)
        
        confirm = QMessageBox.question(
            self, "Confirm Print", 
            f"Printing {total_copies} labels for:\n{self.selected_item['Label']}\n\n"
            f"(Printer will dispense {printer_copies} rows)",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if confirm == QMessageBox.StandardButton.Yes:
            self.printer.print_item(self.selected_item, printer_copies, extra_data)
            self.status_label.setText(f"Sent {printer_copies} pages to printer.")
            QMessageBox.information(self, "Success", "Print command sent!")
