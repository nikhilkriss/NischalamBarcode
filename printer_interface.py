import ctypes
import datetime
import sys
import platform
from abc import ABC, abstractmethod
from config import *

class PrinterInterface(ABC):
    @abstractmethod
    def print_item(self, item, num_copies, extra_data=None):
        pass

class MockPrinter(PrinterInterface):
    def print_item(self, item, num_copies, extra_data=None):
        print(f"--- MOCK PRINTING START ---")
        print(f"Printer: {PRINTER_NAME}")
        print(f"Settings: Size {LABEL_WIDTH_MM}x{LABEL_HEIGHT_MM}mm, Speed {PRINT_SPEED}")
        
        # Calculate derived data for display
        mrp_line = f"MRP: Rs. {item['MRP']}/- {extra_data.get('cost_per_unit', '')}"
        mfd_date = f"Mfd. Date : {extra_data.get('mfd_date', '')}"
        exp_date = f"Exp. Date : {extra_data.get('exp_date', '')}"
        
        for i in range(1, num_copies + 1):
             print(f"Printing Row #{i} (containing 2 labels)")
             print(f"  [LEFT LABEL & RIGHT LABEL]")
             print(f"  [{LABEL_TITLE}]")
             print(f"  [{LABEL_ADDR_LN1}]")
             print(f"  [{LABEL_FSSAI}]")
             print(f"  [{item['Label']}]")
             print(f"  [BARCODE: {item['Code']}]")
             print(f"  [MRP: Rs. {item['MRP']}/- (Incl. of all Taxes)]")
             print(f"  [USP: {extra_data.get('cost_per_unit', '')}    Batch No: {extra_data.get('batch_no', '')}]")
             print(f"  [{mfd_date}]")
             print(f"  [{exp_date}]")
             print(f"  [{LABEL_CUSTOMER_CARE}]")
             print(f"  [{LABEL_WEBSITE}]")
             print("-" * 30)
             
        print(f"--- MOCK PRINTING END ---")

class WindowsPrinter(PrinterInterface):
    def print_item(self, item, num_copies, extra_data=None):
        try:
            tsc_lib = ctypes.WinDLL(DLL_PATH)
        except OSError:
            print("Error: Could not load TSCLIB.dll. Make sure it is in the same directory.")
            return

        tsc_lib.openportW(PRINTER_NAME)
        
        # Setup
        tsc_lib.sendcommandW(f"SIZE {LABEL_WIDTH_MM} mm, {LABEL_HEIGHT_MM} mm")
        tsc_lib.sendcommandW("GAP 1 mm, 0 mm")
        tsc_lib.sendcommandW(f"SPEED {PRINT_SPEED}")
        tsc_lib.sendcommandW("DIRECTION 1")
        tsc_lib.sendcommandW("CLS")
        
        # Pre-compute strings
        cost_unit = extra_data.get('cost_per_unit', '')
        mfd_date_str = extra_data.get('mfd_date', '')
        exp_date_str = extra_data.get('exp_date', '')
        batch_no_str = extra_data.get('batch_no', '')

        def _draw_label(start_x_val):
            start_x = str(start_x_val)
            tsc_lib.windowsfontW(start_x, "40", "25", "0", "2", "0", FONT_TYPE, LABEL_TITLE)
            tsc_lib.windowsfontW(start_x, "70", "20", "0", "0", "0", FONT_TYPE, LABEL_ADDR_LN1)
            tsc_lib.windowsfontW(start_x, "95", "20", "0", "0", "0", FONT_TYPE, LABEL_FSSAI)
            tsc_lib.windowsfontW(start_x, "120", "25", "0", "2", "0", FONT_TYPE, item["Label"])
            
            # Barcode
            tsc_lib.barcodeW(start_x, "150", "128", "70", "2", "0", "2", "2", str(item["Code"]))
            
            tsc_lib.windowsfontW(start_x, "250", "25", "0", "2", "0", FONT_TYPE, 
                                 f"MRP: Rs. {item['MRP']}/- (Incl. of all Taxes)")
            tsc_lib.windowsfontW(start_x, "280", "20", "0", "2", "0", FONT_TYPE, 
                                 f"USP: {cost_unit}    Batch No: {batch_no_str}")
            tsc_lib.windowsfontW(start_x, "305", "20", "0", "2", "0", FONT_TYPE, 
                                 f"Mfd. Date : {mfd_date_str}")
            tsc_lib.windowsfontW(start_x, "330", "20", "0", "2", "0", FONT_TYPE, 
                                 f"Exp. Date : {exp_date_str}")
            tsc_lib.windowsfontW(start_x, "355", "20", "0", "2", "0", FONT_TYPE, 
                                 LABEL_CUSTOMER_CARE)
            tsc_lib.windowsfontW(start_x, "380", "20", "0", "2", "0", FONT_TYPE, 
                                 LABEL_WEBSITE)

        # Draw two labels per row (based on original logic) 
        # Note: Original code calls _print_label logic twice for X positions. 
        # Need to verify if 'num_copies' in printlabelW handles duplicates or strict copies.
        # Original: tsc_lib.printlabelW("1", str(num_copies))
        # And it drew two labels in drawing phase? 
        # Re-reading original:
        # _print_label(LABEL_START_X_POINTS)
        # _print_label(LABEL_START_X_POINTS + (51 * 8)) <- approx 400 points to right
        # So it prints 2 columns per page?
        
        _draw_label(LABEL_START_X_POINTS)
        _draw_label(LABEL_START_X_POINTS + 408) # 51 * 8 = 408
        
        # printlabelW sets (number of sets, number of copies)
        # Original uses "1" set, "num_copies" copies.
        # But calculates num_copies//2 logic in UI.
        # So if user wants 1 copy, we probably just want to print 1 label?
        # The original code:
        # self._num_copies = num_copies//2 if (num_copies % 2 == 0) else (num_copies//2 + 1)
        # This implies the printer setup effectively prints 2 labels at once (side-by-side).
        # So providing '1' to printlabelW prints 1 row (which is 2 labels).
        
        tsc_lib.printlabelW("1", str(num_copies))
        tsc_lib.closeport()

def get_printer():
    if platform.system() == "Windows":
        return WindowsPrinter()
    else:
        return MockPrinter()
