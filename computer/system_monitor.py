import psutil
import platform

class SystemMonitor:

    def get_status(self):
        cpu = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()

        battery = psutil.sensors_battery()

        status = {
            "computer": platform.system(),
            "cpu_usage": str(cpu) + "%",
            "ram_usage": str(memory.percent) + "%",
            "ram_available": str(
                round(memory.available / (1024 ** 3), 2)
            ) + " GB",
            "battery": (
                str(battery.percent) + "%"
                if battery else "Not available"
            )
        }

        return status

    def report(self):
        status = self.get_status()

        return (
            "Computer: " + status["computer"] +
            "\nCPU: " + status["cpu_usage"] +
            "\nRAM: " + status["ram_usage"] +
            "\nAvailable RAM: " + status["ram_available"] +
            "\nBattery: " + status["battery"]
        )
