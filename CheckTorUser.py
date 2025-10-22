
from PyQt5 import QtCore, QtGui, QtWidgets
import requests

TOR_EXIT_NODES_URL = "https://check.torproject.org/exit-addresses"

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(897, 486)
        self.label = QtWidgets.QLabel(Dialog)
        self.label.setGeometry(QtCore.QRect(320, 50, 191, 51))
        font = QtGui.QFont()
        font.setPointSize(14)
        font.setBold(True)
        font.setWeight(75)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.pushButton = QtWidgets.QPushButton(Dialog)
        self.pushButton.setGeometry(QtCore.QRect(620, 140, 111, 41))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.pushButton.setFont(font)
        self.pushButton.setObjectName("pushButton")
        self.lineEdit_2 = QtWidgets.QLineEdit(Dialog)
        self.lineEdit_2.setGeometry(QtCore.QRect(350, 200, 241, 41))
        self.lineEdit_2.setObjectName("lineEdit_2")
        self.label_2 = QtWidgets.QLabel(Dialog)
        self.label_2.setGeometry(QtCore.QRect(220, 140, 91, 31))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.label_2.setFont(font)
        self.label_2.setObjectName("label_2")
        self.lineEdit = QtWidgets.QLineEdit(Dialog)
        self.lineEdit.setGeometry(QtCore.QRect(350, 140, 241, 41))
        self.lineEdit.setObjectName("lineEdit")
        self.label_3 = QtWidgets.QLabel(Dialog)
        self.label_3.setGeometry(QtCore.QRect(220, 200, 101, 31))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.lineEdit.setFont(font)
        self.lineEdit_2.setFont(font)
        
        font = QtGui.QFont()
        font.setPointSize(10)
        self.label_3.setFont(font)
        self.label_3.setObjectName("label_3")
        self.pushButton.clicked.connect(self.checkTor)
        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Check Tor User"))
        self.label.setText(_translate("Dialog", "Check Tor User"))
        self.pushButton.setText(_translate("Dialog", "Check"))
        self.label_2.setText(_translate("Dialog", "IP Address"))
        self.label_3.setText(_translate("Dialog", "Status"))

    def get_tor_exit_nodes(self):
        response = requests.get(TOR_EXIT_NODES_URL)
        exit_nodes = set()
        
        for line in response.text.split("\n"):
            if line.startswith("ExitAddress"):
                exit_nodes.add(line.split()[1])  # Extract IP address
        
        return exit_nodes
    def is_tor_user(self,ip):
        tor_nodes = self.get_tor_exit_nodes()
        return ip in tor_nodes
    def checkTor(self):
        ip = "195.220.101.1"  #  IP
        ip=self.lineEdit.text()
        if self.is_tor_user(ip):
            self.lineEdit_2.setText("Tor User")
        else:
            self.lineEdit_2.setText("Not a Tor User")
        print(f"Is {ip} a Tor user? {'Yes' if self.is_tor_user(ip) else 'No'}")
if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Dialog = QtWidgets.QDialog()
    ui = Ui_Dialog()
    ui.setupUi(Dialog)
    Dialog.show()
    sys.exit(app.exec_())
