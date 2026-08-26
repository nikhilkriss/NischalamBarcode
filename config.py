import os
import re

# DLL details: https://fs.tscprinters.com/system/files/tsc_dll_instruction_e.pdf
DLL_PATH = os.path.join(os.path.dirname(__file__), "TSCLIB.dll")

# Excel columns
COLUMNS = ["Code", "Label", "Expiry", "MRP"]

# Printer details
PRINTER_NAME = "TSC TTP-244 Pro"
PRINT_SPEED = 2

# Label details
LABEL_WIDTH_MM = "101"
LABEL_HEIGHT_MM = "50"

# X-axis gap
LABEL_START_X_POINTS = 40

# Font type
FONT_TYPE = "Verdana"

# Title
LABEL_TITLE = "Nischalam Products"

# Address line 1
LABEL_ADDR_LN1 = "5-88, Balijapalle, Tirupati (D), A.P. - 517561"

# FSSAI
LABEL_FSSAI = "FSSAI - 10120010000714"

# Customer care
LABEL_CUSTOMER_CARE = "Customer Care: 8712385199/8143139099"

# Website
LABEL_WEBSITE = "www.nischalam.com"

# regex for unit
UNIT_REGEX = re.compile(r"(\d+)\s*(g(?:rms?|rams?)?|kg|l(?:tr?)?|ml)s?", flags=re.IGNORECASE)
