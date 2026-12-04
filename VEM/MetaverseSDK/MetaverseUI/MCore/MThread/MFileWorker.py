import os
import shutil
from qtpy.QtCore import Signal, QThread


# 删除文件夹
class DeleteFolder(QThread):
    """
    删除文件夹
    """
    finished = Signal()
    error = Signal(str)

    def __init__(self, path, parent=None):
        super().__init__(parent)
        self.path = path

    def run(self):
        try:
            shutil.rmtree(self.path)
        except FileNotFoundError:
            self.error.emit("删除失败 环境目录不存在")
        except PermissionError:
            self.error.emit("删除失败 权限不足")
        except OSError as a:
            self.error.emit(a)
        except Exception as e:
            self.error.emit(f"发生错误 {e}")
        # 没有触发异常
        else:
            self.finished.emit()

# 剪切文件夹
class CutFolderThread(QThread):
    """
    剪切文件夹
    """
    finished = Signal()
    error = Signal(str)

    def __init__(self, src_dir, dst_dir, parent=None):
        super().__init__(parent)
        self.src_dir = src_dir
        self.dst_dir = dst_dir

    def run(self):
        try:
            # 整个文件夹移动
            shutil.move(self.src_dir, self.dst_dir)

        except FileNotFoundError:
            self.error.emit("源文件夹不存在")

        except PermissionError:
            self.error.emit("权限不足")

        except OSError as e:
            self.error.emit(f"移动失败 {e}")

        except Exception as e:
            self.error.emit(f"发生错误 {e}")

        # 没有异常
        else:
            self.finished.emit()

