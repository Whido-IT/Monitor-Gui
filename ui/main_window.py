from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QListWidget,
    QStackedWidget
)


from ui.dashboard import Dashboard

from ui.processes import Processes

from ui.theme import DARK_THEME




class MainWindow(QMainWindow):


    def __init__(self):

        super().__init__()



        self.setWindowTitle(
            "SysAdmin Monitor"
        )


        self.resize(
            1400,
            800
        )



        self.setStyleSheet(
            DARK_THEME
        )



        # Container principal

        root = QWidget()



        layout = QHBoxLayout()



        # Menu lateral

        self.menu = QListWidget()



        self.menu.addItems(

            [

                "📊 Dashboard",

                "⚙ Processos",

                "🖥 Serviços",

                "📜 Logs",

                "🔥 Firewall",

                "🌐 Rede"

            ]

        )



        self.menu.setFixedWidth(
            220
        )



        # Área de páginas

        self.pages = QStackedWidget()



        self.dashboard = Dashboard()


        self.processes = Processes()



        self.pages.addWidget(
            self.dashboard
        )


        self.pages.addWidget(
            self.processes
        )



        # Páginas futuras

        placeholder = QWidget()


        self.pages.addWidget(
            placeholder
        )


        self.pages.addWidget(
            QWidget()
        )


        self.pages.addWidget(
            QWidget()
        )


        self.pages.addWidget(
            QWidget()
        )



        # Layout

        layout.addWidget(
            self.menu
        )


        layout.addWidget(
            self.pages
        )



        root.setLayout(
            layout
        )


        self.setCentralWidget(
            root
        )



        # Troca de telas

        self.menu.currentRowChanged.connect(

            self.pages.setCurrentIndex

        )