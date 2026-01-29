from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import (
    QGroupBox, QLabel, QCheckBox, QScrollArea, QSpinBox,
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QComboBox,
)

from core import SPI_FREQUENCIES, ParsedConfig
# from ...core import SPI_FREQUENCIES, ParsedConfig

class SPITab(QScrollArea):
    """Tab for SPI configuration."""
    
    configChanged = pyqtSignal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWidgetResizable(True)
        
        content = QWidget()
        layout = QVBoxLayout(content)
        
        # SPI Frequencies
        freq_group = QGroupBox("SPI Frequencies")
        freq_layout = QGridLayout(freq_group)
        
        freq_layout.addWidget(QLabel("Main SPI Frequency:"), 0, 0)
        self.spi_freq_combo = QComboBox()
        self.spi_freq_combo.setEditable(True)
        for freq in SPI_FREQUENCIES:
            self.spi_freq_combo.addItem(f"{freq // 1000000} MHz", freq)
        self.spi_freq_combo.currentIndexChanged.connect(self.configChanged.emit)
        freq_layout.addWidget(self.spi_freq_combo, 0, 1)
        
        freq_layout.addWidget(QLabel("Read Frequency:"), 1, 0)
        self.read_freq_combo = QComboBox()
        self.read_freq_combo.setEditable(True)
        for freq in [6000000, 20000000, 60000000]:
            self.read_freq_combo.addItem(f"{freq // 1000000} MHz", freq)
        self.read_freq_combo.currentIndexChanged.connect(self.configChanged.emit)
        freq_layout.addWidget(self.read_freq_combo, 1, 1)
        
        freq_layout.addWidget(QLabel("Touch Frequency:"), 2, 0)
        self.touch_freq_combo = QComboBox()
        self.touch_freq_combo.setEditable(True)
        for freq in [2500000, 1000000]:
            self.touch_freq_combo.addItem(f"{freq / 1000000:.1f} MHz", freq)
        self.touch_freq_combo.currentIndexChanged.connect(self.configChanged.emit)
        freq_layout.addWidget(self.touch_freq_combo, 2, 1)
        
        layout.addWidget(freq_group)
        
        # Transactions
        trans_group = QGroupBox("SPI Transactions")
        trans_layout = QVBoxLayout(trans_group)
        
        self.support_trans_cb = QCheckBox("Support SPI Transactions")
        self.support_trans_cb.setToolTip(
            "Enable for SD card support or multiple SPI devices. "
            "Automatically enabled on ESP32."
        )
        self.support_trans_cb.stateChanged.connect(self.configChanged.emit)
        trans_layout.addWidget(self.support_trans_cb)
        
        layout.addWidget(trans_group)
        
        # RP2040 Options
        rp2040_group = QGroupBox("RP2040 Options")
        rp2040_layout = QVBoxLayout(rp2040_group)
        
        self.rp2040_pio_cb = QCheckBox("Use PIO Interface for SPI")
        self.rp2040_pio_cb.stateChanged.connect(self.configChanged.emit)
        rp2040_layout.addWidget(self.rp2040_pio_cb)
        
        clk_div_layout = QHBoxLayout()
        clk_div_layout.addWidget(QLabel("PIO Clock Divider:"))
        self.pio_clk_div_spin = QSpinBox()
        self.pio_clk_div_spin.setRange(1, 10)
        self.pio_clk_div_spin.setValue(1)
        self.pio_clk_div_spin.valueChanged.connect(self.configChanged.emit)
        clk_div_layout.addWidget(self.pio_clk_div_spin)
        clk_div_layout.addStretch()
        rp2040_layout.addLayout(clk_div_layout)
        
        layout.addWidget(rp2040_group)
        
        # STM32 Options
        stm32_group = QGroupBox("STM32 Options")
        stm32_layout = QVBoxLayout(stm32_group)
        
        self.stm32_cb = QCheckBox("Enable STM32 Optimizations")
        self.stm32_cb.stateChanged.connect(self.configChanged.emit)
        stm32_layout.addWidget(self.stm32_cb)
        
        self.nucleo_64_cb = QCheckBox("NUCLEO_64_TFT")
        self.nucleo_64_cb.stateChanged.connect(self.configChanged.emit)
        stm32_layout.addWidget(self.nucleo_64_cb)
        
        self.nucleo_144_cb = QCheckBox("NUCLEO_144_TFT")
        self.nucleo_144_cb.stateChanged.connect(self.configChanged.emit)
        stm32_layout.addWidget(self.nucleo_144_cb)
        
        port_layout = QHBoxLayout()
        self.porta_cb = QCheckBox("STM_PORTA_DATA_BUS")
        self.porta_cb.stateChanged.connect(self.configChanged.emit)
        port_layout.addWidget(self.porta_cb)
        
        self.portb_cb = QCheckBox("STM_PORTB_DATA_BUS")
        self.portb_cb.stateChanged.connect(self.configChanged.emit)
        port_layout.addWidget(self.portb_cb)
        port_layout.addStretch()
        stm32_layout.addLayout(port_layout)
        
        layout.addWidget(stm32_group)
        
        layout.addStretch()
        self.setWidget(content)
    
    def load_config(self, config: ParsedConfig):
        """Load configuration into the tab."""
        # SPI Frequency
        if "SPI_FREQUENCY" in config.options and config.options["SPI_FREQUENCY"].enabled:
            try:
                freq = int(config.options["SPI_FREQUENCY"].value or "40000000")
                index = self.spi_freq_combo.findData(freq)
                if index >= 0:
                    self.spi_freq_combo.setCurrentIndex(index)
                else:
                    self.spi_freq_combo.setCurrentText(f"{freq // 1000000} MHz")
            except ValueError:
                pass
        
        # Read Frequency
        if "SPI_READ_FREQUENCY" in config.options and config.options["SPI_READ_FREQUENCY"].enabled:
            try:
                freq = int(config.options["SPI_READ_FREQUENCY"].value or "20000000")
                index = self.read_freq_combo.findData(freq)
                if index >= 0:
                    self.read_freq_combo.setCurrentIndex(index)
            except ValueError:
                pass
        
        # Touch Frequency
        if "SPI_TOUCH_FREQUENCY" in config.options and config.options["SPI_TOUCH_FREQUENCY"].enabled:
            try:
                freq = int(config.options["SPI_TOUCH_FREQUENCY"].value or "2500000")
                index = self.touch_freq_combo.findData(freq)
                if index >= 0:
                    self.touch_freq_combo.setCurrentIndex(index)
            except ValueError:
                pass
        
        # Transactions
        self.support_trans_cb.setChecked(
            "SUPPORT_TRANSACTIONS" in config.options and config.options["SUPPORT_TRANSACTIONS"].enabled
        )
        
        # RP2040
        self.rp2040_pio_cb.setChecked(
            "RP2040_PIO_SPI" in config.options and config.options["RP2040_PIO_SPI"].enabled
        )
        if "RP2040_PIO_CLK_DIV" in config.options and config.options["RP2040_PIO_CLK_DIV"].enabled:
            try:
                self.pio_clk_div_spin.setValue(int(config.options["RP2040_PIO_CLK_DIV"].value or "1"))
            except ValueError:
                pass
        
        # STM32
        self.stm32_cb.setChecked(
            "STM32" in config.options and config.options["STM32"].enabled
        )
        self.nucleo_64_cb.setChecked(
            "NUCLEO_64_TFT" in config.options and config.options["NUCLEO_64_TFT"].enabled
        )
        self.nucleo_144_cb.setChecked(
            "NUCLEO_144_TFT" in config.options and config.options["NUCLEO_144_TFT"].enabled
        )
        self.porta_cb.setChecked(
            "STM_PORTA_DATA_BUS" in config.options and config.options["STM_PORTA_DATA_BUS"].enabled
        )
        self.portb_cb.setChecked(
            "STM_PORTB_DATA_BUS" in config.options and config.options["STM_PORTB_DATA_BUS"].enabled
        )
    
    def apply_config(self, config: ParsedConfig):
        """Apply tab settings to the configuration."""
        # SPI Frequency
        if "SPI_FREQUENCY" in config.options:
            config.options["SPI_FREQUENCY"].enabled = True
            freq_data = self.spi_freq_combo.currentData()
            if freq_data:
                config.options["SPI_FREQUENCY"].value = str(freq_data)
            else:
                # Parse from text
                text = self.spi_freq_combo.currentText()
                try:
                    freq = int(text.replace(" MHz", "").replace("MHz", "")) * 1000000
                    config.options["SPI_FREQUENCY"].value = str(freq)
                except ValueError:
                    pass
        
        # Read Frequency
        if "SPI_READ_FREQUENCY" in config.options:
            config.options["SPI_READ_FREQUENCY"].enabled = True
            freq_data = self.read_freq_combo.currentData()
            if freq_data:
                config.options["SPI_READ_FREQUENCY"].value = str(freq_data)
        
        # Touch Frequency
        if "SPI_TOUCH_FREQUENCY" in config.options:
            config.options["SPI_TOUCH_FREQUENCY"].enabled = True
            freq_data = self.touch_freq_combo.currentData()
            if freq_data:
                config.options["SPI_TOUCH_FREQUENCY"].value = str(freq_data)
        
        # Transactions
        if "SUPPORT_TRANSACTIONS" in config.options:
            config.options["SUPPORT_TRANSACTIONS"].enabled = self.support_trans_cb.isChecked()
        
        # RP2040
        if "RP2040_PIO_SPI" in config.options:
            config.options["RP2040_PIO_SPI"].enabled = self.rp2040_pio_cb.isChecked()
        if "RP2040_PIO_CLK_DIV" in config.options:
            config.options["RP2040_PIO_CLK_DIV"].enabled = self.rp2040_pio_cb.isChecked()
            config.options["RP2040_PIO_CLK_DIV"].value = str(self.pio_clk_div_spin.value())
        
        # STM32
        if "STM32" in config.options:
            config.options["STM32"].enabled = self.stm32_cb.isChecked()
        if "NUCLEO_64_TFT" in config.options:
            config.options["NUCLEO_64_TFT"].enabled = self.nucleo_64_cb.isChecked()
        if "NUCLEO_144_TFT" in config.options:
            config.options["NUCLEO_144_TFT"].enabled = self.nucleo_144_cb.isChecked()
        if "STM_PORTA_DATA_BUS" in config.options:
            config.options["STM_PORTA_DATA_BUS"].enabled = self.porta_cb.isChecked()
        if "STM_PORTB_DATA_BUS" in config.options:
            config.options["STM_PORTB_DATA_BUS"].enabled = self.portb_cb.isChecked()

__all__ = [
    "SPITab",
]
