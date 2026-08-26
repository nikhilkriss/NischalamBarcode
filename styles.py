def get_modern_theme():
    # Base64 encoded arrow_down.svg
    # <svg width="16" height="16" ... <polygon points="4,6 12,6 8,11" fill="#FFFFFF" ...
    arrow_b64 = "data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4KPHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdCb3g9IjAgMCAxNiAxNiIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8cG9seWdvbiBwb2ludHM9IjQsNiAxMiw2IDgsMTEiIGZpbGw9IiNGRkZGRkYiIHN0cm9rZT0iI0ZGRkZGRiIgc3Ryb2tlLXdpZHRoPSIxIi8+Cjwvc3ZnPgo="

    return f"""
    QMainWindow {{
        background-color: #1e1e1e;
    }}
    QWidget {{
        color: #ffffff;
        font-family: 'Verdana';
        font-size: 14px;
    }}
    QFrame {{
        background-color: #2d2d2d;
        border: 1px solid #3d3d3d;
        border-radius: 8px;
    }}
    QLabel {{
        border: none;
        background: transparent;
        color: #e0e0e0;
    }}
    QLabel#Header {{
        font-size: 22px;
        font-weight: bold;
        color: #4CAF50;
        margin-bottom: 10px;
    }}
    QLabel#DetailLabel {{
        color: #aaaaaa;
        font-size: 12px;
    }}
    QLabel#DetailValue {{
        font-size: 16px;
        font-weight: bold;
        color: #ffffff;
    }}
    QComboBox {{
        background-color: #333333;
        border: 1px solid #555555;
        border-radius: 4px;
        padding: 5px;
        min-height: 25px;
        color: white;
        selection-background-color: #4CAF50;
    }}
    /* Fix: Visible Dropdown Button */
    QComboBox::drop-down {{
        subcontrol-origin: padding;
        subcontrol-position: top right;
        width: 30px;
        border-left: 1px solid #555555;
        border-top-right-radius: 4px;
        border-bottom-right-radius: 4px;
        background-color: #3d3d3d; 
    }}
    QComboBox::down-arrow {{
        image: url({arrow_b64});
        width: 14px; 
        height: 14px;
        margin-right: 5px;
    }}

    /* Fix: SpinBox Arrows */
    QSpinBox {{
        background-color: #333333;
        border: 1px solid #555555;
        border-radius: 4px;
        padding: 5px;
        min-height: 25px;
        color: white;
    }}
    QSpinBox::up-button, QSpinBox::down-button {{
        width: 20px;
        background-color: #444444;
        border: 1px solid #555;
    }}
    QSpinBox::up-arrow {{
        width: 0; 
        height: 0; 
        border-left: 4px solid transparent;
        border-right: 4px solid transparent;
        border-bottom: 4px solid #aaaaaa;
    }}
    QSpinBox::down-arrow {{
        width: 0; 
        height: 0; 
        border-left: 4px solid transparent;
        border-right: 4px solid transparent;
        border-top: 4px solid #aaaaaa;
    }}

    /* Fix: Message Box Contrast */
    QMessageBox {{
        background-color: #2d2d2d;
    }}
    QMessageBox QLabel {{
        color: #ffffff;
    }}
    QMessageBox QPushButton {{
        background-color: #4CAF50;
        color: white;
        padding: 5px 15px;
        border-radius: 4px;
    }}

    QPushButton {{
        background-color: #4CAF50;
        color: white;
        border: none;
        border-radius: 6px;
        font-weight: bold;
        padding: 10px;
        font-size: 16px;
    }}
    QPushButton:hover {{
        background-color: #45a049;
    }}
    QPushButton:pressed {{
        background-color: #3e8e41;
    }}
    QPushButton:disabled {{
        background-color: #555555;
        color: #888888;
    }}
    """
