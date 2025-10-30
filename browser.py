#!/usr/bin/env python3
"""Simple web browser using PySide6 and Qt WebEngine.

Features:
- Back / Forward / Reload / Home buttons
- Address bar (press Enter to navigate)

Requirements: PySide6
"""
from PySide6.QtWidgets import QApplication, QMainWindow, QLineEdit, QToolBar
from PySide6.QtGui import QAction
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtCore import QUrl
import sys


class Browser(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simple Python Web Browser")
        self.resize(1024, 768)

        # Web view
        self.webview = QWebEngineView()
        self.webview.setUrl(QUrl("https://www.google.com"))
        self.setCentralWidget(self.webview)

        # Toolbar
        toolbar = QToolBar()
        self.addToolBar(toolbar)

        back_action = QAction("Back", self)
        back_action.triggered.connect(self.webview.back)
        toolbar.addAction(back_action)

        forward_action = QAction("Forward", self)
        forward_action.triggered.connect(self.webview.forward)
        toolbar.addAction(forward_action)

        reload_action = QAction("Reload", self)
        reload_action.triggered.connect(self.webview.reload)
        toolbar.addAction(reload_action)

        home_action = QAction("Home", self)
        home_action.triggered.connect(self.go_home)
        toolbar.addAction(home_action)

        toolbar.addSeparator()

        # URL bar
        self.urlbar = QLineEdit()
        self.urlbar.returnPressed.connect(self.navigate_to_url)
        toolbar.addWidget(self.urlbar)

        # Keep URL bar updated when the webview changes URL
        self.webview.urlChanged.connect(self.update_urlbar)

    def navigate_to_url(self):
        url_text = self.urlbar.text().strip()
        if not url_text:
            return
        if "://" not in url_text:
            url_text = "http://" + url_text
        self.webview.setUrl(QUrl(url_text))

    def update_urlbar(self, qurl: QUrl):
        self.urlbar.setText(qurl.toString())

    def go_home(self):
        self.webview.setUrl(QUrl("https://www.google.com"))


def main():
    app = QApplication(sys.argv)
    window = Browser()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
