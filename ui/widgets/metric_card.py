from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt



class MetricCard(QWidget):


    def __init__(self, title):

        super().__init__()


        self.setMinimumHeight(
            140
        )


        layout = QVBoxLayout()



        self.title = QLabel(title)


        self.value = QLabel("--")



        self.title.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )


        self.value.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )


        self.value.setWordWrap(
            True
        )



        self.value.setStyleSheet(
            """
            font-size:18px;
            font-weight:bold;
            """
        )



        self.title.setStyleSheet(
            """
            font-size:14px;
            """
        )



        layout.addWidget(
            self.title
        )


        layout.addWidget(
            self.value
        )


        self.setLayout(
            layout
        )



        self.setStyleSheet(
            """
            QWidget {

                background:#202020;

                border-radius:15px;

                padding:10px;

            }

            QLabel {

                color:white;

            }

            """
        )



    def update_value(self, value):

        self.value.setText(
            str(value)
        )