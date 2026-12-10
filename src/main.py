

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QPushButton,
    QLabel,
    QHeaderView,
    QMessageBox,
    QSizePolicy,
)

from PySide6.QtCore import Qt

from database.load import load
from database.add import add
from database.Delete import Delete
from Communication.main import Communication
# =========================
# Global widgets
# =========================

table = None
footer = None
status = None
window = None


# =========================
# Variable operations
# =========================

def update_footer():
    footer.setText(f"{table.rowCount()} variables")


def save(row):

    values = [
        table.item(row, column).text()
        if table.item(row, column) else ""
        for column in range(6)
    ]

    id, name, data_type, type, address, value = values

    add(int(id), name, data_type, type, address, value)

    print("Name:", name)
    print("Data Type:", data_type)
    print("Type:", type)
    print("Address:", address)
    print("Value:", value)
    print("-------------------")


def save_variable():

    row = table.currentRow()

    if row < 0:
        QMessageBox.warning(
            window,
            "Warning",
            "Select a variable first."
        )
        return

    # Finish any active cell editing
    table.setFocus()

    save(row)


def add_variable():
    row = table.rowCount()

    table.blockSignals(True)

    table.insertRow(row)

    values = [
        str(row + 1),
        "New_Variable",
        "BOOL",
        "OUTPUT",
        "M0.0",
        "FALSE"
    ]

    for column, value in enumerate(values):

        item = QTableWidgetItem(value)

        if column == 0:
            item.setFlags(
                item.flags() & ~Qt.ItemFlag.ItemIsEditable
            )

        table.setItem(row, column, item)

    table.blockSignals(False)

    table.editItem(table.item(row, 1))

    update_footer()


def delete_variable():

    row = table.currentRow()
   
    if row < 0:
        QMessageBox.warning(
            window,
            "Warning",
            "Select a variable first."
        )
        return

    table.blockSignals(True)
    Delete(int(table.item(row, 0).text()), table.item(row, 1).text())
    table.removeRow(row)

    for index in range(table.rowCount()):
        table.item(index, 0).setText(str(index + 1))

    table.blockSignals(False)

    load_variables()
    update_footer()


def load_variables():

    values = load()

    table.blockSignals(True)

    table.setRowCount(0)

    for variable in values:

        row = table.rowCount()

        table.insertRow(row)

        for column, value in enumerate(variable):

            item = QTableWidgetItem(str(value))

            if column == 0:
                item.setFlags(
                    item.flags() & ~Qt.ItemFlag.ItemIsEditable
                )

            table.setItem(row, column, item)

    table.blockSignals(False)
    #Communication("Write")
    update_footer()


# =========================
# Application
# =========================

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("PLC Studio | Variables")
window.resize(1100, 650)


# =========================
# Main horizontal layout
# =========================

main_layout = QHBoxLayout(window)
main_layout.setContentsMargins(0, 0, 0, 0)
main_layout.setSpacing(0)


# =========================
# Sidebar
# =========================

sidebar = QWidget()
sidebar.setObjectName("sidebar")
sidebar.setFixedWidth(220)

sidebar.setSizePolicy(
    QSizePolicy.Policy.Fixed,
    QSizePolicy.Policy.Expanding
)

main_layout.addWidget(sidebar)


# =========================
# Main content
# =========================

content = QWidget()
content.setObjectName("content")

content_layout = QVBoxLayout(content)
content_layout.setContentsMargins(25, 25, 25, 20)
content_layout.setSpacing(15)

main_layout.addWidget(content, 1)


# =========================
# Header
# =========================

header = QHBoxLayout()

title = QLabel("PLC Variables")
title.setObjectName("title")

status = QLabel("● Offline")
status.setObjectName("status")

header.addWidget(title)
header.addStretch()
header.addWidget(status)

content_layout.addLayout(header)


# =========================
# Toolbar
# =========================

toolbar = QHBoxLayout()

add_button = QPushButton("+ Add Variable")
delete_button = QPushButton("Delete Selected")
save_button = QPushButton("Save Variable")
refresh_button = QPushButton("Refresh")

add_button.clicked.connect(add_variable)
delete_button.clicked.connect(delete_variable)
save_button.clicked.connect(save_variable)
refresh_button.clicked.connect(load_variables)

toolbar.addWidget(add_button)
toolbar.addWidget(delete_button)
toolbar.addWidget(save_button)
toolbar.addWidget(refresh_button)
toolbar.addStretch()

content_layout.addLayout(toolbar)


# =========================
# Variables table
# =========================

table = QTableWidget(0, 6)

table.setHorizontalHeaderLabels([
    "ID",
    "Name",
    "Data Type",
    "TYPE",
    "Address",
    "Value"
])

table.horizontalHeader().setSectionResizeMode(
    QHeaderView.ResizeMode.Stretch
)

table.setSelectionBehavior(
    QTableWidget.SelectionBehavior.SelectRows
)

table.setSelectionMode(
    QTableWidget.SelectionMode.SingleSelection
)

table.setAlternatingRowColors(True)
table.setShowGrid(False)
table.verticalHeader().setVisible(False)

content_layout.addWidget(table, 1)


# =========================
# Footer
# =========================

footer = QLabel("0 variables")
footer.setObjectName("footer")

content_layout.addWidget(footer)


# =========================
# Styling
# =========================

window.setStyleSheet("""

    QWidget {
        background-color: #17191f;
        color: #d8dee9;
        font-family: JetBrains Mono;
        font-size: 12px;
    }

    QWidget#sidebar {
        background-color: #181818;
        border-right: 1px solid #303744;
    }

    QWidget#content {
        background-color: #17191f;
    }

    QLabel#title {
        font-size: 22px;
        font-weight: bold;
        color: #eceff4;
    }

    QLabel#status {
        color: #e06c75;
    }

    QLabel#footer {
        color: #7f8795;
    }

    QPushButton {
        background-color: #252a34;
        border: 1px solid #383f4b;
        padding: 9px 15px;
        border-radius: 5px;
    }

    QPushButton:hover {
        background-color: #343c49;
    }

    QTableWidget {
        background-color: #1e222b;
        alternate-background-color: #242a35;
        border: 1px solid #343b48;
        border-radius: 6px;
        selection-background-color: #344c68;
    }

    QHeaderView::section {
        background-color: #252b36;
        color: #9daec4;
        padding: 10px;
        border: none;
        font-weight: bold;
    }

    QTableWidget::item {
        padding: 10px;
        border-bottom: 1px solid #303744;
    }

""")


# =========================
# Run
# =========================

load_variables()

window.show()

sys.exit(app.exec())

