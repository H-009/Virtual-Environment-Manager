import os
from qtpy.QtCore import Signal,QThread


# 文件搜索
class FileSearch(QThread):
    """
    高性能文件夹搜索线程
    """

    # 搜索完成 返回路径列表
    finished_signal = Signal(list)
    # 单个结果信号 边搜边返回
    result_signal = Signal(str)
    # 错误信号
    error_signal = Signal(str)
    # 当前正在遍历的目录
    scanning_dir_signal = Signal(str)

    def __init__(self, root_dir: str, filename: str,parent=None):
        super().__init__(parent)
        self.root_dir = root_dir
        self.filename = filename
        self._is_running = True

    def run(self):
        result_paths = []

        try:
            self._scan(self.root_dir, result_paths)
        except Exception as e:
            self.error_signal.emit(str(e))
        finally:
            # 无论正常完成还是取消，都返回已搜到的结果
            self.finished_signal.emit(result_paths)

    def _scan(self, path: str, result_paths: list):
        if not self._is_running:
            return
        self.scanning_dir_signal.emit(path)
        try:
            with os.scandir(path) as it:
                for entry in it:
                    if not self._is_running:
                        return
                    if entry.is_file(follow_symlinks=False):
                        if entry.name == self.filename:
                            # entry.path 已基于正确 root_dir，不会再丢 \
                            full_path = os.path.normpath(entry.path)
                            result_paths.append(full_path)
                            self.result_signal.emit(full_path)
                    elif entry.is_dir(follow_symlinks=False):
                        self._scan(entry.path, result_paths)
        except (PermissionError, OSError):
            pass

    def cancel(self):
        """取消搜索"""
        self._is_running = False