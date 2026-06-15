from PyQt6.QtWidgets import QWidget, QVBoxLayout, QGridLayout, QHBoxLayout
from PyQt6.QtCore import QTimer

from core.monitor import SystemMonitor

from ui.widgets.metric_card import MetricCard
from ui.widgets.live_chart import LiveChart



class Dashboard(QWidget):

    def __init__(self):

        super().__init__()


        self.monitor = SystemMonitor()


        main_layout = QVBoxLayout()



        # Cards

        cards_layout = QGridLayout()


        self.cpu = MetricCard("CPU")

        self.memory = MetricCard("MEMÓRIA")

        self.disk = MetricCard("DISCO")

        self.network = MetricCard("REDE")

        self.temp = MetricCard("TEMPERATURA")



        cards_layout.addWidget(
            self.cpu,
            0,
            0
        )


        cards_layout.addWidget(
            self.memory,
            0,
            1
        )


        cards_layout.addWidget(
            self.disk,
            0,
            2
        )


        cards_layout.addWidget(
            self.network,
            1,
            0
        )


        cards_layout.addWidget(
            self.temp,
            1,
            1
        )



        main_layout.addLayout(
            cards_layout
        )



        # Gráficos

        charts_layout = QHBoxLayout()


        self.cpu_chart = LiveChart(
            "Uso da CPU"
        )


        self.ram_chart = LiveChart(
            "Uso da Memória"
        )



        charts_layout.addWidget(
            self.cpu_chart
        )


        charts_layout.addWidget(
            self.ram_chart
        )



        main_layout.addLayout(
            charts_layout
        )



        self.setLayout(
            main_layout
        )



        # Atualização em tempo real

        self.timer = QTimer()


        self.timer.timeout.connect(
            self.refresh
        )


        self.timer.start(
            1000
        )



    def refresh(self):


        cpu = self.monitor.cpu()


        ram = self.monitor.memory()


        disk = self.monitor.disk()


        net = self.monitor.network()


        temp = self.monitor.temperature()



        # CPU

        self.cpu.update_value(
            f"{cpu}%"
        )



        # Memória

        self.memory.update_value(

            f"{ram['percent']}%\n"
            f"{ram['used']} GB / "
            f"{ram['total']} GB"

        )



        # Disco

        self.disk.update_value(

            f"{disk['percent']}%\n"
            f"Uso: {disk['used']} GB\n"
            f"Livre: {disk['free']} GB"

        )



        # Rede

        self.network.update_value(

            f"↓ {net['download']} KB/s\n"
            f"↑ {net['upload']} KB/s"

        )



        # Temperatura

        self.temp.update_value(

            f"{temp} °C"

        )



        # Gráficos

        self.cpu_chart.update_value(
            cpu
        )


        self.ram_chart.update_value(
            ram['percent']
        )