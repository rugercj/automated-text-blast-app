from PyQt5 import QtWidgets 
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt, QEvent
from PyQt5 import uic, QtGui, QtCore
from sendsms1 import Ui_SMSWindow
from recipient1 import Ui_recipwindow
from messageslist1 import Ui_messagelist
from groupslist1 import Ui_groups
from portsave import Ui_saveport
from updatepass import Ui_updatepass
from addnewuser import Ui_addnewuser
from deleteuser import Ui_deleteuser
from changeuserpass import Ui_changeuserpass
from PyQt5.QtGui import QMovie
from textblastinbox import Ui_inbox
import sqlite3
 

import sys

class UI(QMainWindow):
    def inboxWindow(self):
        self.inboxwindow = QtWidgets.QDialog()
        self.inboxui = Ui_inbox()
        self.inboxui.setupUi(self.inboxwindow)
        self.inboxwindow.show()    
    def updatepassWindow(self):
        self.updatepasswindow = QtWidgets.QDialog()
        self.updatepassui = Ui_updatepass()
        self.updatepassui.setupUi(self.updatepasswindow)
        self.updatepasswindow.show()
        self.updatepassui.updatepass_close.clicked.connect(lambda: self.updatepasswindow.close())
        self.updatepassui.adduser_radio.setChecked(True)
        self.updatepassui.updatepass_ok.clicked.connect(lambda: self.openAddUserWindow())
    def openAddUserWindow(self):
        if self.updatepassui.adduser_radio.isChecked():
            self.addnewuserwindow = QtWidgets.QDialog()
            self.addnewuserui = Ui_addnewuser()
            self.addnewuserui.setupUi(self.addnewuserwindow)
            self.addnewuserwindow.show()
            self.addnewuserui.close_ok.clicked.connect(lambda: self.addnewuserwindow.close())
        if self.updatepassui.deleteuser_radio.isChecked():    
            self.deleteuserwindow1 = QtWidgets.QDialog()
            self.deleteuserui1 = Ui_deleteuser()
            self.deleteuserui1.setupUi(self.deleteuserwindow1)
            self.deleteuserwindow1.show() 
            self.deleteuserui1.close_ok.clicked.connect(lambda: self.deleteuserwindow1.close())
        if self.updatepassui.changeuser_radio.isChecked():
            self.changeuserwindow = QtWidgets.QDialog()
            self.changeuserui = Ui_changeuserpass()
            self.changeuserui.setupUi(self.changeuserwindow)
            self.changeuserwindow.show()        
            self.changeuserui.closechangeuser.clicked.connect(lambda: self.changeuserwindow.close())
    def setupTableWindow(self):
        self.setuptablewindow = QtWidgets.QDialog()
        self.setuptabui = Ui_saveport()
        self.setuptabui.setupUi(self.setuptablewindow)
        self.setuptablewindow.show()
        self.setuptabui.save_port.clicked.connect(lambda: self.insertYourPort())
        self.portnumset()
    def portnumset(self):
        conn = sqlite3.connect("ports.db")
        cur = conn.cursor()

        sqlquery = "SELECT * FROM ports"
        for item in cur.execute(sqlquery):
                self.setuptabui.portnumber.setText(item[0])
    def insertYourPort(self):
        conn = sqlite3.connect("ports.db")
        cur = conn.cursor()
        portNum = self.setuptabui.portnumber.text()
        sqlquery = "SELECT * FROM ports"
        for i in cur.execute(sqlquery):
            if i[0] != portNum:
                cur.execute("DELETE FROM ports WHERE portnum=(?)", (i[0],))
                cur.execute("INSERT INTO ports (portnum) VALUES(?)",(portNum,))
                self.setuptablewindow.close()
            else:
                self.setuptablewindow.close()
                
        conn.commit()
        conn.close()  
                  
    def groupslistWindow(self):
        self.groupslistwindow = QtWidgets.QDialog()
        self.groupsui = Ui_groups()
        self.groupsui.setupUi(self.groupslistwindow)
        self.groupslistwindow.show()
    def messagelistWindow(self):
        self.messlistWindow = QtWidgets.QDialog()
        self.messui = Ui_messagelist()
        self.messui.setupUi(self.messlistWindow)
        self.messlistWindow.show()
    def recipientWindow(self):
        self.recipwindow = QtWidgets.QDialog()
        self.recipui = Ui_recipwindow()
        self.recipui.setupUi(self.recipwindow)
        self.recipwindow.show()   
    def startAnimation(self):
        self.movie.start()   
    def enter(self, event):
            self.recipient.hide()
            self.messages.hide()
            self.group.hide()
            self.password.hide()
            self.setuptable.hide()

            self.sms.show()
            self.inbox.show()
    def enterMaster(self, event):
            self.password.hide()
            self.setuptable.hide()
            self.sms.hide()
            self.inbox.hide()

            self.recipient.show()
            self.messages.show()
            self.group.show()
    def enterSetup(self, event):
            self.recipient.hide()
            self.messages.hide()
            self.group.hide()
            self.inbox.hide()
            self.sms.hide()

            self.password.show()
            self.setuptable.show()
    def enterAbout(self, event):
            self.sms.hide()
            self.inbox.hide()
            self.recipient.hide()
            self.messages.hide()
            self.group.hide()
            self.password.hide()
            self.setuptable.hide()
    def enterQuit(self, event):
            self.sms.hide()
            self.inbox.hide()
            self.recipient.hide()
            self.messages.hide()
            self.group.hide()
            self.password.hide()
            self.setuptable.hide() 
    def loggedIn(self):
        self.transaction.setEnabled(True)
        self.master.setEnabled(True)
        self.setup.setEnabled(True)
        self.about.setEnabled(True)
        self.quit.setEnabled(True)

        button1 = self.transaction
        button1.enterEvent = self.enter

        button2 = self.master
        button2.enterEvent = self.enterMaster

        button3 = self.setup
        button3.enterEvent = self.enterSetup

        button4 = self.about
        button4.enterEvent = self.enterAbout

        button5 = self.quit
        button5.enterEvent = self.enterQuit

        self.loginwidget.hide()
    
    def loginForm(self):
        userinput = self.username.text()
        passinput = self.userpassword.text()

        conn = sqlite3.connect("user.db")
        cur = conn.cursor()

        sqlquery = "SELECT * FROM users"
        dan = 0

        for item in cur.execute(sqlquery):
                if item[3] == userinput and item[4] == passinput:
                    self.loggedIn()
                    dan += 1     
        if dan != 1:
                msg = QMessageBox()
                msg.setIcon(QMessageBox.Critical)
                msg.setText("Sorry, username not valid")
                msg.setWindowTitle("Error")
                msg.show()
                msg.exec_()
    def checkLen(self):
        userinput = self.username.text()
        passinput = self.userpassword.text()

        if len(userinput) > 0 and len(passinput) > 0:
                self.login.setEnabled(True)
        else:
                self.login.setEnabled(False)               
    def __init__(self):
        super(UI, self).__init__()

        uic.loadUi("project.ui", self)

        self.setWindowTitle("Text Blast")
        
        self.transaction = self.findChild(QPushButton, "transaction")
        self.transaction.setIcon(QtGui.QIcon('transaction.png'))
        self.transaction.setIconSize(QtCore.QSize(20,20))

        self.master = self.findChild(QPushButton, "master")
        self.master.setIcon(QtGui.QIcon('master.png'))
        self.master.setIconSize(QtCore.QSize(16,16))

        self.setup = self.findChild(QPushButton, "setup")
        self.setup.setIcon(QtGui.QIcon('settings.png'))
        self.setup.setIconSize(QtCore.QSize(16,16))

        self.about = self.findChild(QPushButton, "about")
        self.about.setIcon(QtGui.QIcon('info.png'))
        self.about.setIconSize(QtCore.QSize(16,16))

        self.quit = self.findChild(QPushButton, "quit")
        self.quit.setIcon(QtGui.QIcon('remove.png'))
        self.quit.setIconSize(QtCore.QSize(16,16))
        
        self.sms = self.findChild(QPushButton, "sms")
        self.sms.setIcon(QtGui.QIcon('email.png'))
        self.sms.setIconSize(QtCore.QSize(16,16))

        self.inbox = QtWidgets.QPushButton(self.mainWidget)
        self.inbox.setIcon(QtGui.QIcon('inbox.png'))
        self.inbox.setIconSize(QtCore.QSize(16,16))        
        self.inbox.setGeometry(QtCore.QRect(100, 30, 101, 61))
        font = QtGui.QFont()
        font.setPointSize(12)
        self.inbox.setFont(font)
        self.inbox.setAutoFillBackground(True)
        self.inbox.setStyleSheet("background:none;")
        self.inbox.setObjectName("inbox")
        self.inbox.setText(" Inbox")
        self.recipient = self.findChild(QPushButton, "recipient")
        self.recipient.setIcon(QtGui.QIcon('parcel.png'))
        self.recipient.setIconSize(QtCore.QSize(16,16))

        self.messages = self.findChild(QPushButton, "messages")
        self.messages.setIcon(QtGui.QIcon('comment.png'))
        self.messages.setIconSize(QtCore.QSize(16,16))

        self.group = self.findChild(QPushButton, "group")
        self.group.setIcon(QtGui.QIcon('people.png'))
        self.group.setIconSize(QtCore.QSize(16,16))
        self.loginwidget = QtWidgets.QWidget(self.mainWidget)
        self.loginwidget.setGeometry(QtCore.QRect(360, 160, 381, 291))
        self.loginwidget.setStyleSheet("QWidget#loginwidget{\n"
"    background:#7EC8E3 ;\n"
"    border: 8px solid #3B444B;\n"
"\n"
"}")
        self.loginwidget.setObjectName("loginwidget")
        self.username = QtWidgets.QLineEdit(self.loginwidget)
        self.username.setGeometry(QtCore.QRect(140, 40, 131, 20))
        font = QtGui.QFont()
        font.setPointSize(11)
        self.username.setFont(font)
        self.username.setObjectName("username")
        self.titlelabel = QtWidgets.QLabel(self.loginwidget)
        self.titlelabel.setGeometry(QtCore.QRect(120, 10, 120, 10))
        self.titlelabel.setText("USER & PASS SECURITY")
        self.label_2 = QtWidgets.QLabel(self.loginwidget)
        self.label_2.setGeometry(QtCore.QRect(60, 40, 71, 16))
        self.label_2.setText("Username:")
        font = QtGui.QFont()
        font.setPointSize(11)
        self.label_2.setFont(font)
        self.label_2.setObjectName("label_2")
        self.userpassword = QtWidgets.QLineEdit(self.loginwidget)
        self.userpassword.setGeometry(QtCore.QRect(140, 80, 131, 20))
        font = QtGui.QFont()
        font.setPointSize(11)
        self.userpassword.setFont(font)
        self.userpassword.setObjectName("userpassword")
        self.userpassword.setEchoMode(QLineEdit.Password)
        self.label_3 = QtWidgets.QLabel(self.loginwidget)
        self.label_3.setGeometry(QtCore.QRect(60, 80, 71, 16))
        self.label_3.setText("Password:")
        font = QtGui.QFont()
        font.setPointSize(11)
        self.label_3.setFont(font)
        self.label_3.setObjectName("label_3")
        self.label = QtWidgets.QLabel(self.loginwidget)
        self.label.setGeometry(QtCore.QRect(0, 150, 381, 81))
        self.label.setText("")
        self.label.setObjectName("label")
        self.label_4 = QtWidgets.QLabel(self.loginwidget)
        self.label_4.setGeometry(QtCore.QRect(12, 130, 500, 81))
        self.label_4.resize(600, 80)
        self.label_4.setText("")
        self.label_4.setObjectName("label_4")

        self.movie = QMovie("locksmith.gif")
        self.label_4.setMovie(self.movie)

        self.login = QtWidgets.QPushButton(self.loginwidget)
        self.login.setGeometry(QtCore.QRect(10, 220, 75, 61))
        self.login.setObjectName("login")
        self.login.setText("Login")
        self.exit = QtWidgets.QPushButton(self.loginwidget)
        self.exit.setGeometry(QtCore.QRect(85, 220, 75, 61))
        self.exit.setObjectName("exit")
        self.exit.setText("Exit")

        self.password = self.findChild(QPushButton, "password")
        self.password.setIcon(QtGui.QIcon('padlock.png'))
        self.password.setIconSize(QtCore.QSize(16,16))

        self.setuptable = self.findChild(QPushButton, "setuptable")
        self.setuptable.setIcon(QtGui.QIcon('setuptable.png'))
        self.setuptable.setIconSize(QtCore.QSize(16,16))
        self.recipient.clicked.connect(lambda: self.recipientWindow())
        self.messages.clicked.connect(lambda: self.messagelistWindow())
        self.group.clicked.connect(lambda: self.groupslistWindow())
        self.setuptable.clicked.connect(lambda: self.setupTableWindow())
        self.password.clicked.connect(lambda: self.updatepassWindow())
        self.login.clicked.connect(lambda: self.loginForm())
        self.exit.clicked.connect(lambda: sys.exit())
        self.username.textChanged.connect(lambda: self.checkLen())
        self.userpassword.textChanged.connect(lambda: self.checkLen())   
        self.inbox.clicked.connect(lambda: self.inboxWindow())     

        self.login.setEnabled(False)
        self.startAnimation() 


        self.sms.hide()
        self.inbox.hide()

        self.recipient.hide()
        self.messages.hide()
        self.group.hide()
        self.password.hide()
        self.setuptable.hide()

        self.transaction.setEnabled(False)
        self.master.setEnabled(False)
        self.setup.setEnabled(False)
        self.about.setEnabled(False)
        self.quit.setEnabled(False)

        self.sms.clicked.connect(lambda: self.open_sms_window())

        self.quit.clicked.connect(self.exitapp)
        self.showMaximized()
        self.show()

    def open_sms_window(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = Ui_SMSWindow()
        self.ui.setupUi(self.window)
        qr = self.window.frameGeometry()
        cp = QDesktopWidget().availableGeometry().center()
        qr.moveCenter(cp)
        self.window.move(qr.topLeft())
        self.window.show()

    def exitapp(self):
        sys.exit()


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    ui = UI()
    sys.exit(app.exec_())