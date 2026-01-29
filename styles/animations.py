"""
Animated Widgets for TFT_eSPI Configuration Tool
Provides smooth animations for better UX
"""

from PyQt6.QtCore import (
    QPropertyAnimation, QEasingCurve, QParallelAnimationGroup,
    QSequentialAnimationGroup, QPoint, QSize, QRect,
    QAbstractAnimation, Qt, QTimer
)
from PyQt6.QtWidgets import (
    QPushButton, QWidget, QGraphicsOpacityEffect, QTabWidget,
    QCheckBox, QGroupBox, QFrame
)
from PyQt6.QtGui import QColor


class AnimatedButton(QPushButton):
    """Push button with hover and click animations."""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._setup_animations()
    
    def _setup_animations(self):
        """Setup button animations."""
        # Opacity effect for subtle feedback
        self.opacity_effect = QGraphicsOpacityEffect(self)
        self.opacity_effect.setOpacity(1.0)
        self.setGraphicsEffect(self.opacity_effect)
        
        # Hover animation
        self._hover_animation = QPropertyAnimation(self.opacity_effect, b"opacity")
        self._hover_animation.setDuration(150)
        self._hover_animation.setEasingCurve(QEasingCurve.Type.OutCubic)
    
    def enterEvent(self, event):
        """Handle mouse enter."""
        self._hover_animation.stop()
        self._hover_animation.setStartValue(self.opacity_effect.opacity())
        self._hover_animation.setEndValue(0.9)
        self._hover_animation.start()
        super().enterEvent(event)
    
    def leaveEvent(self, event):
        """Handle mouse leave."""
        self._hover_animation.stop()
        self._hover_animation.setStartValue(self.opacity_effect.opacity())
        self._hover_animation.setEndValue(1.0)
        self._hover_animation.start()
        super().leaveEvent(event)


class FadeInWidget(QWidget):
    """Widget that fades in when shown."""
    
    def __init__(self, *args, duration=300, **kwargs):
        super().__init__(*args, **kwargs)
        self._duration = duration
        self._setup_fade()
    
    def _setup_fade(self):
        """Setup fade animation."""
        self.opacity_effect = QGraphicsOpacityEffect(self)
        self.opacity_effect.setOpacity(0.0)
        self.setGraphicsEffect(self.opacity_effect)
        
        self._fade_animation = QPropertyAnimation(self.opacity_effect, b"opacity")
        self._fade_animation.setDuration(self._duration)
        self._fade_animation.setEasingCurve(QEasingCurve.Type.OutCubic)
    
    def showEvent(self, event):
        """Fade in when shown."""
        super().showEvent(event)
        self._fade_animation.stop()
        self._fade_animation.setStartValue(0.0)
        self._fade_animation.setEndValue(1.0)
        self._fade_animation.start()
    
    def fade_out(self, callback=None):
        """Fade out the widget."""
        self._fade_animation.stop()
        self._fade_animation.setStartValue(1.0)
        self._fade_animation.setEndValue(0.0)
        if callback:
            self._fade_animation.finished.connect(callback)
        self._fade_animation.start()


class SlideInWidget(QWidget):
    """Widget that slides in from a direction when shown."""
    
    def __init__(self, *args, direction="left", duration=300, **kwargs):
        super().__init__(*args, **kwargs)
        self._direction = direction
        self._duration = duration
        self._original_pos = None
    
    def showEvent(self, event):
        """Slide in when shown."""
        super().showEvent(event)
        
        if self._original_pos is None:
            self._original_pos = self.pos()
        
        # Calculate start position based on direction
        start_pos = QPoint(self._original_pos)
        if self._direction == "left":
            start_pos.setX(start_pos.x() - 50)
        elif self._direction == "right":
            start_pos.setX(start_pos.x() + 50)
        elif self._direction == "up":
            start_pos.setY(start_pos.y() - 50)
        elif self._direction == "down":
            start_pos.setY(start_pos.y() + 50)
        
        # Create and start animation
        self._slide_animation = QPropertyAnimation(self, b"pos")
        self._slide_animation.setDuration(self._duration)
        self._slide_animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        self._slide_animation.setStartValue(start_pos)
        self._slide_animation.setEndValue(self._original_pos)
        self._slide_animation.start()


class AnimatedTabWidget(QTabWidget):
    """Tab widget with smooth transition animations."""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._current_widget = None
        self._animation_duration = 200
        self.currentChanged.connect(self._on_tab_changed)
    
    def _on_tab_changed(self, index):
        """Animate tab change."""
        widget = self.widget(index)
        if widget and widget != self._current_widget:
            # Create fade effect for new widget
            effect = QGraphicsOpacityEffect(widget)
            effect.setOpacity(0.0)
            widget.setGraphicsEffect(effect)
            
            # Animate opacity
            anim = QPropertyAnimation(effect, b"opacity")
            anim.setDuration(self._animation_duration)
            anim.setEasingCurve(QEasingCurve.Type.OutCubic)
            anim.setStartValue(0.0)
            anim.setEndValue(1.0)
            
            # Clean up effect after animation
            def cleanup():
                widget.setGraphicsEffect(None)
            anim.finished.connect(cleanup)
            
            anim.start()
            
            # Keep reference to prevent garbage collection
            widget._fade_anim = anim
            
            self._current_widget = widget


class PulseEffect:
    """Adds a pulse animation effect to any widget."""
    
    @staticmethod
    def apply(widget: QWidget, color: str = "#3B82F6", duration: int = 1000):
        """Apply a subtle pulse effect to the widget."""
        effect = QGraphicsOpacityEffect(widget)
        effect.setOpacity(1.0)
        widget.setGraphicsEffect(effect)
        
        # Create pulse animation
        anim = QPropertyAnimation(effect, b"opacity")
        anim.setDuration(duration)
        anim.setLoopCount(-1)  # Infinite loop
        anim.setEasingCurve(QEasingCurve.Type.InOutSine)
        anim.setKeyValueAt(0, 1.0)
        anim.setKeyValueAt(0.5, 0.7)
        anim.setKeyValueAt(1, 1.0)
        anim.start()
        
        # Store reference
        widget._pulse_anim = anim
        return anim
    
    @staticmethod
    def remove(widget: QWidget):
        """Remove pulse effect from widget."""
        if hasattr(widget, '_pulse_anim'):
            widget._pulse_anim.stop()
            del widget._pulse_anim
        widget.setGraphicsEffect(None)


class SmoothScrollArea:
    """Mixin to add smooth scrolling to scroll areas."""
    
    @staticmethod
    def enable_smooth_scroll(scroll_area, duration=200):
        """Enable smooth scrolling on a QScrollArea."""
        scrollbar = scroll_area.verticalScrollBar()
        
        # Store animation reference
        scroll_area._smooth_scroll_anim = QPropertyAnimation(scrollbar, b"value")
        scroll_area._smooth_scroll_anim.setDuration(duration)
        scroll_area._smooth_scroll_anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        
        # Override wheel event
        original_wheel_event = scroll_area.wheelEvent
        
        def smooth_wheel_event(event):
            delta = event.angleDelta().y()
            current = scrollbar.value()
            target = current - delta
            
            # Clamp to valid range
            target = max(scrollbar.minimum(), min(target, scrollbar.maximum()))
            
            scroll_area._smooth_scroll_anim.stop()
            scroll_area._smooth_scroll_anim.setStartValue(current)
            scroll_area._smooth_scroll_anim.setEndValue(target)
            scroll_area._smooth_scroll_anim.start()
            
            event.accept()
        
        scroll_area.wheelEvent = smooth_wheel_event


class TransitionHelper:
    """Helper class for creating common transitions."""
    
    @staticmethod
    def fade_switch(old_widget: QWidget, new_widget: QWidget, 
                    duration: int = 300, callback=None):
        """Smoothly transition from one widget to another."""
        # Fade out old
        old_effect = QGraphicsOpacityEffect(old_widget)
        old_widget.setGraphicsEffect(old_effect)
        
        fade_out = QPropertyAnimation(old_effect, b"opacity")
        fade_out.setDuration(duration // 2)
        fade_out.setStartValue(1.0)
        fade_out.setEndValue(0.0)
        
        # Fade in new
        new_effect = QGraphicsOpacityEffect(new_widget)
        new_effect.setOpacity(0.0)
        new_widget.setGraphicsEffect(new_effect)
        
        fade_in = QPropertyAnimation(new_effect, b"opacity")
        fade_in.setDuration(duration // 2)
        fade_in.setStartValue(0.0)
        fade_in.setEndValue(1.0)
        
        # Sequence them
        group = QSequentialAnimationGroup()
        group.addAnimation(fade_out)
        group.addAnimation(fade_in)
        
        if callback:
            group.finished.connect(callback)
        
        # Cleanup
        def cleanup():
            old_widget.setGraphicsEffect(None)
            new_widget.setGraphicsEffect(None)
        group.finished.connect(cleanup)
        
        group.start()
        
        # Store reference
        old_widget._transition = group
        return group
    
    @staticmethod
    def highlight_widget(widget: QWidget, duration: int = 500):
        """Briefly highlight a widget to draw attention."""
        effect = QGraphicsOpacityEffect(widget)
        widget.setGraphicsEffect(effect)
        
        anim = QPropertyAnimation(effect, b"opacity")
        anim.setDuration(duration)
        anim.setEasingCurve(QEasingCurve.Type.InOutQuad)
        anim.setKeyValueAt(0, 1.0)
        anim.setKeyValueAt(0.2, 0.5)
        anim.setKeyValueAt(0.4, 1.0)
        anim.setKeyValueAt(0.6, 0.5)
        anim.setKeyValueAt(0.8, 1.0)
        anim.setKeyValueAt(1.0, 1.0)
        
        def cleanup():
            widget.setGraphicsEffect(None)
        anim.finished.connect(cleanup)
        
        anim.start()
        widget._highlight_anim = anim
        return anim


class ThemeTransition:
    """Handles smooth theme transitions."""
    
    @staticmethod
    def animate_theme_change(main_window: QWidget, new_stylesheet: str, 
                             duration: int = 300):
        """Smoothly transition to a new theme."""
        # Create overlay for smooth transition
        overlay = QFrame(main_window)
        overlay.setStyleSheet("background-color: rgba(0, 0, 0, 0);")
        overlay.setGeometry(main_window.rect())
        overlay.show()
        overlay.raise_()
        
        # Fade overlay in
        overlay_effect = QGraphicsOpacityEffect(overlay)
        overlay_effect.setOpacity(0.0)
        overlay.setGraphicsEffect(overlay_effect)
        
        fade_in = QPropertyAnimation(overlay_effect, b"opacity")
        fade_in.setDuration(duration // 2)
        fade_in.setStartValue(0.0)
        fade_in.setEndValue(0.3)
        
        fade_out = QPropertyAnimation(overlay_effect, b"opacity")
        fade_out.setDuration(duration // 2)
        fade_out.setStartValue(0.3)
        fade_out.setEndValue(0.0)
        
        def apply_theme():
            from PyQt6.QtWidgets import QApplication
            app = QApplication.instance()
            if app:
                app.setStyleSheet(new_stylesheet)
        
        def cleanup():
            overlay.hide()
            overlay.deleteLater()
        
        # Sequence: fade in -> apply theme -> fade out
        group = QSequentialAnimationGroup()
        group.addAnimation(fade_in)
        
        # Use a pause animation to trigger theme change
        fade_in.finished.connect(apply_theme)
        
        group.addAnimation(fade_out)
        group.finished.connect(cleanup)
        
        group.start()
        
        # Store reference
        main_window._theme_transition = group
        main_window._theme_overlay = overlay
        return group
