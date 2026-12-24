import sys
import os

from PyQt6.QtCore import QUrl
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWebEngineCore import QWebEngineProfile, QWebEnginePage

DATA_DIR = os.path.join(
    os.path.expanduser("~"),
    ".my_python_browser"
)

os.makedirs(DATA_DIR, exist_ok=True)


class Browser(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("DisWeb (Pre-release)")
        self.resize(1200, 800)

        self.profile = QWebEngineProfile("DisWebGit", self)

        self.profile.setPersistentStoragePath(
            os.path.join(DATA_DIR, "storage")
        )

        self.profile.setCachePath(
            os.path.join(DATA_DIR, "cache")
        )

        self.profile.setPersistentCookiesPolicy(
            QWebEngineProfile.PersistentCookiesPolicy
            .ForcePersistentCookies
        )

        self.browser = QWebEngineView(self)

        page = QWebEnginePage(self.profile, self.browser)
        self.browser.setPage(page)

        self.setCentralWidget(self.browser)

        self.browser.setUrl(
            QUrl("https://ptb.discord.com/app")
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setApplicationName("DisWeb (Pre-release)")

    window = Browser()
    window.show()

    sys.exit(app.exec())
