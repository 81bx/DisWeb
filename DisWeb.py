import sys
import os

from PyQt6.QtCore import QUrl
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWebEngineCore import QWebEngineProfile, QWebEnginePage

# Local storage
DATA_DIR = os.path.join(
    os.path.expanduser("~"),
    ".my_python_browser"
)

os.makedirs(DATA_DIR, exist_ok=True)


class Browser(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("DisWeb")
        self.resize(1200, 800)

        # Persistent browser profile
        self.profile = QWebEngineProfile("DisWeb", self)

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

        # Single browser window
        self.browser = QWebEngineView(self)

        page = QWebEnginePage(self.profile, self.browser)
        self.browser.setPage(page)

        self.setCentralWidget(self.browser)

        # Website to open
        self.browser.setUrl(
            QUrl("https://discord.com/app")
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setApplicationName("DisWeb")

    window = Browser()
    window.show()

    sys.exit(app.exec())
