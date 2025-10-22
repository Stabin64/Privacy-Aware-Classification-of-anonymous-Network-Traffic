
from PyQt5 import QtCore, QtGui, QtWidgets
import socket
import requests
import tkinter as tk
from tkinter import messagebox
import folium
import webbrowser
import os
class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(741, 831)
        self.label = QtWidgets.QLabel(Dialog)
        self.label.setGeometry(QtCore.QRect(270, 50, 161, 51))
        font = QtGui.QFont()
        font.setPointSize(14)
        font.setBold(True)
        font.setWeight(75)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(Dialog)
        self.label_2.setGeometry(QtCore.QRect(150, 150, 91, 31))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.label_2.setFont(font)
        self.label_2.setObjectName("label_2")
        self.label_3 = QtWidgets.QLabel(Dialog)
        self.label_3.setGeometry(QtCore.QRect(150, 210, 101, 31))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.label_3.setFont(font)
        self.label_3.setObjectName("label_3")
        self.label_4 = QtWidgets.QLabel(Dialog)
        self.label_4.setGeometry(QtCore.QRect(150, 280, 61, 31))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.label_4.setFont(font)
        self.label_4.setObjectName("label_4")
        self.label_5 = QtWidgets.QLabel(Dialog)
        self.label_5.setGeometry(QtCore.QRect(150, 340, 55, 21))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.label_5.setFont(font)
        self.label_5.setObjectName("label_5")
        self.label_6 = QtWidgets.QLabel(Dialog)
        self.label_6.setGeometry(QtCore.QRect(150, 400, 71, 31))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.label_6.setFont(font)
        self.label_6.setObjectName("label_6")
        self.label_7 = QtWidgets.QLabel(Dialog)
        self.label_7.setGeometry(QtCore.QRect(150, 450, 101, 31))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.label_7.setFont(font)
        self.label_7.setObjectName("label_7")
        self.label_8 = QtWidgets.QLabel(Dialog)
        self.label_8.setGeometry(QtCore.QRect(150, 520, 91, 21))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.label_8.setFont(font)
        self.label_8.setObjectName("label_8")
        self.label_9 = QtWidgets.QLabel(Dialog)
        self.label_9.setGeometry(QtCore.QRect(150, 580, 91, 21))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.label_9.setFont(font)
        self.label_9.setObjectName("label_9")
        self.label_10 = QtWidgets.QLabel(Dialog)
        self.label_10.setGeometry(QtCore.QRect(150, 640, 91, 21))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.label_10.setFont(font)
        self.label_10.setObjectName("label_10")
        self.lineEdit = QtWidgets.QLineEdit(Dialog)
        self.lineEdit.setGeometry(QtCore.QRect(280, 150, 241, 41))
        self.lineEdit.setObjectName("lineEdit")
        self.lineEdit_2 = QtWidgets.QLineEdit(Dialog)
        self.lineEdit_2.setGeometry(QtCore.QRect(280, 210, 241, 41))
        self.lineEdit_2.setObjectName("lineEdit_2")
        self.lineEdit_3 = QtWidgets.QLineEdit(Dialog)
        self.lineEdit_3.setGeometry(QtCore.QRect(280, 270, 241, 41))
        self.lineEdit_3.setObjectName("lineEdit_3")
        self.lineEdit_4 = QtWidgets.QLineEdit(Dialog)
        self.lineEdit_4.setGeometry(QtCore.QRect(280, 330, 241, 41))
        self.lineEdit_4.setObjectName("lineEdit_4")
        self.lineEdit_5 = QtWidgets.QLineEdit(Dialog)
        self.lineEdit_5.setGeometry(QtCore.QRect(280, 390, 241, 41))
        self.lineEdit_5.setObjectName("lineEdit_5")
        self.lineEdit_6 = QtWidgets.QLineEdit(Dialog)
        self.lineEdit_6.setGeometry(QtCore.QRect(280, 450, 241, 41))
        self.lineEdit_6.setObjectName("lineEdit_6")
        self.lineEdit_7 = QtWidgets.QLineEdit(Dialog)
        self.lineEdit_7.setGeometry(QtCore.QRect(280, 510, 241, 41))
        self.lineEdit_7.setObjectName("lineEdit_7")
        self.lineEdit_8 = QtWidgets.QLineEdit(Dialog)
        self.lineEdit_8.setGeometry(QtCore.QRect(280, 570, 241, 41))
        self.lineEdit_8.setObjectName("lineEdit_8")
        self.lineEdit_9 = QtWidgets.QLineEdit(Dialog)
        self.lineEdit_9.setGeometry(QtCore.QRect(280, 630, 241, 41))
        self.lineEdit_9.setObjectName("lineEdit_9")
        self.pushButton = QtWidgets.QPushButton(Dialog)
        self.pushButton.setGeometry(QtCore.QRect(550, 150, 111, 41))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.pushButton.setFont(font)
        self.pushButton.setObjectName("pushButton")

        self.pushButton_1 = QtWidgets.QPushButton(Dialog)
        self.pushButton_1.setGeometry(QtCore.QRect(550, 450, 111, 41))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.pushButton_1.setFont(font)
        self.pushButton_1.setObjectName("pushButton_1")

        font = QtGui.QFont()
        font.setPointSize(10)
        self.lineEdit.setFont(font)
        self.lineEdit_2.setFont(font)
        self.lineEdit_3.setFont(font)
        self.lineEdit_4.setFont(font)
        self.lineEdit_5.setFont(font)
        self.lineEdit_6.setFont(font)
        self.lineEdit_7.setFont(font)
        self.lineEdit_8.setFont(font)
        self.lineEdit_9.setFont(font)
       

        self.pushButton.clicked.connect(self.checkdns)
        self.pushButton_1.clicked.connect(self.map)

        
        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Dialog"))
        self.label.setText(_translate("Dialog", "DNS Lookup"))
        self.label_2.setText(_translate("Dialog", "IP Address"))
        self.label_3.setText(_translate("Dialog", "Country"))
        self.label_4.setText(_translate("Dialog", "Region"))
        self.label_5.setText(_translate("Dialog", "City"))
        self.label_6.setText(_translate("Dialog", "ZIp"))
        self.label_7.setText(_translate("Dialog", "Location"))
        self.label_8.setText(_translate("Dialog", "Time Zone"))
        self.label_9.setText(_translate("Dialog", "Organization"))
        self.label_10.setText(_translate("Dialog", "Read Me"))
        self.pushButton.setText(_translate("Dialog", "Check"))
        self.pushButton_1.setText(_translate("Dialog", "Map"))
        
    def map(self,ip):
        
        loc=self.lineEdit_6.text().split(",")
        m = folium.Map(location=[float(loc[0]), float(loc[1])], zoom_start=10)
        print()
        # Add a marker to the map
        folium.Marker(
            location=[float(loc[0]), float(loc[1])], 
            popup=self.lineEdit_2.text(),
            tooltip=self.lineEdit_4.text()
        ).add_to(m)

        # Save the map to an HTML file
        map_path = "map.html"
        m.save(map_path)

        # Open the saved map in the default web browser
        webbrowser.open("file://" + os.path.abspath(map_path))
    
    def checkdns(self):
        try:
            # ip = "8.8.8.8"  #  IP (Google DNS)
            ip=self.lineEdit.text()
            info = self.get_ip_info(ip)
            print(info)
            # print(info['ip'])

            self.lineEdit_2.setText(str(info['country']))
            self.lineEdit_3.setText(str(info['regionName']))
            self.lineEdit_4.setText(str(info['city']))
            self.lineEdit_5.setText(str(info['zip']))
            self.lineEdit_6.setText(str(info['lat'])+","+str(info['lon']))
            self.lineEdit_7.setText(info['timezone'])
            self.lineEdit_8.setText(info['isp'])
            self.lineEdit_9.setText(info['org'])
        except:

            messagebox.showinfo("Information", "IP Address Not Detected")
    def get_ip_info(self,ip):
        url = f"http://ip-api.com/json/{ip}"
        response = requests.get(url)
        print(response.json())
        if response.status_code == 200:
            data = response.json()
            return data
        else:
            return {"error": "Unable to fetch IP details"}
    
    def get_ip_info1(self,ip):
        response = requests.get(f"http://ipinfo.io/{ip}/json")
        data = response.json()
        return data
if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Dialog = QtWidgets.QDialog()
    ui = Ui_Dialog()
    ui.setupUi(Dialog)
    Dialog.show()
    sys.exit(app.exec_())
