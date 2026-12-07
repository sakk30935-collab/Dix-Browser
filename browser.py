import sys
from PyQt5.QtCore import QUrl
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QToolBar, QAction, QLineEdit, QTabWidget
)
from PyQt5.QtWebEngineWidgets import QWebEngineView

HOME_URL = "https://www.google.com"
SEARCH_URL = "https://www.google.com/search?q="


class Browser(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Dix Browser")
        self.resize(1200, 800)

        self.tabs = QTabWidget()
        self.tabs.setTabsClosable(True)
        self.tabs.setDocumentMode(True)
        self.tabs.tabCloseRequested.connect(self.close_tab)
        self.tabs.currentChanged.connect(self.on_tab_changed)
        self.setCentralWidget(self.tabs)

        bar = QToolBar("Navigation")
        self.addToolBar(bar)

        back = QAction("←", self)
        back.triggered.connect(lambda: self.current_view().back())
        bar.addAction(back)

        forward = QAction("→", self)
        forward.triggered.connect(lambda: self.current_view().forward())
        bar.addAction(forward)

        reload_ = QAction("⟳", self)
        reload_.triggered.connect(lambda: self.current_view().reload())
        bar.addAction(reload_)

        home = QAction("🏠", self)
        home.triggered.connect(lambda: self.current_view().setUrl(QUrl(HOME_URL)))
        bar.addAction(home)

        self.url_bar = QLineEdit()
        self.url_bar.setPlaceholderText("Search ya URL likhein...")
        self.url_bar.returnPressed.connect(self.navigate)
        bar.addWidget(self.url_bar)

        new_tab = QAction("＋", self)
        new_tab.triggered.connect(lambda: self.add_tab())
        bar.addAction(new_tab)

        self.add_tab(HOME_URL)

    def current_view(self):
        return self.tabs.currentWidget()

    def add_tab(self, url=HOME_URL):
        view = QWebEngineView()
        view.setUrl(QUrl(url))
        index = self.tabs.addTab(view, "New Tab")
        self.tabs.setCurrentIndex(index)
        view.urlChanged.connect(lambda u, v=view: self.on_url_changed(u, v))
        view.titleChanged.connect(lambda t, v=view: self.on_title_changed(t, v))

    def close_tab(self, index):
        if self.tabs.count() > 1:
            self.tabs.removeTab(index)
        else:
            self.close()

    def on_tab_changed(self, _):
        view = self.current_view()
        if view:
            self.url_bar.setText(view.url().toString())

    def on_url_changed(self, url, view):
        if view is self.current_view():
            self.url_bar.setText(url.toString())

    def on_title_changed(self, title, view):
        index = self.tabs.indexOf(view)
        if index != -1:
            self.tabs.setTabText(index, (title or "New Tab")[:20])
        if view is self.current_view():
            self.setWindowTitle(f"{title} - Dix Browser")

    def navigate(self):
        text = self.url_bar.text().strip()
        if not text:
            return
        if text.startswith(("http://", "https://")):
            url = text
        elif "." in text and " " not in text:
            url = "https://" + text
        else:
            url = SEARCH_URL + text.replace(" ", "+")
        self.current_view().setUrl(QUrl(url))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Browser()
    window.show()
    sys.exit(app.exec_())
