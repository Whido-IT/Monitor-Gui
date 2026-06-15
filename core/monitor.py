import psutil
import time

from core.sensors import TemperatureSensor



class SystemMonitor:


    def __init__(self):

        self.temperature_sensor = TemperatureSensor()


        self.last_net = psutil.net_io_counters()

        self.last_time = time.time()



    def cpu(self):

        return psutil.cpu_percent()



    def memory(self):

        mem = psutil.virtual_memory()


        return {

            "percent": mem.percent,

            "used": round(
                mem.used / (1024 ** 3),
                2
            ),

            "total": round(
                mem.total / (1024 ** 3),
                2
            )

        }



    def disk(self):

        disk = psutil.disk_usage(
            "C:\\"
        )


        return {

            "percent": disk.percent,

            "used": round(
                disk.used / (1024 ** 3),
                2
            ),

            "free": round(
                disk.free / (1024 ** 3),
                2
            ),

            "total": round(
                disk.total / (1024 ** 3),
                2
            )

        }



    def network(self):

        now = time.time()


        net = psutil.net_io_counters()


        elapsed = now - self.last_time


        if elapsed <= 0:

            elapsed = 1



        download = (

            net.bytes_recv -
            self.last_net.bytes_recv

        ) / elapsed



        upload = (

            net.bytes_sent -
            self.last_net.bytes_sent

        ) / elapsed



        self.last_net = net

        self.last_time = now



        return {

            "download": round(
                download / 1024,
                2
            ),

            "upload": round(
                upload / 1024,
                2
            )

        }



    def temperature(self):

        return (
            self.temperature_sensor
            .cpu_temperature()
        )