
from PyQt5 import QtCore, QtGui, QtWidgets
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

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(958, 490)
        self.label = QtWidgets.QLabel(Dialog)
        self.label.setGeometry(QtCore.QRect(350, 20, 291, 61))
        font = QtGui.QFont()
        font.setPointSize(14)
        font.setBold(True)
        font.setWeight(75)
        self.label.setFont(font)
        self.label.setObjectName("label")
        font = QtGui.QFont()
        font.setPointSize(11)
        self.textEdit = QtWidgets.QTextEdit(Dialog)
        self.textEdit.setGeometry(QtCore.QRect(60, 100, 861, 361))
        self.textEdit.setReadOnly(True)
        self.textEdit.setFont(font)
        self.textEdit.setObjectName("textEdit")
        self.TrafficPatterns()
        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)
        
    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Analyze Traffic Patterns"))
        self.label.setText(_translate("Dialog", "Analyze Traffic Patterns"))
        
    def TrafficPatterns(self):
        self.sniffer_thread = PacketSnifferThread()
        self.sniffer_thread.packet_received.connect(self.update_text)
        self.sniffer_thread.start()
    # def packet_callback(self,packet):
    #     if packet.haslayer("IP"):
    #         self.textEdit.append("Source: "+str(packet['IP'].src)+" → Destination: "+str(packet['IP'].dst)+"\n")
    #         print(f"Source: {packet['IP'].src} → Destination: {packet['IP'].dst}")
    def update_text(self, text):
        self.textEdit.append(text)
if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Dialog = QtWidgets.QDialog()
    ui = Ui_Dialog()
    ui.setupUi(Dialog)
    Dialog.show()
    
    sys.exit(app.exec_())
