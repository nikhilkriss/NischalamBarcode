import os
import re
import datetime
from dateutil.relativedelta import relativedelta
from openpyxl import load_workbook
from config import COLUMNS, UNIT_REGEX

class DataManager:
  def __init__(self):
    self.items = self._get_excel_items()

  def _format_date(self, date_):
    return date_.strftime("%d-%b-%Y")
  
  def compute_expiry(self, expiry_str):
    if not expiry_str:
        return "No expiry"
        
    today = datetime.date.today()
    expiry_str = str(expiry_str).lower().strip()
    
    # regex to find number in string like "2 months" or "2months"
    match = re.search(r"(\d+)", expiry_str)
    if not match:
        return "No expiry"
        
    val = int(match.group(1))

    if "day" in expiry_str:
      date_ = today + datetime.timedelta(days=val)
      return self._format_date(date_)
    elif "month" in expiry_str:
      date_ = today + relativedelta(months=val)
      return self._format_date(date_)
    elif "year" in expiry_str:
      date_ = today.replace(year=(today.year + val))
      return self._format_date(date_)
    else:
      return "No expiry"

  def compute_cost_per_unit(self, label, mrp):
    try:
        match = UNIT_REGEX.search(label)
        if not match:
          return ""
          
        quantity = int(match.group(1))
        # unit raw string
        unit_raw = match.group(2).lower() 
        
        # Normalize unit
        if unit_raw.startswith("g"):
            unit = "g"
        elif unit_raw == "kg":
            quantity *= 1000
            unit = "g"
        elif unit_raw.startswith("l"): # l, lt, ltr
            quantity *= 1000
            unit = "ml"
        else:
            unit = "ml" # default fallback if matches 'ml'

        if quantity == 0:
            return ""

        return f"Rs. %.2f/{unit}" % (mrp/quantity, )
    except (ValueError, IndexError, ZeroDivisionError):
        return ""

  def _get_excel_items(self):
    candidates = []
    # Search locations: CWD, Parent, Script Dir
    directories = [
        os.getcwd(),
        os.path.dirname(os.getcwd()),
        os.path.dirname(__file__)
    ]
    
    for d in directories:
        if os.path.exists(d):
            found = [os.path.join(d, f) for f in os.listdir(d) if f.endswith(".xlsx") and not f.startswith("~$")]
            candidates.extend(found)
            
    if not candidates:
      raise Exception(
          "Could not find Excel file with products. Checked: " + ", ".join(directories))
      
    excel_file_name = candidates[0]
      
    excel_sheet = load_workbook(excel_file_name).active
    col_name_index_map = {}
    
    # Find headers in the first row
    for row in excel_sheet.iter_rows(min_row=1, max_row=1):
      for cell in row:
        if not cell or not cell.value:
          continue
        for col_name in COLUMNS:
            # Flexible matching for column names (e.g. "MRP " vs "MRP")
            if col_name.lower() in str(cell.value).lower():
                col_name_index_map[col_name] = cell.column

    items = []
    # Data starts from row 2
    for row in excel_sheet.iter_rows(min_row=2):
      item = {}
      for k in COLUMNS:
          if k in col_name_index_map:
             item[k] = row[col_name_index_map[k] - 1].value
      
      # Only add if we have required fields
      if all(key in item and item[key] is not None for key in COLUMNS):
        items.append(item)
        
    if not items:
      raise Exception(
          "Failed to get product list from Excel file: "
          f"{excel_file_name}")
    return items

  def get_all_items(self):
      return self.items

  def get_labels(self):
      return [item["Label"] for item in self.items]
      
  def get_item_by_label(self, label):
        for item in self.items:
            if item["Label"] == label:
                return item
        return None
