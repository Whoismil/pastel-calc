import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QGridLayout, QLineEdit,
    QPushButton, QListWidget, QHBoxLayout, QFrame
)
from PyQt6.QtCore import Qt
from simpleeval import simple_eval


class Calculator(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Calculator")

        self.setFixedSize(360, 520)

        self.apply_styles()
        self.build_ui()

    # UI SETUP
    def build_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(15, 15, 15, 15)
        self.setLayout(main_layout)

        # Display
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.display.setFixedHeight(80)
        self.display.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        main_layout.addWidget(self.display)

        # History Panel
        self.history_panel = QListWidget()
        self.history_panel.setFixedHeight(120)
        self.history_panel.hide()  # Start collapsed
        main_layout.addWidget(self.history_panel)

        # Toggle History Button
        toggle_btn = QPushButton("History ▼")
        toggle_btn.setObjectName("historyToggle")
        toggle_btn.clicked.connect(self.toggle_history)
        main_layout.addWidget(toggle_btn)

        # Button Grid
        grid = QGridLayout()
        grid.setSpacing(10)
        main_layout.addLayout(grid)

        # Buttons with spans
        buttons = [
            ('7', 0, 0), ('8', 0, 1), ('9', 0, 2), ('/', 0, 3),
            ('4', 1, 0), ('5', 1, 1), ('6', 1, 2), ('*', 1, 3),
            ('1', 2, 0), ('2', 2, 1), ('3', 2, 2), ('-', 2, 3),
            ('C', 3, 0), ('0', 3, 1), ('.', 3, 2), ('+', 3, 3),
            ('=', 4, 0, 1, 2),
            ('⌫', 4, 2, 1, 2)
        ]

        for item in buttons:
            text = item[0]
            row = item[1]
            col = item[2]
            rowspan = item[3] if len(item) > 3 else 1
            colspan = item[4] if len(item) > 4 else 1

            btn = QPushButton(text)
            btn.setMinimumHeight(65)

            if text in ['C', '=']:
                btn.setObjectName("actionBtn")

            btn.clicked.connect(self.on_click)
            grid.addWidget(btn, row, col, rowspan, colspan)

    # HISTORY PANEL
    def toggle_history(self):
        if self.history_panel.isVisible():
            self.history_panel.hide()
            self.setFixedSize(360, 520)
        else:
            self.history_panel.show()
            self.setFixedSize(360, 660)

    def add_to_history(self, expression, result):
        MAX_HISTORY = 25

        if self.history_panel.count() >= MAX_HISTORY:
            self.history_panel.takeItem(0)

        self.history_panel.addItem(f"{expression} = {result}")

    # CALCULATION
    def calculate(self):
        expression = self.display.text()

        try:
            result = str(simple_eval(expression))

            if expression != result:
                self.add_to_history(expression, result)

            self.display.setText(result)
        except Exception:
            self.display.setText("Error")

    # BUTTON LOGIC
    def on_click(self):
        button = self.sender()
        text = button.text()
        current = self.display.text()

        if current == "Error":
            self.display.clear()
            current = ""

        if text == "C":
            self.display.clear()
            return

        if text == "⌫":
            self.display.setText(current[:-1])
            return

        if text == "=":
            self.calculate()
            return

        operators = "+-*/"

        if text in operators and not current:
            return

        if text in operators and current and current[-1] in operators:
            self.display.setText(current[:-1] + text)
            return

        self.display.setText(current + text)

    # KEYBOARD SUPPORT
    def keyPressEvent(self, event):
        key = event.key()

        if key in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.calculate()
            return

        if key == Qt.Key.Key_Backspace:
            self.display.setText(self.display.text()[:-1])
            return

        if key == Qt.Key.Key_Escape:
            self.display.clear()
            return

        char = event.text()
        if char.isdigit() or char in "+-*/.":
            self.display.setText(self.display.text() + char)

    # STYLESHEET
    def apply_styles(self):
        self.setStyleSheet("""
            QWidget {
                background-color: #FFF0F5;
                font-family: 'Segoe UI', Arial;
            }
            QLineEdit {
                background-color: white;
                border: 2px solid #FFC0CB;
                border-radius: 15px;
                font-size: 36px;
                color: #555;
                padding: 10px;
            }
            QListWidget {
                background-color: #FFFFFF;
                color: #555555; /* Explicit text color ensures it is visible */
                border: 2px solid #FFD1DC;
                border-radius: 10px;
                padding: 5px;
                font-size: 18px;
            }
            QPushButton {
                background-color: #FFB6C1;
                border: none;
                border-radius: 20px;
                font-size: 24px;
                font-weight: bold;
                color: white;
            }
            QPushButton:hover {
                background-color: #FFC6D9;
            }
            QPushButton:pressed {
                background-color: #FF1493;
            }
            QPushButton#actionBtn {
                background-color: #FFDAB9;
                color: #555;
            }
            QPushButton#actionBtn:hover {
                background-color: #FFCBA4;
            }
            QPushButton#historyToggle {
                background-color: #E6A8D7;
                color: white;
                font-size: 18px;
                border-radius: 15px;
                padding: 8px;
            }
        """)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    calc = Calculator()
    calc.show()
    sys.exit(app.exec())
