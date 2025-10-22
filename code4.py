from PyQt5.QtWidgets import QApplication, QMainWindow, QTextEdit, QVBoxLayout, QWidget
from PyQt5.QtCore import QThread, pyqtSignal
from scapy.all import sniff

class PacketSnifferThread(QThread):
    packet_received = pyqtSignal(str)  # Signal to update UI

    def run(self):
        sniff(prn=self.process_packet, store=False)  # Start sniffing packets

    def process_packet(self, packet):
        if packet.haslayer("IP"):
            message = f"Source: {packet['IP'].src} → Destination: {packet['IP'].dst}\n"
            self.packet_received.emit(message)  # Send signal to update UI

class SnifferApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Live Packet Sniffer")
        self.setGeometry(100, 100, 600, 400)

        self.textEdit = QTextEdit(self)
        self.textEdit.setReadOnly(True)

        layout = QVBoxLayout()
        layout.addWidget(self.textEdit)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        self.sniffer_thread = PacketSnifferThread()
        self.sniffer_thread.packet_received.connect(self.update_text)
        self.sniffer_thread.start()  # Start packet sniffing in a separate thread

    def update_text(self, text):
        self.textEdit.append(text)  # Append live packets

if __name__ == "__main__":
    app = QApplication([])
    window = SnifferApp()
    window.show()
    app.exec_()
