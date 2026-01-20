import sys
from PyQt5.QtWidgets import QHBoxLayout, QVBoxLayout, QToolButton, QLabel
from PyQt5.QtGui import QFont, QIcon


def HLayout(ui=[]):
    layout = QHBoxLayout()
    for widget in ui:
        layout.addWidget(widget)
    return layout


def VLayout(ui=[]):
    layout = QVBoxLayout()
    for widget in ui:
        layout.addWidget(widget)
    return layout


def IconButton(window=None, w=50, h=50, iconName=""):
    btn = QToolButton(window)
    btn.setFixedSize(w, h)
    icon = QIcon(iconName)
    btn.setIcon(icon)
    return btn


def TextMessage(text, window, family="Arial", size=15, format="normal"):
    label = QLabel(text, window)
    font = QFont(family, size)

    if format == "bold":
        font.setBold(True)
    elif format == "italic":
        font.setItalic(True)
    elif format == "underline":
        font.setUnderline(True)
    elif format == "strike":
        font.setStrikeOut(True)
    elif format == "overline":
        font.setOverline(True)
    else:
        font.setBold(False)

    label.setFont(font)
    label.setStyleSheet("color: white;")
    label.adjustSize()
    return label
