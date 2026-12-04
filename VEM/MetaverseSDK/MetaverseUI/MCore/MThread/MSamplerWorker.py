from qtpy.QtCore import QThread,Signal,QWaitCondition, QMutex
import psutil
import pynvml

# CPU采集线程
class CpuCollectWorker(QThread):
    cpu = Signal(float, float, float, float, float, float)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._running = True
        self._paused = False

        self._mutex = QMutex()
        self._pauseCond = QWaitCondition()

    def run(self):
        while self._running:
            self._mutex.lock()
            if self._paused:
                self._pauseCond.wait(self._mutex)
            self._mutex.unlock()

            usage = psutil.cpu_percent()

            time_usage = psutil.cpu_times_percent()
            user = time_usage.user
            system = time_usage.system
            idle = time_usage.idle
            interrupt = time_usage.interrupt
            dpc = time_usage.dpc

            self.cpu.emit(usage, user, system, idle, interrupt, dpc)

            self.msleep(1000)

    def stop(self):
        self._running = False
        self.resume()
        self.quit()
        self.wait()

    def pause(self):
        self._mutex.lock()
        self._paused = True
        self._mutex.unlock()

    def resume(self):
        self._mutex.lock()
        self._paused = False
        self._pauseCond.wakeAll()
        self._mutex.unlock()

    def is_paused(self):
        self._mutex.lock()
        paused = self._paused
        self._mutex.unlock()
        return paused

# RAM采集线程
class RamCollectWorker(QThread):
    ram = Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._running = True
        self._paused = False

        self._mutex = QMutex()
        self._pauseCond = QWaitCondition()

    def run(self):
        while self._running:
            self._mutex.lock()
            if self._paused:
                self._pauseCond.wait(self._mutex)
            self._mutex.unlock()

            usage = psutil.virtual_memory().percent
            self.ram.emit(usage)

            self.msleep(1000)

    def stop(self):
        self._running = False
        self.resume()
        self.quit()
        self.wait()

    def pause(self):
        self._mutex.lock()
        self._paused = True
        self._mutex.unlock()

    def resume(self):
        self._mutex.lock()
        self._paused = False
        self._pauseCond.wakeAll()
        self._mutex.unlock()

    def is_paused(self):
        self._mutex.lock()
        paused = self._paused
        self._mutex.unlock()
        return paused

# NVIDIA GPU采集线程
class NVIDIAGPUCollectWorker(QThread):
    gpu = Signal(int, int, int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._running = True
        self._paused = False

        self._mutex = QMutex()
        self._pauseCond = QWaitCondition()

    def run(self):
        pynvml.nvmlInit()
        handle = pynvml.nvmlDeviceGetHandleByIndex(0)

        while self._running:
            self._mutex.lock()
            if self._paused:
                self._pauseCond.wait(self._mutex)
            self._mutex.unlock()

            try:
                gpu_usage = pynvml.nvmlDeviceGetUtilizationRates(handle).gpu
            except pynvml.NVMLError:
                gpu_usage = 0

            try:
                gpu_temperature = pynvml.nvmlDeviceGetTemperature(
                    handle, pynvml.NVML_TEMPERATURE_GPU
                )
            except pynvml.NVMLError:
                gpu_temperature = 0

            try:
                gpu_fan = pynvml.nvmlDeviceGetFanSpeed(handle)
            except pynvml.NVMLError:
                gpu_fan = 0

            self.gpu.emit(gpu_usage, gpu_temperature, gpu_fan)
            self.msleep(1000)

        pynvml.nvmlShutdown()

    def stop(self):
        self._running = False
        self.resume()
        self.quit()
        self.wait()

    def pause(self):
        self._mutex.lock()
        self._paused = True
        self._mutex.unlock()

    def resume(self):
        self._mutex.lock()
        self._paused = False
        self._pauseCond.wakeAll()
        self._mutex.unlock()

    def is_paused(self):
        self._mutex.lock()
        paused = self._paused
        self._mutex.unlock()
        return paused

# DISK采集线程
class DiskCollectWorker(QThread):
    disk = Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._running = True
        self._paused = False

        self._mutex = QMutex()
        self._pauseCond = QWaitCondition()

    def run(self):
        while self._running:
            self._mutex.lock()
            if self._paused:
                self._pauseCond.wait(self._mutex)
            self._mutex.unlock()

            try:
                val = psutil.disk_usage("C:\\").percent
            except Exception:
                val = 0

            self.disk.emit(val)
            self.msleep(1000)

    def stop(self):
        self._running = False
        self.resume()
        self.quit()
        self.wait()

    def pause(self):
        self._mutex.lock()
        self._paused = True
        self._mutex.unlock()

    def resume(self):
        self._mutex.lock()
        self._paused = False
        self._pauseCond.wakeAll()
        self._mutex.unlock()

    def is_paused(self):
        self._mutex.lock()
        paused = self._paused
        self._mutex.unlock()
        return paused

# SWAP采集线程
class SwapCollectWorker(QThread):
    swap = Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._running = True
        self._paused = False

        self._mutex = QMutex()
        self._pauseCond = QWaitCondition()

    def run(self):
        while self._running:
            self._mutex.lock()
            if self._paused:
                self._pauseCond.wait(self._mutex)
            self._mutex.unlock()

            try:
                val = psutil.swap_memory().percent
            except Exception:
                val = 0

            self.swap.emit(val)
            self.msleep(1000)

    def stop(self):
        self._running = False
        self.resume()
        self.quit()
        self.wait()

    def pause(self):
        self._mutex.lock()
        self._paused = True
        self._mutex.unlock()

    def resume(self):
        self._mutex.lock()
        self._paused = False
        self._pauseCond.wakeAll()
        self._mutex.unlock()

    def is_paused(self):
        self._mutex.lock()
        paused = self._paused
        self._mutex.unlock()
        return paused

# BAT集线程
class BatCollectWorker(QThread):
    bat = Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._running = True
        self._paused = False

        self._mutex = QMutex()
        self._pauseCond = QWaitCondition()

    def run(self):
        while self._running:
            self._mutex.lock()
            if self._paused:
                self._pauseCond.wait(self._mutex)
            self._mutex.unlock()

            try:
                battery = psutil.sensors_battery()
                val = battery.percent if battery else 100
            except Exception:
                val = 100

            self.bat.emit(val)
            self.msleep(1000)

    def stop(self):
        self._running = False
        self.resume()
        self.quit()
        self.wait()

    def pause(self):
        self._mutex.lock()
        self._paused = True
        self._mutex.unlock()

    def resume(self):
        self._mutex.lock()
        self._paused = False
        self._pauseCond.wakeAll()
        self._mutex.unlock()

    def is_paused(self):
        self._mutex.lock()
        paused = self._paused
        self._mutex.unlock()
        return paused