from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem
)

from PyQt6.QtCore import QTimer, Qt

import psutil



class Processes(QWidget):


    def __init__(self):

        super().__init__()


        layout = QVBoxLayout()



        self.table = QTableWidget()



        self.table.setColumnCount(5)


        self.table.setHorizontalHeaderLabels(
            [
                "PID",
                "Processo",
                "CPU %",
                "Memória %",
                "Memória MB"
            ]
        )



        self.table.setStyleSheet(
            """
            QTableWidget {

                background:#202020;

                color:white;

                gridline-color:#444;

            }


            QHeaderView::section {

                background:#303030;

                color:white;

                padding:5px;

            }


            QTableWidget::item {

                padding:5px;

            }

            """
        )



        self.table.horizontalHeader().setStretchLastSection(
            True
        )



        layout.addWidget(
            self.table
        )


        self.setLayout(
            layout
        )



        self.timer = QTimer()


        self.timer.timeout.connect(
            self.load_processes
        )


        self.timer.start(
            3000
        )


        self.load_processes()



    def load_processes(self):


        rows = []



        for process in psutil.process_iter():

            try:


                with process.oneshot():


                    pid = process.pid


                    name = process.name()


                    cpu = process.cpu_percent()


                    memory = process.memory_percent()


                    mem_mb = (
                        process.memory_info().rss
                        /
                        (1024*1024)
                    )



                    rows.append(

                        [

                            pid,

                            name,

                            round(cpu,1),

                            round(memory,1),

                            round(mem_mb,1)

                        ]

                    )



            except (
                psutil.NoSuchProcess,
                psutil.AccessDenied
            ):

                continue



        rows.sort(
            key=lambda x:x[2],
            reverse=True
        )



        self.table.setRowCount(
            len(rows)
        )



        for row, data in enumerate(rows):


            for col, value in enumerate(data):


                item = QTableWidgetItem(
                    str(value)
                )


                item.setTextAlignment(
                    Qt.AlignmentFlag.AlignCenter
                )


                self.table.setItem(
                    row,
                    col,
                    item
                )