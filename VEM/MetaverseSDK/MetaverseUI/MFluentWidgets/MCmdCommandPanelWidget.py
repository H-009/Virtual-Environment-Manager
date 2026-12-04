import os
import sys
import re
from qtpy.QtCore import QProcess, Qt
from qtpy.QtGui import QFont, QTextCharFormat, QColor, QSyntaxHighlighter
from qtpy.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout
from qfluentwidgets import (
    PlainTextEdit, LineEdit,ToolButton, FluentIcon, SimpleCardWidget
)


# ----------------- 语法高亮器 ----------------- #
class CmdHighlighter(QSyntaxHighlighter):
    def __init__(self, parent):
        super().__init__(parent)

        self._formats = {}

        cmd_fmt = QTextCharFormat()
        cmd_fmt.setForeground(QColor("#67c23a"))
        cmd_fmt.setFontWeight(QFont.Bold)
        self._formats["cmd"] = cmd_fmt

        model_cmd_fmt = QTextCharFormat()
        model_cmd_fmt.setForeground(QColor("#409eff"))
        model_cmd_fmt.setFontWeight(QFont.Bold)
        self._formats["model_cmd"] = model_cmd_fmt

        warn_close_fmt = QTextCharFormat()
        warn_close_fmt.setForeground(QColor("#e6a23c"))
        self._formats["close"] = warn_close_fmt

        err_fmt = QTextCharFormat()
        err_fmt.setForeground(QColor("#ff6b6b"))
        self._formats["error"] = err_fmt

        warn_fmt = QTextCharFormat()
        warn_fmt.setForeground(QColor("#ffa500"))
        self._formats["warn"] = warn_fmt

        exit_fmt = QTextCharFormat()
        exit_fmt.setForeground(QColor("#909399"))
        self._formats["exit"] = exit_fmt

        normal_fmt = QTextCharFormat()
        self._formats["normal"] = normal_fmt

        self._ERROR_RE = re.compile(r"^\s*(error|fatal|拒绝|失败)\s*[:：]", re.IGNORECASE)
        self._WARN_RE = re.compile(r"^\s*(warn|warning|警告)\s*[:：]", re.IGNORECASE)

    def highlightBlock(self, text: str):
        if text.startswith(">"):
            self.setFormat(0, len(text), self._formats["normal"])
            self.setFormat(0, 1, self._formats["cmd"])

        elif re.match(r"^\w+>", text):
            self.setFormat(0, len(text), self._formats["normal"])
            m = re.match(r"(\w+>)", text)
            if m:
                self.setFormat(0, len(m.group(1)), self._formats["model_cmd"])

        elif text.startswith("[previous process closed]"):
            self.setFormat(0, len(text), self._formats["close"])

        elif text.startswith("[process exited"):
            self.setFormat(0, len(text), self._formats["exit"])

        elif text.startswith("[exe not found]"):
            self.setFormat(0, len(text), self._formats["error"])

        elif text.startswith("[command undefined]"):
            self.setFormat(0, len(text), self._formats["error"])

        elif text.startswith("[process error]"):
            self.setFormat(0, len(text), self._formats["error"])

        elif self._ERROR_RE.match(text):
            self.setFormat(0, len(text), self._formats["error"])

        elif self._WARN_RE.match(text):
            self.setFormat(0, len(text), self._formats["warn"])

        else:
            self.setFormat(0, len(text), self._formats["normal"])


# ----------------- 主面板 ----------------- #
class CmdCommandPanel(QWidget):
    def __init__(self, model_name: str = "Unknown", commands: dict = None):
        super().__init__()

        self._model_name = model_name
        self.command_model = None

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        card = SimpleCardWidget(self)
        self.vbox = QVBoxLayout()
        card.setLayout(self.vbox)
        root.addWidget(card, 1)

        self.output = PlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setFont(QFont("Consolas", 10))
        self.output.setUndoRedoEnabled(False)

        self.highlighter = CmdHighlighter(self.output.document())
        self.append_text("CMD Command Panel\n\n")

        self.bar = QHBoxLayout()

        self.input = LineEdit()
        self.input.setPlaceholderText("input command")
        self.input.returnPressed.connect(self.run_cmd)

        self.run_btn = ToolButton(FluentIcon.SEND)
        self.run_btn.clicked.connect(self.run_cmd)

        self.bar.addWidget(self.input)
        self.bar.addWidget(self.run_btn)

        self.vbox.addWidget(self.output)
        self.vbox.addLayout(self.bar)

        self.proc = QProcess(self)
        self.proc.setProcessChannelMode(QProcess.MergedChannels)
        self.proc.readyRead.connect(self.on_output)
        self.proc.finished.connect(self.on_finished)
        self.proc.errorOccurred.connect(self.on_error)

        self.history = []
        self.hist_idx = -1

        if commands is not None:
            self.set_command_model(commands)

    # ---------------- 命令模型 ---------------- #
    def set_command_model(self, commands: dict):
        self.command_model = commands

    # ---------------- 输出 ---------------- #
    def append_text(self, text: str):
        at_bottom = (
            self.output.verticalScrollBar().value()
            == self.output.verticalScrollBar().maximum()
        )

        self.output.moveCursor(self.output.textCursor().End)
        self.output.insertPlainText(text)

        if at_bottom:
            self.output.verticalScrollBar().setValue(
                self.output.verticalScrollBar().maximum()
            )

    def on_output(self):
        try:
            raw = self.proc.readAll().data().decode("gbk", errors="replace")
        except Exception as e:
            print("decode failed:", e)
            return

        text = raw.replace("\r\n", "\n").replace("\r", "\n")
        self.append_text(text)

    def on_finished(self, code, status):
        self.append_text(f"\n[process exited code={code}]\n")

    def on_error(self, error):
        # 主动关闭导致的 Crashed，不显示
        if error == QProcess.Crashed:
            return
        self.append_text(f"\n{self.proc.errorString()}\n\n")
        self.append_text(f"[process error]\n")

    # ---------------- 命令执行 ---------------- #
    def run_cmd(self):
        cmd = self.input.text().strip()
        if not cmd:
            return

        if self.proc.state() == QProcess.Running:
            self.append_text("\n[previous process closed]")
            self.proc.close()
            self.proc.waitForFinished(3000)
            self.proc.kill()

        self.history.append(cmd)
        self.hist_idx = len(self.history)

        if self.command_model:
            self.append_text(f"{self._model_name}> {cmd}\n")
        else:
            self.append_text(f"> {cmd}\n")

        if self.command_model:
            parts = cmd.split()
            if not parts:
                return

            cmd_name = parts[0]
            cmd_args = parts[1:]

            exe_path = None
            cmd_name_lower = cmd_name.lower()
            for key, value in self.command_model.items():
                if key.lower() == cmd_name_lower:
                    exe_path = value
                    break

            if exe_path is None:
                self.append_text("[command undefined]\n\n")
                self.input.clear()
                return

            if not os.path.isfile(exe_path):
                self.append_text("[exe not found]\n\n")
                self.input.clear()
                return

            self.proc.start(exe_path, cmd_args)

        else:
            self.proc.start("cmd", ["/c", cmd])

        self.input.clear()

    # ---------------- 历史命令 ---------------- #
    def keyPressEvent(self, e):
        if e.key() == Qt.Key_Up:
            if self.history and self.hist_idx > 0:
                self.hist_idx -= 1
                self.input.setText(self.history[self.hist_idx])
                self.input.setCursorPosition(len(self.history[self.hist_idx]))

        elif e.key() == Qt.Key_Down:
            if self.history and self.hist_idx < len(self.history) - 1:
                self.hist_idx += 1
                self.input.setText(self.history[self.hist_idx])
                self.input.setCursorPosition(len(self.history[self.hist_idx]))
            else:
                self.hist_idx = len(self.history)
                self.input.clear()

        else:
            super().keyPressEvent(e)

    # ---------------- 行数限制 ---------------- #
    def setMaximumBlockCount(self, l):
        self.output.document().setMaximumBlockCount(l)

    # ---------------- 清屏 ---------------- #
    def clear_output(self):
        """清空输出区域，外部调用"""
        self.output.clear()
        self.append_text("CMD Command Panel\n\n")