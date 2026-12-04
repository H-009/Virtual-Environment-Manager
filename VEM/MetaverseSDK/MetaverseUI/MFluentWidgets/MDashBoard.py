from qtpy.QtWidgets import QWidget
from qtpy.QtGui import (
    QPainter, QPen, QBrush, QColor, QFont, QPolygonF,
)
from qtpy.QtCore import (
    Qt, QPointF, QRectF, Property, QPropertyAnimation,
    Signal, QEasingCurve, QSequentialAnimationGroup,
    QParallelAnimationGroup, QPauseAnimation, QEvent,
)
from qfluentwidgets import isDarkTheme


# 仪表盘基类
class DashboardBase(QWidget):
    OFF = 0
    BOOTING = 1
    SELF_CHECK = 2
    ON = 3
    SHUTTING_DOWN = 4

    valueChanged = Signal(float)
    bootFinished = Signal()
    shutdownFinished = Signal()

    # ========================================================
    # 颜色配置 - 外环（明暗双色）
    # ========================================================
    # 暗色 - 亮态
    _DARK_POINTER = QColor(0, 255, 150)
    _DARK_RING_BG = QColor(68, 68, 68)
    _DARK_TEXT = QColor(255, 255, 255)
    _DARK_SUB_TEXT = QColor(160, 170, 190)
    _DARK_UNIT = QColor(120, 130, 150)
    _DARK_CENTER_DOT = QColor(30, 30, 30)
    _DARK_TICK = QColor(120, 130, 150)
    # 亮色 - 亮态
    _LIGHT_POINTER = QColor(0, 180, 100)
    _LIGHT_RING_BG = QColor(214, 216, 218)
    _LIGHT_TEXT = QColor(30, 30, 30)
    _LIGHT_SUB_TEXT = QColor(100, 110, 130)
    _LIGHT_UNIT = QColor(130, 140, 160)
    _LIGHT_CENTER_DOT = QColor(30, 30, 30)
    _LIGHT_TICK = QColor(140, 150, 170)
    # 暗色 - 灰态
    _DARK_OFF_POINTER = QColor(55, 65, 75)
    _DARK_OFF_RING = QColor(35, 40, 48)
    _DARK_OFF_TEXT = QColor(70, 80, 90)
    _DARK_OFF_SUB_TEXT = QColor(55, 62, 70)
    _DARK_OFF_UNIT = QColor(50, 58, 66)
    _DARK_OFF_CENTER_DOT = QColor(55, 62, 70)
    _DARK_OFF_TICK = QColor(52, 60, 70)
    # 亮色 - 灰态
    _LIGHT_OFF_POINTER = QColor(200, 205, 210)
    _LIGHT_OFF_RING = QColor(220, 225, 230)
    _LIGHT_OFF_TEXT = QColor(180, 185, 190)
    _LIGHT_OFF_SUB_TEXT = QColor(190, 195, 200)
    _LIGHT_OFF_UNIT = QColor(195, 200, 205)
    _LIGHT_OFF_CENTER_DOT = QColor(200, 205, 210)
    _LIGHT_OFF_TICK = QColor(200, 205, 210)

    # ========================================================
    # 颜色配置 - 内环（明暗双色）
    # ========================================================
    # 暗色
    _DARK_INNER = QColor(255, 180, 0)
    _DARK_INNER_BG = QColor(68, 68, 68)
    _DARK_INNER_TEXT = QColor(255, 220, 100)
    _DARK_INNER_LABEL = QColor(255, 180, 0)
    _DARK_INNER_TICK = QColor(100, 110, 130)
    _DARK_OFF_INNER = QColor(50, 55, 62)
    _DARK_OFF_INNER_BG = QColor(30, 35, 42)
    _DARK_OFF_INNER_TEXT = QColor(60, 68, 75)
    _DARK_OFF_INNER_LABEL = QColor(55, 62, 68)
    _DARK_OFF_INNER_TICK = QColor(48, 55, 64)
    # 亮色
    _LIGHT_INNER = QColor(220, 120, 0)
    _LIGHT_INNER_BG = QColor(214, 216, 218)
    _LIGHT_INNER_TEXT = QColor(200, 140, 0)
    _LIGHT_INNER_LABEL = QColor(220, 120, 0)
    _LIGHT_INNER_TICK = QColor(160, 170, 185)
    _LIGHT_OFF_INNER = QColor(205, 210, 215)
    _LIGHT_OFF_INNER_BG = QColor(225, 230, 235)
    _LIGHT_OFF_INNER_TEXT = QColor(195, 200, 205)
    _LIGHT_OFF_INNER_LABEL = QColor(200, 205, 210)
    _LIGHT_OFF_INNER_TICK = QColor(205, 210, 215)

    # ========================================================
    # 取色方法
    # ========================================================
    @classmethod
    def _get_outer_colors(cls, is_dark=True):
        if is_dark:
            return {
                'pointer': cls._DARK_POINTER, 'ring_bg': cls._DARK_RING_BG,
                'text': cls._DARK_TEXT, 'sub_text': cls._DARK_SUB_TEXT,
                'unit': cls._DARK_UNIT, 'center_dot': cls._DARK_CENTER_DOT,
                'tick': cls._DARK_TICK,
                'off_pointer': cls._DARK_OFF_POINTER, 'off_ring': cls._DARK_OFF_RING,
                'off_text': cls._DARK_OFF_TEXT, 'off_sub_text': cls._DARK_OFF_SUB_TEXT,
                'off_unit': cls._DARK_OFF_UNIT, 'off_center_dot': cls._DARK_OFF_CENTER_DOT,
                'off_tick': cls._DARK_OFF_TICK,
            }
        else:
            return {
                'pointer': cls._LIGHT_POINTER, 'ring_bg': cls._LIGHT_RING_BG,
                'text': cls._LIGHT_TEXT, 'sub_text': cls._LIGHT_SUB_TEXT,
                'unit': cls._LIGHT_UNIT, 'center_dot': cls._LIGHT_CENTER_DOT,
                'tick': cls._LIGHT_TICK,
                'off_pointer': cls._LIGHT_OFF_POINTER, 'off_ring': cls._LIGHT_OFF_RING,
                'off_text': cls._LIGHT_OFF_TEXT, 'off_sub_text': cls._LIGHT_OFF_SUB_TEXT,
                'off_unit': cls._LIGHT_OFF_UNIT, 'off_center_dot': cls._LIGHT_OFF_CENTER_DOT,
                'off_tick': cls._LIGHT_OFF_TICK,
            }

    @classmethod
    def _get_inner_colors(cls, is_dark=True):
        if is_dark:
            return {
                'inner': cls._DARK_INNER, 'inner_bg': cls._DARK_INNER_BG,
                'inner_text': cls._DARK_INNER_TEXT, 'inner_label': cls._DARK_INNER_LABEL,
                'inner_tick': cls._DARK_INNER_TICK,
                'off_inner': cls._DARK_OFF_INNER, 'off_inner_bg': cls._DARK_OFF_INNER_BG,
                'off_inner_text': cls._DARK_OFF_INNER_TEXT, 'off_inner_label': cls._DARK_OFF_INNER_LABEL,
                'off_inner_tick': cls._DARK_OFF_INNER_TICK,
            }
        else:
            return {
                'inner': cls._LIGHT_INNER, 'inner_bg': cls._LIGHT_INNER_BG,
                'inner_text': cls._LIGHT_INNER_TEXT, 'inner_label': cls._LIGHT_INNER_LABEL,
                'inner_tick': cls._LIGHT_INNER_TICK,
                'off_inner': cls._LIGHT_OFF_INNER, 'off_inner_bg': cls._LIGHT_OFF_INNER_BG,
                'off_inner_text': cls._LIGHT_OFF_INNER_TEXT, 'off_inner_label': cls._LIGHT_OFF_INNER_LABEL,
                'off_inner_tick': cls._LIGHT_OFF_INNER_TICK,
            }

    # ========================================================
    # 构造
    # ========================================================
    @staticmethod
    def blend_color(c1, c2, ratio):
        ratio = max(0.0, min(1.0, ratio))
        r = int(c1.red() + (c2.red() - c1.red()) * ratio)
        g = int(c1.green() + (c2.green() - c1.green()) * ratio)
        b = int(c1.blue() + (c2.blue() - c1.blue()) * ratio)
        return QColor(r, g, b)

    def __init__(self, parent=None, title="GAUGE", unit=""):
        super().__init__(parent)
        self._title = title
        self._unit = unit
        self._value = 0.0
        self._min = 0.0
        self._max = 100.0
        self._angle_start = 225
        self._angle_span = 270
        self._ring_width = 6

        # ---- 主题 ----
        self._is_dark = isDarkTheme()
        self._custom_pointer_color = None
        self._update_theme_colors()

        # ---- 电源状态 ----
        self._state = DashboardBase.OFF
        self._boot_done = False
        self._ptr_ratio = 0.0
        self._ring_ratio = 0.0
        self._pending_value = 0.0
        self._restore_value = 0.0
        self._boot_target_value = 0.0
        self._restore_anim_once = False
        self._post_restore_once = False

        self.setMinimumSize(280, 260)

        # ---- 数值动画 ----
        self._anim = QPropertyAnimation(self, b"value")
        self._anim.setDuration(400)
        self._anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        self._anim.finished.connect(self._on_anim_finished)

        # ---- 自检 ----
        self._self_checking = False
        self._seq_anim = QSequentialAnimationGroup(self)
        self._anim_up = QPropertyAnimation(self, b"value")
        self._anim_up.setDuration(1200)
        self._anim_up.setEasingCurve(QEasingCurve.Type.OutQuart)
        self._anim_down = QPropertyAnimation(self, b"value")
        self._anim_down.setDuration(2500)
        self._anim_down.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self._seq_anim.addAnimation(self._anim_up)
        self._seq_anim.addAnimation(self._anim_down)
        self._seq_anim.finished.connect(self._on_self_check_done)

        # ---- 开机序列 ----
        self._boot_seq = QSequentialAnimationGroup(self)
        self._boot_ptr_light = QPropertyAnimation(self, b"ptr_ratio")
        self._boot_ptr_light.setDuration(300)
        self._boot_ptr_light.setStartValue(0.0)
        self._boot_ptr_light.setEndValue(1.0)
        self._boot_ptr_light.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self._boot_ring_light = QPropertyAnimation(self, b"ring_ratio")
        self._boot_ring_light.setDuration(300)
        self._boot_ring_light.setStartValue(0.0)
        self._boot_ring_light.setEndValue(1.0)
        self._boot_ring_light.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self._boot_pause = QPauseAnimation(200)
        self._boot_seq.addAnimation(self._boot_ptr_light)
        self._boot_seq.addAnimation(self._boot_ring_light)
        self._boot_seq.addAnimation(self._boot_pause)
        self._boot_seq.finished.connect(self._on_boot_finished)

        # ---- 关机 ----
        self._shutdown_ptr_dim = QPropertyAnimation(self, b"ptr_ratio")
        self._shutdown_ptr_dim.setDuration(400)
        self._shutdown_ptr_dim.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self._shutdown_ring_dim = QPropertyAnimation(self, b"ring_ratio")
        self._shutdown_ring_dim.setDuration(400)
        self._shutdown_ring_dim.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self._shutdown_ptr = QPropertyAnimation(self, b"value")
        self._shutdown_ptr.setDuration(600)
        self._shutdown_ptr.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self._shutdown_group = QParallelAnimationGroup(self)
        self._shutdown_group.addAnimation(self._shutdown_ptr_dim)
        self._shutdown_group.addAnimation(self._shutdown_ring_dim)
        self._shutdown_group.addAnimation(self._shutdown_ptr)
        self._shutdown_group.finished.connect(self._on_shutdown_animation_done)

    # ==================== 主题 ====================
    def _update_theme_colors(self):
        colors = self._get_outer_colors(self._is_dark)
        if self._custom_pointer_color is None:
            self._pointer_color = colors['pointer']
        self._ring_bg_color = colors['ring_bg']
        self._text_color = colors['text']
        self._sub_text_color = colors['sub_text']
        self._unit_color = colors['unit']
        self._center_dot_color = colors['center_dot']
        self._tick_color = colors['tick']
        self._off_pointer_color = colors['off_pointer']
        self._off_ring_color = colors['off_ring']
        self._off_text_color = colors['off_text']
        self._off_sub_text_color = colors['off_sub_text']
        self._off_unit_color = colors['off_unit']
        self._off_center_dot_color = colors['off_center_dot']
        self._off_tick_color = colors['off_tick']

    def _update_inner_theme_colors(self):
        colors = self._get_inner_colors(self._is_dark)
        if getattr(self, '_custom_inner_color', None) is None:
            self._inner_color = colors['inner']
        self._inner_bg_color = colors['inner_bg']
        self._inner_text_color = colors['inner_text']
        self._inner_label_color = colors['inner_label']
        self._inner_tick_color = colors['inner_tick']
        self._off_inner_color = colors['off_inner']
        self._off_inner_bg_color = colors['off_inner_bg']
        self._off_inner_text_color = colors['off_inner_text']
        self._off_inner_label_color = colors['off_inner_label']
        self._off_inner_tick_color = colors['off_inner_tick']

    def _check_theme_change(self):
        new_dark = isDarkTheme()
        if new_dark != self._is_dark:
            self._is_dark = new_dark
            self._update_theme_colors()
            self._update_inner_theme_colors()
            self.update()

    def event(self, e):
        """监听 QFluentWidgets 主题变化事件"""
        if e.type() == QEvent.Type(171):
            new_dark = isDarkTheme()
            if new_dark != self._is_dark:
                self._is_dark = new_dark
                self._update_theme_colors()
                self._update_inner_theme_colors()
                self.update()
        return super().event(e)

    def paintEvent(self, event):
        self._check_theme_change()
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing, True)
        p.setRenderHint(QPainter.TextAntialiasing, True)
        p.setRenderHint(QPainter.SmoothPixmapTransform, True)
        self.do_paint(p)

    # ==================== Qt 属性 ====================
    def get_value(self): return self._value
    def set_value(self, val):
        val = max(self._min, min(self._max, val))
        if val != self._value:
            self._value = val
            self.valueChanged.emit(val)
            self.update()
    value = Property(float, get_value, set_value)

    def get_ptr_ratio(self): return self._ptr_ratio
    def set_ptr_ratio(self, v):
        self._ptr_ratio = max(0.0, min(1.0, v))
        self.update()
    ptr_ratio = Property(float, get_ptr_ratio, set_ptr_ratio)

    def get_ring_ratio(self): return self._ring_ratio
    def set_ring_ratio(self, v):
        self._ring_ratio = max(0.0, min(1.0, v))
        self.update()
    ring_ratio = Property(float, get_ring_ratio, set_ring_ratio)

    # ==================== 颜色访问器 ====================
    def c_pointer(self): return self.blend_color(self._off_pointer_color, self._pointer_color, self._ptr_ratio)
    def c_ring_bg(self): return self.blend_color(self._off_ring_color, self._ring_bg_color, self._ring_ratio)
    def c_text(self): return self.blend_color(self._off_text_color, self._text_color, self._ring_ratio)
    def c_sub_text(self): return self.blend_color(self._off_sub_text_color, self._sub_text_color, self._ring_ratio)
    def c_unit(self): return self.blend_color(self._off_unit_color, self._unit_color, self._ring_ratio)
    def c_center_dot(self): return self.blend_color(self._off_center_dot_color, self._center_dot_color, self._ring_ratio)
    def c_tick(self): return self.blend_color(self._off_tick_color, self._tick_color, self._ring_ratio)

    # ==================== 几何参数 ====================
    def get_paint_params(self):
        rect = self.rect()
        cx = rect.center().x()
        cy = rect.center().y() + 5
        r = min(rect.width(), rect.height()) * 0.38
        ratio = (self._value - self._min) / (self._max - self._min) if (self._max - self._min) != 0 else 0
        return QPointF(cx, cy), r, ratio

    def is_off(self):
        return self._state == DashboardBase.OFF

    def draw_arc(self, p, center, radius, color, width, angle_start, angle_span, val_start, val_end):
        p.save()
        p.setPen(QPen(color, width, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        rect = QRectF(center.x() - radius, center.y() - radius, radius * 2, radius * 2)
        a_start = angle_start + (val_start / 100.0) * angle_span
        a_end = angle_start + (val_end / 100.0) * angle_span
        span = a_end - a_start
        p.drawArc(rect, int(a_start * 16), int(-span * 16))
        p.restore()

    # ==================== 电源控制 ====================
    def power_on(self):
        if self._state != DashboardBase.OFF: return
        self._state = DashboardBase.BOOTING
        self._boot_done = False
        self._self_checking = False
        self._stop_all_animations()
        self._reset_common_state()
        self.update()
        self._boot_seq.start()

    def power_off(self):
        if self._state == DashboardBase.OFF or self._state == DashboardBase.SHUTTING_DOWN: return
        self._state = DashboardBase.SHUTTING_DOWN
        self._boot_done = False
        self._self_checking = False
        self._stop_all_animations()
        self._shutdown_ptr_dim.setStartValue(self._ptr_ratio)
        self._shutdown_ptr_dim.setEndValue(0.0)
        self._shutdown_ring_dim.setStartValue(self._ring_ratio)
        self._shutdown_ring_dim.setEndValue(0.0)
        self._shutdown_ptr.setStartValue(self._value)
        self._shutdown_ptr.setEndValue(0.0)
        self._shutdown_group.start()

    def is_powered_on(self):
        return self._state in (DashboardBase.ON, DashboardBase.SELF_CHECK, DashboardBase.BOOTING)

    def _stop_all_animations(self):
        self._seq_anim.stop()
        self._anim.stop()
        self._boot_seq.stop()
        self._shutdown_group.stop()

    def _reset_common_state(self):
        self._value = 0.0
        self._ptr_ratio = 0.0
        self._ring_ratio = 0.0
        self._pending_value = 0.0
        self._restore_value = 0.0
        self._boot_target_value = 0.0
        self._restore_anim_once = False
        self._post_restore_once = False

    # ==================== 回调 ====================
    def _on_boot_finished(self):
        self._state = DashboardBase.ON
        self._boot_done = True
        self.bootFinished.emit()
        self.self_check()

    def _on_shutdown_animation_done(self):
        self._value = 0.0
        self._ptr_ratio = 0.0
        self._ring_ratio = 0.0
        self._state = DashboardBase.OFF
        self._restore_anim_once = False
        self._post_restore_once = False
        self.update()
        self.shutdownFinished.emit()

    def _on_self_check_done(self):
        self._self_checking = False
        self._anim.stop()
        self._anim.setDuration(300)
        self._anim.setStartValue(0.0)
        self._anim.setEndValue(0.0)
        self._restore_anim_once = True
        self._post_restore_once = False
        self._anim.start()
        self._check_all_ready()

    def _on_anim_finished(self):
        if self._restore_anim_once:
            self._restore_anim_once = False
            self._anim.setDuration(400)
            self._post_restore_once = True
            self._finish_restore()
        if self._post_restore_once:
            self._post_restore_once = False
            self._pending_value = 0.0

    def _finish_restore(self):
        self._pending_value = 0.0

    def _check_all_ready(self):
        if not getattr(self, '_self_checking', False):
            self._state = DashboardBase.ON

    def setValue(self, val):
        if self._state != DashboardBase.ON or getattr(self, '_self_checking', False): return
        self._pending_value = val
        self._anim.stop()
        self._anim.setStartValue(self._value)
        self._anim.setEndValue(val)
        self._anim.start()

    def setInstantValue(self, val):
        if self._state != DashboardBase.ON or getattr(self, '_self_checking', False): return
        self._pending_value = val
        self.set_value(val)

    def self_check(self):
        if self._state != DashboardBase.ON or getattr(self, '_self_checking', False): return
        self._self_checking = True
        self._state = DashboardBase.SELF_CHECK
        self._anim.stop()
        self._anim_up.setStartValue(0.0)
        self._anim_up.setEndValue(100.0)
        self._anim_down.setStartValue(100.0)
        self._anim_down.setEndValue(0.0)
        self._seq_anim.start()

    # ==================== 颜色设置 ====================
    def setPointerColor(self, color):
        self._custom_pointer_color = QColor(color)
        self._pointer_color = QColor(color)
        self.update()

    def resetPointerColor(self):
        self._custom_pointer_color = None
        self._update_theme_colors()
        self.update()

    def do_paint(self, p):
        pass

# 单环仪表盘
class SingleRingDashBoard(DashboardBase):
    def __init__(self, parent=None, title="FAN", unit="RPM"):
        super().__init__(parent, title=title, unit=unit)

    def do_paint(self, p):
        center, r, ratio = self.get_paint_params()
        is_off = self.is_off()
        cx, cy = center.x(), center.y()

        self.draw_arc(p, center, r, self.c_ring_bg(), self._ring_width,
                      self._angle_start, self._angle_span, 0, 100)
        if ratio > 0:
            self.draw_arc(p, center, r, self.c_pointer(), self._ring_width,
                          self._angle_start, self._angle_span, 0, ratio * 100)

        p.save()
        p.translate(cx, cy)
        tick_outer = r - self._ring_width - 1
        tick_inner_short = tick_outer - 4
        tick_inner_long = tick_outer - 8
        for i in range(0, 101, 5):
            angle = self._angle_start + (i / 100.0) * self._angle_span
            p.save()
            p.rotate(angle)
            is_major = (i % 10 == 0)
            p.setPen(QPen(self.c_tick(), 1.5 if is_major else 1))
            t_inner = tick_inner_long if is_major else tick_inner_short
            p.drawLine(QPointF(0, -tick_outer), QPointF(0, -t_inner))
            p.restore()
        p.restore()

        p.setPen(self.c_sub_text())
        p.setFont(QFont("Segoe UI", 8))
        p.drawText(QRectF(cx - 50, cy + 15, 100, 16), Qt.Alignment.AlignCenter, self._title)
        p.setPen(self.c_text())
        p.setFont(QFont("Segoe UI", 28, QFont.Bold))
        val_text = f"{self._value:.0f}" if not is_off else "0"
        p.drawText(QRectF(cx - 50, cy + 30, 100, 35), Qt.Alignment.AlignCenter, val_text)
        p.setPen(self.c_unit())
        p.setFont(QFont("Segoe UI", 9))
        p.drawText(QRectF(cx - 50, cy + 62, 100, 16), Qt.Alignment.AlignCenter, self._unit)

        p.save()
        p.translate(cx, cy)
        pointer_angle = self._angle_start + ratio * self._angle_span
        p.rotate(pointer_angle)
        p.setPen(Qt.PenStyle.NoPen)
        if self._ptr_ratio > 0.3:
            shadow_color = self.blend_color(self._off_ring_color, QColor(0, 0, 0), self._ptr_ratio)
            shadow_color.setAlpha(60)
            p.setBrush(QBrush(shadow_color))
            p.drawPolygon(QPolygonF([QPointF(0, -r + 6), QPointF(-4, 2), QPointF(0, 14), QPointF(4, 2)]))
        p.setBrush(QBrush(self.c_pointer()))
        p.drawPolygon(QPolygonF([QPointF(0, -r + 2), QPointF(-5, 0), QPointF(0, 16), QPointF(5, 0)]))
        p.setBrush(QBrush(self.c_center_dot()))
        p.drawEllipse(QPointF(0, 0), 5, 5)
        p.restore()

# 双环仪表盘
class DualRingDashBoard(DashboardBase):
    innerValueChanged = Signal(float)

    def __init__(self, parent=None, title="CPU", unit="%",
                 inner_title="TEMP", inner_unit="℃", inner_max=100):
        super().__init__(parent, title=title, unit=unit)
        self._inner_title = inner_title
        self._inner_unit = inner_unit
        self._inner_value = 0.0
        self._inner_max = inner_max
        self._inner_min = 0.0
        self._inner_angle_start = 225
        self._inner_angle_span = 270
        self._inner_ring_width = 3

        self._custom_inner_color = None
        self._update_inner_theme_colors()

        self._inner_self_checking = False
        self._inner_restore_anim_once = False
        self._inner_post_restore_once = False
        self._pending_inner_value = 0.0
        self._restore_inner_value = 0.0

        self._inner_anim = QPropertyAnimation(self, b"inner_value")
        self._inner_anim.setDuration(400)
        self._inner_anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        self._inner_anim.finished.connect(self._on_inner_anim_finished)

        self._inner_seq_anim = QSequentialAnimationGroup(self)
        self._inner_anim_up = QPropertyAnimation(self, b"inner_value")
        self._inner_anim_up.setDuration(1200)
        self._inner_anim_up.setEasingCurve(QEasingCurve.Type.OutQuart)
        self._inner_anim_down = QPropertyAnimation(self, b"inner_value")
        self._inner_anim_down.setDuration(2500)
        self._inner_anim_down.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self._inner_seq_anim.addAnimation(self._inner_anim_up)
        self._inner_seq_anim.addAnimation(self._inner_anim_down)
        self._inner_seq_anim.finished.connect(self._on_inner_self_check_done)

        self._shutdown_inner = QPropertyAnimation(self, b"inner_value")
        self._shutdown_inner.setDuration(600)
        self._shutdown_inner.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self._shutdown_group.addAnimation(self._shutdown_inner)

    # ==================== 内环属性 ====================
    def get_inner_value(self): return self._inner_value
    def set_inner_value(self, val):
        val = max(self._inner_min, min(self._inner_max, val))
        if val != self._inner_value:
            self._inner_value = val
            self.update()
    inner_value = Property(float, get_inner_value, set_inner_value)

    def c_inner(self): return self.blend_color(self._off_inner_color, self._inner_color, self._ptr_ratio)
    def c_inner_bg(self): return self.blend_color(self._off_inner_bg_color, self._inner_bg_color, self._ring_ratio)
    def c_inner_text(self): return self.blend_color(self._off_inner_text_color, self._inner_text_color, self._ring_ratio)
    def c_inner_label(self): return self.blend_color(self._off_inner_label_color, self._inner_label_color, self._ring_ratio)
    def c_inner_tick(self): return self.blend_color(self._off_inner_tick_color, self._inner_tick_color, self._ring_ratio)

    # ==================== 动画控制 ====================
    def _stop_all_animations(self):
        super()._stop_all_animations()
        self._inner_seq_anim.stop()
        self._inner_anim.stop()

    def _reset_common_state(self):
        super()._reset_common_state()
        self._inner_value = 0.0
        self._pending_inner_value = 0.0
        self._restore_inner_value = 0.0
        self._inner_self_checking = False
        self._inner_restore_anim_once = False
        self._inner_post_restore_once = False

    def power_off(self):
        if self._state == DashboardBase.OFF or self._state == DashboardBase.SHUTTING_DOWN: return
        self._state = DashboardBase.SHUTTING_DOWN
        self._boot_done = False
        self._self_checking = False
        self._inner_self_checking = False
        self._stop_all_animations()
        self._shutdown_ptr_dim.setStartValue(self._ptr_ratio)
        self._shutdown_ptr_dim.setEndValue(0.0)
        self._shutdown_ring_dim.setStartValue(self._ring_ratio)
        self._shutdown_ring_dim.setEndValue(0.0)
        self._shutdown_ptr.setStartValue(self._value)
        self._shutdown_ptr.setEndValue(0.0)
        self._shutdown_inner.setStartValue(self._inner_value)
        self._shutdown_inner.setEndValue(0.0)
        self._shutdown_group.start()

    def _on_shutdown_animation_done(self):
        super()._on_shutdown_animation_done()
        self._inner_value = 0.0

    def _check_all_ready(self):
        if not self._self_checking and not self._inner_self_checking:
            self._state = DashboardBase.ON

    def _on_inner_self_check_done(self):
        self._inner_self_checking = False
        self._inner_anim.stop()
        self._inner_anim.setDuration(300)
        self._inner_anim.setStartValue(0.0)
        self._inner_anim.setEndValue(0.0)
        self._inner_restore_anim_once = True
        self._inner_post_restore_once = False
        self._inner_anim.start()
        self._check_all_ready()

    def _on_inner_anim_finished(self):
        if self._inner_restore_anim_once:
            self._inner_restore_anim_once = False
            self._inner_anim.setDuration(400)
            self._inner_post_restore_once = True
            self._inner_finish_restore()
        if self._inner_post_restore_once:
            self._inner_post_restore_once = False
            self._pending_inner_value = 0.0

    def _inner_finish_restore(self):
        self._pending_inner_value = 0.0

    def setInnerValue(self, val):
        if self._state != DashboardBase.ON or self._inner_self_checking: return
        self._pending_inner_value = val
        self._inner_anim.stop()
        self._inner_anim.setStartValue(self._inner_value)
        self._inner_anim.setEndValue(val)
        self._inner_anim.start()

    def self_check(self):
        super().self_check()
        if self._inner_self_checking: return
        self._inner_self_checking = True
        self._inner_anim_up.setStartValue(0.0)
        self._inner_anim_up.setEndValue(self._inner_max)
        self._inner_anim_down.setStartValue(self._inner_max)
        self._inner_anim_down.setEndValue(0.0)
        self._inner_seq_anim.start()

    # ==================== 内环颜色设置 ====================
    def setInnerColor(self, color):
        self._custom_inner_color = QColor(color)
        self._inner_color = QColor(color)
        self.update()

    def resetInnerColor(self):
        self._custom_inner_color = None
        self._update_inner_theme_colors()
        self.update()

    # ==================== 绘制 ====================
    def do_paint(self, p):
        center, r, ratio = self.get_paint_params()
        is_off = self.is_off()
        cx, cy = center.x(), center.y()
        inner_r = r - self._ring_width - 28
        inner_ratio = (self._inner_value - self._inner_min) / (self._inner_max - self._inner_min) if (self._inner_max - self._inner_min) != 0 else 0

        self.draw_arc(p, center, r, self.c_ring_bg(), self._ring_width,
                      self._angle_start, self._angle_span, 0, 100)
        if ratio > 0:
            self.draw_arc(p, center, r, self.c_pointer(), self._ring_width,
                          self._angle_start, self._angle_span, 0, ratio * 100)

        p.save()
        p.translate(cx, cy)
        tick_outer = r - self._ring_width - 1
        tick_inner_short = tick_outer - 4
        tick_inner_long = tick_outer - 8
        for i in range(0, 101, 5):
            angle = self._angle_start + (i / 100.0) * self._angle_span
            p.save()
            p.rotate(angle)
            is_major = (i % 10 == 0)
            p.setPen(QPen(self.c_tick(), 1.5 if is_major else 1))
            t_inner = tick_inner_long if is_major else tick_inner_short
            p.drawLine(QPointF(0, -tick_outer), QPointF(0, -t_inner))
            p.restore()
        p.restore()

        self.draw_arc(p, center, inner_r, self.c_inner_bg(), self._inner_ring_width,
                      self._inner_angle_start, self._inner_angle_span, 0, 100)
        if inner_ratio > 0:
            self.draw_arc(p, center, inner_r, self.c_inner(), self._inner_ring_width,
                          self._inner_angle_start, self._inner_angle_span, 0, inner_ratio * 100)

        p.save()
        p.translate(cx, cy)
        inner_tick_r = inner_r - self._inner_ring_width - 1
        for i in range(0, 101, 20):
            angle = self._inner_angle_start + (i / 100.0) * self._inner_angle_span
            p.save()
            p.rotate(angle)
            p.setPen(QPen(self.c_inner_tick(), 1))
            p.drawLine(QPointF(0, -inner_tick_r), QPointF(0, -inner_tick_r + 3))
            p.restore()
        p.restore()

        p.save()
        p.translate(cx, cy)
        inner_pointer_angle = self._inner_angle_start + inner_ratio * self._inner_angle_span
        p.rotate(inner_pointer_angle)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QBrush(self.c_inner()))
        p.drawPolygon(QPolygonF([QPointF(0, -inner_r - 2), QPointF(-2.5, -inner_r + 4), QPointF(2.5, -inner_r + 4)]))
        p.restore()

        p.setPen(self.c_sub_text())
        p.setFont(QFont("Segoe UI", 8))
        p.drawText(QRectF(cx - 50, cy + 15, 100, 16), Qt.Alignment.AlignCenter, self._title)
        p.setPen(self.c_text())
        p.setFont(QFont("Segoe UI", 28, QFont.Bold))
        val_text = f"{self._value:.0f}" if not is_off else "0"
        p.drawText(QRectF(cx - 50, cy + 30, 100, 35), Qt.Alignment.AlignCenter, val_text)
        p.setPen(self.c_unit())
        p.setFont(QFont("Segoe UI", 9))
        p.drawText(QRectF(cx - 50, cy + 62, 100, 16), Qt.Alignment.AlignCenter, self._unit)

        if is_off:
            p.setPen(self._off_inner_label_color)
            p.setFont(QFont("Segoe UI", 6))
            p.drawText(QRectF(cx - 30, cy - inner_r + 6, 60, 12), Qt.Alignment.AlignCenter, self._inner_title)
            p.setPen(self._off_inner_text_color)
            p.setFont(QFont("Segoe UI", 10, QFont.Bold))
            p.drawText(QRectF(cx - 30, cy - inner_r + 16, 60, 16), Qt.Alignment.AlignCenter, "0" + self._inner_unit)
        else:
            p.setPen(self.c_inner_label())
            p.setFont(QFont("Segoe UI", 6))
            p.drawText(QRectF(cx - 30, cy - inner_r + 6, 60, 12), Qt.Alignment.AlignCenter, self._inner_title)
            p.setPen(self.c_inner_text())
            p.setFont(QFont("Segoe UI", 10, QFont.Bold))
            p.drawText(QRectF(cx - 30, cy - inner_r + 16, 60, 16), Qt.Alignment.AlignCenter,
                       f"{self._inner_value:.0f}{self._inner_unit}")

        p.save()
        p.translate(cx, cy)
        pointer_angle = self._angle_start + ratio * self._angle_span
        p.rotate(pointer_angle)
        p.setPen(Qt.PenStyle.NoPen)
        if self._ptr_ratio > 0.3:
            shadow_color = self.blend_color(self._off_ring_color, QColor(0, 0, 0), self._ptr_ratio)
            shadow_color.setAlpha(60)
            p.setBrush(QBrush(shadow_color))
            p.drawPolygon(QPolygonF([QPointF(0, -r + 6), QPointF(-4, 2), QPointF(0, 14), QPointF(4, 2)]))
        p.setBrush(QBrush(self.c_pointer()))
        p.drawPolygon(QPolygonF([QPointF(0, -r + 2), QPointF(-5, 0), QPointF(0, 16), QPointF(5, 0)]))
        p.setBrush(QBrush(self.c_center_dot()))
        p.drawEllipse(QPointF(0, 0), 5, 5)
        p.restore()

# 双内环仪表盘
class DualInnerRingDashBoard(DashboardBase):
    innerLeftValueChanged = Signal(float)
    innerRightValueChanged = Signal(float)

    def __init__(self, parent=None, title="CPU", unit="%",
                 left_title="TEMP", left_unit="℃", left_max=100,
                 right_title="FAN", right_unit="%", right_max=100):
        super().__init__(parent, title=title, unit=unit)

        # ---- 左内环 ----
        self._left_title = left_title
        self._left_unit = left_unit
        self._left_value = 0.0
        self._left_max = left_max
        self._left_min = 0.0
        self._left_ring_width = 4

        # ---- 右内环 ----
        self._right_title = right_title
        self._right_unit = right_unit
        self._right_value = 0.0
        self._right_max = right_max
        self._right_min = 0.0
        self._right_ring_width = 4

        # ---- 内环几何 ----
        self._inner_radius_offset = 26  # 距离外环的距离

        # ---- 颜色 ----
        self._custom_left_color = None
        self._custom_right_color = None
        self._update_inner_theme_colors()

        # ---- 左内环动画 ----
        self._left_self_checking = False
        self._left_restore_anim_once = False
        self._left_post_restore_once = False
        self._pending_left_value = 0.0

        self._left_anim = QPropertyAnimation(self, b"left_value")
        self._left_anim.setDuration(400)
        self._left_anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        self._left_anim.finished.connect(self._on_left_anim_finished)

        self._left_seq_anim = QSequentialAnimationGroup(self)
        self._left_anim_up = QPropertyAnimation(self, b"left_value")
        self._left_anim_up.setDuration(1200)
        self._left_anim_up.setEasingCurve(QEasingCurve.Type.OutQuart)
        self._left_anim_down = QPropertyAnimation(self, b"left_value")
        self._left_anim_down.setDuration(2500)
        self._left_anim_down.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self._left_seq_anim.addAnimation(self._left_anim_up)
        self._left_seq_anim.addAnimation(self._left_anim_down)
        self._left_seq_anim.finished.connect(self._on_left_self_check_done)

        # ---- 右内环动画 ----
        self._right_self_checking = False
        self._right_restore_anim_once = False
        self._right_post_restore_once = False
        self._pending_right_value = 0.0

        self._right_anim = QPropertyAnimation(self, b"right_value")
        self._right_anim.setDuration(400)
        self._right_anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        self._right_anim.finished.connect(self._on_right_anim_finished)

        self._right_seq_anim = QSequentialAnimationGroup(self)
        self._right_anim_up = QPropertyAnimation(self, b"right_value")
        self._right_anim_up.setDuration(1200)
        self._right_anim_up.setEasingCurve(QEasingCurve.Type.OutQuart)
        self._right_anim_down = QPropertyAnimation(self, b"right_value")
        self._right_anim_down.setDuration(2500)
        self._right_anim_down.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self._right_seq_anim.addAnimation(self._right_anim_up)
        self._right_seq_anim.addAnimation(self._right_anim_down)
        self._right_seq_anim.finished.connect(self._on_right_self_check_done)

        # ---- 关机动画 ----
        self._shutdown_left = QPropertyAnimation(self, b"left_value")
        self._shutdown_left.setDuration(600)
        self._shutdown_left.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self._shutdown_right = QPropertyAnimation(self, b"right_value")
        self._shutdown_right.setDuration(600)
        self._shutdown_right.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self._shutdown_group.addAnimation(self._shutdown_left)
        self._shutdown_group.addAnimation(self._shutdown_right)

    # ==================== 左内环属性 ====================
    def get_left_value(self): return self._left_value
    def set_left_value(self, val):
        val = max(self._left_min, min(self._left_max, val))
        if val != self._left_value:
            self._left_value = val
            self.update()
    left_value = Property(float, get_left_value, set_left_value)

    # ==================== 右内环属性 ====================
    def get_right_value(self): return self._right_value
    def set_right_value(self, val):
        val = max(self._right_min, min(self._right_max, val))
        if val != self._right_value:
            self._right_value = val
            self.update()
    right_value = Property(float, get_right_value, set_right_value)

    # ==================== 颜色 ====================
    def _update_inner_theme_colors(self):
        colors = self._get_inner_colors(self._is_dark)
        if self._custom_left_color is None:
            self._left_color = colors['inner']
        if self._custom_right_color is None:
            self._right_color = colors['inner']
        self._left_bg_color = colors['inner_bg']
        self._right_bg_color = colors['inner_bg']
        self._left_text_color = colors['inner_text']
        self._right_text_color = colors['inner_text']
        self._left_label_color = colors['inner_label']
        self._right_label_color = colors['inner_label']
        self._left_tick_color = colors['inner_tick']
        self._right_tick_color = colors['inner_tick']
        # off colors
        self._off_left_color = colors['off_inner']
        self._off_right_color = colors['off_inner']
        self._off_left_bg = colors['off_inner_bg']
        self._off_right_bg = colors['off_inner_bg']
        self._off_left_text = colors['off_inner_text']
        self._off_right_text = colors['off_inner_text']
        self._off_left_label = colors['off_inner_label']
        self._off_right_label = colors['off_inner_label']
        self._off_left_tick = colors['off_inner_tick']
        self._off_right_tick = colors['off_inner_tick']

    def c_left(self): return self.blend_color(self._off_left_color, self._left_color, self._ptr_ratio)
    def c_right(self): return self.blend_color(self._off_right_color, self._right_color, self._ptr_ratio)
    def c_left_bg(self): return self.blend_color(self._off_left_bg, self._left_bg_color, self._ring_ratio)
    def c_right_bg(self): return self.blend_color(self._off_right_bg, self._right_bg_color, self._ring_ratio)
    def c_left_text(self): return self.blend_color(self._off_left_text, self._left_text_color, self._ring_ratio)
    def c_right_text(self): return self.blend_color(self._off_right_text, self._right_text_color, self._ring_ratio)
    def c_left_label(self): return self.blend_color(self._off_left_label, self._left_label_color, self._ring_ratio)
    def c_right_label(self): return self.blend_color(self._off_right_label, self._right_label_color, self._ring_ratio)
    def c_left_tick(self): return self.blend_color(self._off_left_tick, self._left_tick_color, self._ring_ratio)
    def c_right_tick(self): return self.blend_color(self._off_right_tick, self._right_tick_color, self._ring_ratio)

    # ==================== 动画控制 ====================
    def _stop_all_animations(self):
        super()._stop_all_animations()
        self._left_seq_anim.stop()
        self._left_anim.stop()
        self._right_seq_anim.stop()
        self._right_anim.stop()

    def _reset_common_state(self):
        super()._reset_common_state()
        self._left_value = 0.0
        self._right_value = 0.0
        self._pending_left_value = 0.0
        self._pending_right_value = 0.0
        self._left_self_checking = False
        self._right_self_checking = False
        self._left_restore_anim_once = False
        self._right_restore_anim_once = False
        self._left_post_restore_once = False
        self._right_post_restore_once = False

    def power_off(self):
        if self._state == DashboardBase.OFF or self._state == DashboardBase.SHUTTING_DOWN: return
        self._state = DashboardBase.SHUTTING_DOWN
        self._boot_done = False
        self._self_checking = False
        self._left_self_checking = False
        self._right_self_checking = False
        self._stop_all_animations()
        self._shutdown_ptr_dim.setStartValue(self._ptr_ratio)
        self._shutdown_ptr_dim.setEndValue(0.0)
        self._shutdown_ring_dim.setStartValue(self._ring_ratio)
        self._shutdown_ring_dim.setEndValue(0.0)
        self._shutdown_ptr.setStartValue(self._value)
        self._shutdown_ptr.setEndValue(0.0)
        self._shutdown_left.setStartValue(self._left_value)
        self._shutdown_left.setEndValue(0.0)
        self._shutdown_right.setStartValue(self._right_value)
        self._shutdown_right.setEndValue(0.0)
        self._shutdown_group.start()

    def _on_shutdown_animation_done(self):
        super()._on_shutdown_animation_done()
        self._left_value = 0.0
        self._right_value = 0.0

    def _check_all_ready(self):
        if not self._self_checking and not self._left_self_checking and not self._right_self_checking:
            self._state = DashboardBase.ON

    # ---- 左内环回调 ----
    def _on_left_self_check_done(self):
        self._left_self_checking = False
        self._left_anim.stop()
        self._left_anim.setDuration(300)
        self._left_anim.setStartValue(0.0)
        self._left_anim.setEndValue(0.0)
        self._left_restore_anim_once = True
        self._left_post_restore_once = False
        self._left_anim.start()
        self._check_all_ready()

    def _on_left_anim_finished(self):
        if self._left_restore_anim_once:
            self._left_restore_anim_once = False
            self._left_anim.setDuration(400)
            self._left_post_restore_once = True
        if self._left_post_restore_once:
            self._left_post_restore_once = False
            self._pending_left_value = 0.0

    # ---- 右内环回调 ----
    def _on_right_self_check_done(self):
        self._right_self_checking = False
        self._right_anim.stop()
        self._right_anim.setDuration(300)
        self._right_anim.setStartValue(0.0)
        self._right_anim.setEndValue(0.0)
        self._right_restore_anim_once = True
        self._right_post_restore_once = False
        self._right_anim.start()
        self._check_all_ready()

    def _on_right_anim_finished(self):
        if self._right_restore_anim_once:
            self._right_restore_anim_once = False
            self._right_anim.setDuration(400)
            self._right_post_restore_once = True
        if self._right_post_restore_once:
            self._right_post_restore_once = False
            self._pending_right_value = 0.0

    # ---- 设置值 ----
    def setLeftValue(self, val):
        if self._state != DashboardBase.ON or self._left_self_checking: return
        self._pending_left_value = val
        self._left_anim.stop()
        self._left_anim.setStartValue(self._left_value)
        self._left_anim.setEndValue(val)
        self._left_anim.start()

    def setRightValue(self, val):
        if self._state != DashboardBase.ON or self._right_self_checking: return
        self._pending_right_value = val
        self._right_anim.stop()
        self._right_anim.setStartValue(self._right_value)
        self._right_anim.setEndValue(val)
        self._right_anim.start()

    def self_check(self):
        super().self_check()
        # 左内环自检
        if not self._left_self_checking:
            self._left_self_checking = True
            self._left_anim_up.setStartValue(0.0)
            self._left_anim_up.setEndValue(self._left_max)
            self._left_anim_down.setStartValue(self._left_max)
            self._left_anim_down.setEndValue(0.0)
            self._left_seq_anim.start()
        # 右内环自检
        if not self._right_self_checking:
            self._right_self_checking = True
            self._right_anim_up.setStartValue(0.0)
            self._right_anim_up.setEndValue(self._right_max)
            self._right_anim_down.setStartValue(self._right_max)
            self._right_anim_down.setEndValue(0.0)
            self._right_seq_anim.start()

    # ==================== 颜色设置 ====================
    def setLeftColor(self, color):
        self._custom_left_color = QColor(color)
        self._left_color = QColor(color)
        self.update()

    def setRightColor(self, color):
        self._custom_right_color = QColor(color)
        self._right_color = QColor(color)
        self.update()

    def resetLeftColor(self):
        self._custom_left_color = None
        self._update_inner_theme_colors()
        self.update()

    def resetRightColor(self):
        self._custom_right_color = None
        self._update_inner_theme_colors()
        self.update()

    # ==================== 绘制 ====================
    def do_paint(self, p):
        center, r, ratio = self.get_paint_params()
        is_off = self.is_off()
        cx, cy = center.x(), center.y()

        # ==================== 几何参数 ====================
        inner_r = r - self._ring_width - self._inner_radius_offset

        # 左扇形：225° → 315°（90°）
        left_start = 225
        left_span = 90

        # 右扇形：45° → 135°（90°，与左环以 Y 轴镜像对称）
        right_start = 45
        right_span = 90

        left_ratio = (
            (self._left_value - self._left_min) / (self._left_max - self._left_min)
            if (self._left_max - self._left_min) != 0 else 0
        )
        right_ratio = (
            (self._right_value - self._right_min) / (self._right_max - self._right_min)
            if (self._right_max - self._right_min) != 0 else 0
        )

        # ==================== 外环背景 ====================
        self.draw_arc(p, center, r, self.c_ring_bg(), self._ring_width,
                      self._angle_start, self._angle_span, 0, 100)
        if ratio > 0:
            self.draw_arc(p, center, r, self.c_pointer(), self._ring_width,
                          self._angle_start, self._angle_span, 0, ratio * 100)

        # ==================== 外环刻度 ====================
        p.save()
        p.translate(cx, cy)
        tick_outer = r - self._ring_width - 1
        tick_inner_short = tick_outer - 4
        tick_inner_long = tick_outer - 8
        for i in range(0, 101, 5):
            angle = self._angle_start + (i / 100.0) * self._angle_span
            p.save()
            p.rotate(angle)
            is_major = (i % 10 == 0)
            p.setPen(QPen(self.c_tick(), 1.5 if is_major else 1))
            t_inner = tick_inner_long if is_major else tick_inner_short
            p.drawLine(QPointF(0, -tick_outer), QPointF(0, -t_inner))
            p.restore()
        p.restore()

        # ==================== 左内环 ====================
        # 背景弧
        self.draw_arc(p, center, inner_r, self.c_left_bg(), self._left_ring_width,
                      left_start, left_span, 0, 100)
        # 填充弧
        if left_ratio > 0:
            self.draw_arc(p, center, inner_r, self.c_left(), self._left_ring_width,
                          left_start, left_span, 0, left_ratio * 100)

        # 左刻度
        p.save()
        p.translate(cx, cy)
        left_tick_r = inner_r - self._left_ring_width - 1
        for i in [0, 25, 50, 75, 100]:
            angle = left_start + (i / 100.0) * left_span
            p.save()
            p.rotate(angle)
            p.setPen(QPen(self.c_left_tick(), 1))
            p.drawLine(QPointF(0, -left_tick_r), QPointF(0, -left_tick_r + 3))
            p.restore()
        p.restore()

        # 左指针
        p.save()
        p.translate(cx, cy)
        left_pointer_angle = left_start + left_ratio * left_span
        p.rotate(left_pointer_angle)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QBrush(self.c_left()))
        pr = inner_r - self._left_ring_width / 2
        p.drawPolygon(QPolygonF([
            QPointF(0, -pr - 3),
            QPointF(-2.5, -pr + 3),
            QPointF(2.5, -pr + 3)
        ]))
        p.restore()

        # 左文字
        if is_off:
            p.setPen(self._off_left_label)
            p.setFont(QFont("Segoe UI", 6))
            p.drawText(QRectF(cx - inner_r - 10, cy - 10, inner_r, 12),
                       Qt.Alignment.AlignCenter, self._left_title)
            p.setPen(self._off_left_text)
            p.setFont(QFont("Segoe UI", 9, QFont.Bold))
            p.drawText(QRectF(cx - inner_r - 10, cy + 2, inner_r, 14),
                       Qt.Alignment.AlignCenter, "0" + self._left_unit)
        else:
            p.setPen(self.c_left_label())
            p.setFont(QFont("Segoe UI", 6))
            p.drawText(QRectF(cx - inner_r - 10, cy - 10, inner_r, 12),
                       Qt.Alignment.AlignCenter, self._left_title)
            p.setPen(self.c_left_text())
            p.setFont(QFont("Segoe UI", 9, QFont.Bold))
            p.drawText(QRectF(cx - inner_r - 10, cy + 2, inner_r, 14),
                       Qt.Alignment.AlignCenter,
                       f"{self._left_value:.0f}{self._left_unit}")

        # ==================== 右内环（镜像左内环）====================
        # 背景弧
        self.draw_arc(p, center, inner_r, self.c_right_bg(), self._right_ring_width,
                      right_start, right_span, 0, 100)
        # 填充弧（与左环调用方式完全一致）
        if right_ratio > 0:
            self.draw_arc(p, center, inner_r, self.c_right(), self._right_ring_width,
                          -right_start, -right_span, 0, right_ratio * 100)

        # 右刻度
        p.save()
        p.translate(cx, cy)
        right_tick_r = inner_r - self._right_ring_width - 1
        for i in [0, 25, 50, 75, 100]:
            angle = right_start + (i / 100.0) * right_span
            p.save()
            p.rotate(angle)
            p.setPen(QPen(self.c_right_tick(), 1))
            p.drawLine(QPointF(0, -right_tick_r), QPointF(0, -right_tick_r + 3))
            p.restore()
        p.restore()

        # 右指针
        p.save()
        p.translate(cx, cy)
        p.scale(1, -1)
        right_pointer_angle = right_start + right_ratio * right_span
        p.rotate(right_pointer_angle)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QBrush(self.c_right()))
        pr = inner_r - self._right_ring_width / 2
        p.drawPolygon(QPolygonF([
            QPointF(0, -pr - 3),
            QPointF(-2.5, -pr + 3),
            QPointF(2.5, -pr + 3)
        ]))
        p.restore()

        # 右文字
        if is_off:
            p.setPen(self._off_right_label)
            p.setFont(QFont("Segoe UI", 6))
            p.drawText(QRectF(cx + 10, cy - 10, inner_r, 12),
                       Qt.Alignment.AlignCenter, self._right_title)
            p.setPen(self._off_right_text)
            p.setFont(QFont("Segoe UI", 9, QFont.Bold))
            p.drawText(QRectF(cx + 10, cy + 2, inner_r, 14),
                       Qt.Alignment.AlignCenter, "0" + self._right_unit)
        else:
            p.setPen(self.c_right_label())
            p.setFont(QFont("Segoe UI", 6))
            p.drawText(QRectF(cx + 10, cy - 10, inner_r, 12),
                       Qt.Alignment.AlignCenter, self._right_title)
            p.setPen(self.c_right_text())
            p.setFont(QFont("Segoe UI", 9, QFont.Bold))
            p.drawText(QRectF(cx + 10, cy + 2, inner_r, 14),
                       Qt.Alignment.AlignCenter,
                       f"{self._right_value:.0f}{self._right_unit}")

        # ==================== 外环标题 / 数值 / 单位 ====================
        p.setPen(self.c_sub_text())
        p.setFont(QFont("Segoe UI", 8))
        p.drawText(QRectF(cx - 50, cy + 15, 100, 16),
                   Qt.Alignment.AlignCenter, self._title)

        p.setPen(self.c_text())
        p.setFont(QFont("Segoe UI", 28, QFont.Bold))
        val_text = f"{self._value:.0f}" if not is_off else "0"
        p.drawText(QRectF(cx - 50, cy + 30, 100, 35),
                   Qt.Alignment.AlignCenter, val_text)

        p.setPen(self.c_unit())
        p.setFont(QFont("Segoe UI", 9))
        p.drawText(QRectF(cx - 50, cy + 62, 100, 16),
                   Qt.Alignment.AlignCenter, self._unit)

        # ==================== 外环指针 ====================
        p.save()
        p.translate(cx, cy)
        pointer_angle = self._angle_start + ratio * self._angle_span
        p.rotate(pointer_angle)
        p.setPen(Qt.PenStyle.NoPen)

        if self._ptr_ratio > 0.3:
            shadow_color = self.blend_color(self._off_ring_color, QColor(0, 0, 0), self._ptr_ratio)
            shadow_color.setAlpha(60)
            p.setBrush(QBrush(shadow_color))
            p.drawPolygon(QPolygonF([
                QPointF(0, -r + 6),
                QPointF(-4, 2),
                QPointF(0, 14),
                QPointF(4, 2)
            ]))

        p.setBrush(QBrush(self.c_pointer()))
        p.drawPolygon(QPolygonF([
            QPointF(0, -r + 2),
            QPointF(-5, 0),
            QPointF(0, 16),
            QPointF(5, 0)
        ]))

        p.setBrush(QBrush(self.c_center_dot()))
        p.drawEllipse(QPointF(0, 0), 5, 5)
        p.restore()

# 半环仪表盘
class HalfRingDashBoard(DashboardBase):
    def __init__(self, parent=None, title="DRAM", unit="%"):
        super().__init__(parent, title=title, unit=unit)
        # 覆盖为半圆参数
        self._angle_start = 180   # 从左侧水平开始
        self._angle_span = 180    # 180° 半圆

        self.setMinimumSize(180,180)

    def get_paint_params(self):
        rect = self.rect()
        cx = rect.center().x()
        cy = rect.center().y() + rect.height() * 0.45  # 半圆中心偏下
        r = min(rect.width(), rect.height()) * 0.45  # 半径稍大一点
        ratio = (self._value - self._min) / (self._max - self._min) if (self._max - self._min) != 0 else 0
        return QPointF(cx, cy), r, ratio

    def do_paint(self, p):
        center, r, ratio = self.get_paint_params()
        is_off = self.is_off()
        cx, cy = center.x(), center.y()

        self.draw_arc(p, center, r, self.c_ring_bg(), self._ring_width,
                      self._angle_start, self._angle_span, 0, 100)
        if ratio > 0:
            self.draw_arc(p, center, r, self.c_pointer(), self._ring_width,
                          self._angle_start, self._angle_span, 0, ratio * 100)

        p.save()
        p.translate(cx, cy)
        tick_outer = r - self._ring_width - 1
        tick_inner_short = tick_outer - 4
        tick_inner_long = tick_outer - 8
        for i in range(0, 101, 5):
            angle = self._angle_start + (i / 100.0) * self._angle_span + 90
            p.save()
            p.rotate(angle)
            is_major = (i % 10 == 0)
            p.setPen(QPen(self.c_tick(), 1.5 if is_major else 1))
            t_inner = tick_inner_long if is_major else tick_inner_short
            p.drawLine(QPointF(0, -tick_outer), QPointF(0, -t_inner))
            p.restore()
        p.restore()

        text_cx = cx
        text_cy = cy - r * 0.55  # 环内偏上
        p.setPen(self.c_sub_text())
        p.setFont(QFont("Segoe UI", 7))
        p.drawText(QRectF(text_cx - 40, text_cy - 22, 80, 14),
                   Qt.Alignment.AlignCenter, self._title)
        p.setPen(self.c_text())
        p.setFont(QFont("Segoe UI", 22, QFont.Bold))
        val_text = f"{self._value:.0f}" if not is_off else "0"
        p.drawText(QRectF(text_cx - 40, text_cy - 8, 80, 28),
                   Qt.Alignment.AlignCenter, val_text)
        p.setPen(self.c_unit())
        p.setFont(QFont("Segoe UI", 8))
        p.drawText(QRectF(text_cx - 40, text_cy + 18, 80, 14),
                   Qt.Alignment.AlignCenter, self._unit)

        p.save()
        p.translate(cx, cy)
        pointer_angle = self._angle_start + ratio * self._angle_span + 90
        p.rotate(pointer_angle)
        p.setPen(Qt.PenStyle.NoPen)
        if self._ptr_ratio > 0.3:
            shadow_color = self.blend_color(self._off_ring_color, QColor(0, 0, 0), self._ptr_ratio)
            shadow_color.setAlpha(60)
            p.setBrush(QBrush(shadow_color))
            p.drawPolygon(QPolygonF([QPointF(0, -r + 6), QPointF(-4, 2), QPointF(0, 14), QPointF(4, 2)]))
        p.setBrush(QBrush(self.c_pointer()))
        p.drawPolygon(QPolygonF([QPointF(0, -r + 2), QPointF(-5, 0), QPointF(0, 16), QPointF(5, 0)]))
        p.setBrush(QBrush(self.c_center_dot()))
        p.drawEllipse(QPointF(0, 0), 5, 5)
        p.restore()