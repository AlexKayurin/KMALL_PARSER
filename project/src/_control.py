# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file '_control.ui'
##
## Created by: Qt User Interface Compiler version 6.9.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QHeaderView, QMainWindow,
    QMenu, QMenuBar, QProgressBar, QPushButton,
    QSizePolicy, QSpacerItem, QStatusBar, QTabWidget,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(834, 600)
        self.actionRead_here = QAction(MainWindow)
        self.actionRead_here.setObjectName(u"actionRead_here")
        font = QFont()
        font.setPointSize(10)
        self.actionRead_here.setFont(font)
        self.actionLicense = QAction(MainWindow)
        self.actionLicense.setObjectName(u"actionLicense")
        self.actionLicense.setFont(font)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.b_open = QPushButton(self.centralwidget)
        self.b_open.setObjectName(u"b_open")
        self.b_open.setMinimumSize(QSize(150, 40))
        self.b_open.setMaximumSize(QSize(150, 40))
        self.b_open.setFont(font)

        self.horizontalLayout.addWidget(self.b_open)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setFont(font)
        self.tab_summary = QWidget()
        self.tab_summary.setObjectName(u"tab_summary")
        self.horizontalLayout_3 = QHBoxLayout(self.tab_summary)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.table_summary = QTableWidget(self.tab_summary)
        self.table_summary.setObjectName(u"table_summary")
        self.table_summary.setFont(font)

        self.horizontalLayout_3.addWidget(self.table_summary)

        self.tabWidget.addTab(self.tab_summary, "")
        self.tab_dgms = QWidget()
        self.tab_dgms.setObjectName(u"tab_dgms")
        self.horizontalLayout_2 = QHBoxLayout(self.tab_dgms)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.table_dgms = QTableWidget(self.tab_dgms)
        self.table_dgms.setObjectName(u"table_dgms")
        self.table_dgms.setFont(font)

        self.horizontalLayout_2.addWidget(self.table_dgms)

        self.tabWidget.addTab(self.tab_dgms, "")

        self.verticalLayout.addWidget(self.tabWidget)

        self.progressBar = QProgressBar(self.centralwidget)
        self.progressBar.setObjectName(u"progressBar")
        self.progressBar.setFont(font)
        self.progressBar.setValue(0)

        self.verticalLayout.addWidget(self.progressBar)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 834, 23))
        self.menubar.setFont(font)
        self.menuRead_here = QMenu(self.menubar)
        self.menuRead_here.setObjectName(u"menuRead_here")
        self.menuRead_here.setFont(font)
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        self.statusbar.setFont(font)
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuRead_here.menuAction())
        self.menuRead_here.addAction(self.actionRead_here)
        self.menuRead_here.addAction(self.actionLicense)

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionRead_here.setText(QCoreApplication.translate("MainWindow", u"Read here", None))
        self.actionLicense.setText(QCoreApplication.translate("MainWindow", u"License", None))
        self.b_open.setText(QCoreApplication.translate("MainWindow", u"Open KM file", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_summary), QCoreApplication.translate("MainWindow", u"Summary", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_dgms), QCoreApplication.translate("MainWindow", u"Datagrams", None))
        self.menuRead_here.setTitle(QCoreApplication.translate("MainWindow", u"Read here", None))
    # retranslateUi

