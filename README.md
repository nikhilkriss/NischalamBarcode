# Nischalam Barcode Printer

A smart barcode printing application built with Python and PyQt6.

## Features
- **Dashboard UI**: Easy product search and selection.
- **Smart Validation**: Auto-calculation of expiry dates and prices.
- **Hardware Integration**: 
  - **Windows**: Automatically connects to TSC TTP-244 Pro via `TSCLIB.dll`.
  - **Mac/Linux**: Uses a simulation mode for safe testing.

## Setup

1.  **Install Python**: Ensure Python 3.9+ is installed.
2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Running logic
To run the application for development:
```bash
python print.py
```

## Building a Standalone EXE (Windows)

To create a single `.exe` file that can run on any Windows machine (even without Python):

1.  **Install PyInstaller** (included in requirements):
    ```bash
    pip install pyinstaller
    ```

2.  **Build the EXE**:
    
    **Option A (Easy - may require permissions):**
    Right-click `build.ps1` and select "Run with PowerShell".
    > *Note: If you see "running scripts is disabled", either run `Set-ExecutionPolicy RemoteSigned -Scope Process` in PowerShell first, or use Option B.*
    
    **Option B (Manual):**
    Run the following command in your terminal (PowerShell or Command Prompt):
    ```powershell
    pyinstaller --noconsole --onefile --name "NischalamPrinter" --add-data "TSCLIB.dll;." print.py
    ```
    *   `--noconsole`: Hides the black command window.
    *   `--onefile`: Bundles everything into a single file.
    *   `--add-data "TSCLIB.dll;."`: Ensures the DLL is included. Note the `;` separator is for Windows.

3.  **Locate the App**:
    The finished app will be in the `dist` folder: `dist/NischalamPrinter.exe`.

## Alternative: Run with VBS (No Build Needed)

If building the EXE fails, you can run the code directly using the included `Barcode.vbs` script.

1.  **Install Python** on the Windows machine.
2.  **Install Libraries**: Run this command in Command Prompt **once**:
    ```cmd
    pip install -r requirements.txt
    ```
3.  **Run**: Double-click `Barcode.vbs`. This will launch the printer app without showing a black console window.

4.  **Deploy**:
    Copy `NischalamPrinter.exe` and your Excel file (`Nischalam barcode price list.xlsx`) to the target machine.

## Tips & FAQ

> **Q: Can I build the Windows .exe on my Mac?**
> **No.** PyInstaller builds for the OS it is running on. You must run the build command on a Windows machine to get a Windows `.exe`.

> **Q: I get a "PermissionError" or "Access is denied" when building?**
> This usually happens for two reasons:
> 1.  **The App is Running**: You must **close** `NischalamPrinter.exe` if it is currently open. PyInstaller cannot overwrite a running program.
> 2.  **Antivirus**: Windows Defender sometimes blocks PyInstaller. Try disabling "Real-time protection" properly for a moment or check your notification tray to allow the action.
> 3.  **Clean Up**: Delete the `build` and `dist` folders and try again.
