import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from pyqtgraph import *
import pyqtgraph as pg
from random import randint
from datetime import datetime
import serial

class GUI(QWidget):

################################################################# Program Initialize #########################################################################################
    
    def __init__(self):
        super(GUI, self).__init__()

        # runs window setup, where the main gui window is initialized and all other functions are run
        self.window_setup()

        # timer 
        self.timer = QtCore.QTimer()  # type: ignore
        self.timer.setInterval(200)

        # updates data in every 60 milliseconds
        self.timer.timeout.connect(self.break_data)
        self.timer.timeout.connect(self.update_plot_data)
        self.timer.timeout.connect(self.update_tlmText_data)
        self.timer.timeout.connect(self.state_Box)
        self.timer.timeout.connect(self.packetLoss)
        self.timer.start()
        
    def window_setup(self):
        # window setup
        self.setStyleSheet("background-color: #D3D3D3;" "QLabel{font-size: 24pt;}")
        self.setWindowTitle("TFAC Ground Control")
        self.setGeometry(0, 0, 1920, 1080)

        # run all our functions
        self.raw_telem_boxes()
        self.graph_boxes()
        self.tlmTXControlBox()
        self.date_time()
        self.tlm_diagnostics()
        self.TFACevents()
        self.tvcData()
        self.TFAC_times()
        self.controlBoxLabels()
        self.transmitPushButtons()
        self.tlmGraphs()
        self.allTlm()
        self.main_telem()

        # show the main window    
        self.show()

##################################################################### Data Boxes ######################################################################################

    def raw_telem_boxes(self):

        # box for the data from catch tower
        towerBox = QLabel('   ', self) # nothing 
        towerBox.move(1655, 202)
        towerBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        towerBox.resize(260, 335) 

        # box for the tvc data
        tvcBox = QLabel('   ', self) # nothing 
        tvcBox.move(1655, 800)
        tvcBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        tvcBox.resize(260, 201) 

        # box for all raw data
        self.rawTlmBox = QLabel('   ', self) # nothing 
        self.rawTlmBox.move(5, 185)
        self.rawTlmBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        self.rawTlmBox.resize(324, 305) 

        # box for general vehile state
        self.timeDataBox = QLabel('   ', self) # nothing 
        self.timeDataBox.move(5, 10)
        self.timeDataBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        self.timeDataBox.resize(324, 170)

        # box for general vehile state
        self.stateDataBox = QLabel('   ', self) # nothing 
        self.stateDataBox.move(1655, 10)
        self.stateDataBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        self.stateDataBox.resize(260, 185)

    def graph_boxes(self):

        # box for orientation X
        oriXBox = QLabel('   ', self) # nothing 
        oriXBox.move(335, 10)
        oriXBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        oriXBox.resize(324, 169)

        # box for orientation Y
        oriYBox = QLabel('   ', self) # nothing 
        oriYBox.move(665, 10)
        oriYBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        oriYBox.resize(324, 169)

        # box for orientation Z
        oriZBox = QLabel('   ', self) # nothing 
        oriZBox.move(995, 10)
        oriZBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        oriZBox.resize(324, 169)

        # box for alt graph
        altGraphBox = QLabel('   ', self) # nothing 
        altGraphBox.move(1325, 10)
        altGraphBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        altGraphBox.resize(324, 169)

        # box for throttle graph
        throttle_box = QLabel('   ', self) # nothing 
        throttle_box.move(1655, 543)
        throttle_box.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        throttle_box.resize(260, 250)

        # box for gyros
        gyroBox = QLabel('   ', self) # nothing 
        gyroBox.move(5, 832)
        gyroBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        gyroBox.resize(324, 169)

        # box for velocity
        velBox = QLabel('   ', self) # nothing 
        velBox.move(5, 659)
        velBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        velBox.resize(324, 169)

        posBox = QLabel('   ', self) # nothing 
        posBox.move(5, 494)
        posBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        posBox.resize(324, 162)

    # control boxes
    def tlmTXControlBox(self):
        # the box for edf controls
        edfControlBox = QLabel('   ', self) # nothing 
        edfControlBox.move(580, 260)
        edfControlBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        edfControlBox.resize(275, 300)

        # box for camera control
        cameraControlBox = QLabel('   ', self) # nothing 
        cameraControlBox.move(580, 565)
        cameraControlBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        cameraControlBox.resize(275, 300)

        # box for sensor calibration
        sensorCalibBox = QLabel('   ', self) # nothing 
        sensorCalibBox.move(860, 260)
        sensorCalibBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        sensorCalibBox.resize(275, 300)

        # box for servo control
        tvcTestBox = QLabel('   ', self) # nothing 
        tvcTestBox.move(860, 565)
        tvcTestBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        tvcTestBox.resize(275, 300)

        # box for vehicle tests
        servoControlBox = QLabel('   ', self) # nothing 
        servoControlBox.move(1140, 260)
        servoControlBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        servoControlBox.resize(275, 385)

        # box for servo control
        servoControlBox = QLabel('   ', self) # nothing 
        servoControlBox.move(1140, 650)
        servoControlBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        servoControlBox.resize(275, 215)


##################################################################### Telemetry Data Labels ######################################################################################

    def date_time(self):
        tfaclabel = QLabel('TFAC Mission Control', self)
        tfaclabel.setFont(QFont('default', 19))
        tfaclabel.move(44, 30)
        tfaclabel.setStyleSheet("background-color: #00FFFFFF") # is this the best way to do it? idk, does it work. Yes

        # everything for the date lmao
        DatePlaceHolder = QLabel('Date: ', self)
        DatePlaceHolder.setFont(QFont('default', 12))
        DatePlaceHolder.move(20, 76)
        DatePlaceHolder.setStyleSheet("background-color: #00FFFFFF") # is this the best way to do it? idk, does it work. Yes

        self.actualdate = QLabel('0000-00-00', self)
        self.actualdate.setFont(QFont('default', 12))
        self.actualdate.move(62, 76)
        self.actualdate.setStyleSheet("background-color: #00FFFFFF")

        # Time, same thing as date
        TimePlaceHolder = QLabel('Time: ', self)
        TimePlaceHolder.setFont(QFont('default', 12))
        TimePlaceHolder.move(20, 98)
        TimePlaceHolder.setStyleSheet("background-color: #00FFFFFF")

        self.TimeUTC = QLabel('00:00:00', self)
        self.TimeUTC.setFont(QFont('default', 12))
        self.TimeUTC.move(65, 98)
        self.TimeUTC.setStyleSheet("background-color: #00FFFFFF")

        UTCLabel = QLabel('IST', self)
        UTCLabel.setFont(QFont('default', 12))
        UTCLabel.move(135, 98)
        UTCLabel.setStyleSheet("background-color: #00FFFFFF")

    def TFAC_times(self):
        # tfac is the name of my flight computer, this function basically shows the on time and flight time sent by the fc

        # on time
        OnTimeLabel = QLabel('VOT:', self) 
        OnTimeLabel.setFont(QFont('default', 12))
        OnTimeLabel.move(189, 76)
        OnTimeLabel.setStyleSheet("background-color: #00FFFFFF")

        self.RealOnTime = QLabel('00:00:00:00', self)
        self.RealOnTime.setFont(QFont('default', 12))
        self.RealOnTime.move(229, 76)
        self.RealOnTime.setStyleSheet("background-color: #00FFFFFF")

        # flight time
        Flight_TimeLabel = QLabel('MET:', self)
        Flight_TimeLabel.setFont(QFont('default', 12))
        Flight_TimeLabel.move(189, 98)
        Flight_TimeLabel.setStyleSheet("background-color: #00FFFFFF")

        self.ActualFltTime = QLabel('00:00:00:00', self)
        self.ActualFltTime.setFont(QFont('default', 12))
        self.ActualFltTime.move(229, 98)
        self.ActualFltTime.setStyleSheet("background-color: #00FFFFFF")

    def tlm_diagnostics(self):
        # basic telemetry data

        # watchdog timer
        wdtLabel = QLabel('WDT:', self) 
        wdtLabel.setFont(QFont('default', 12))
        wdtLabel.move(20, 120)
        wdtLabel.setStyleSheet("background-color: #00FFFFFF")

        self.watchDogTimer = QLabel('000.00', self)
        self.watchDogTimer.setFont(QFont('default', 12))
        self.watchDogTimer.move(64, 120)
        self.watchDogTimer.setStyleSheet("background-color: #00FFFFFF")

        secondLabelWDT = QLabel('s', self) 
        secondLabelWDT.setFont(QFont('default', 12))
        secondLabelWDT.move(117, 120)
        secondLabelWDT.setStyleSheet("background-color: #00FFFFFF")

        # tlm Rate
        tlmRateLabel = QLabel('TLM Rate:', self) 
        tlmRateLabel.setFont(QFont('default', 12))
        tlmRateLabel.move(170, 120)
        tlmRateLabel.setStyleSheet("background-color: #00FFFFFF")

        self.tlmRate = QLabel('00.00', self)
        self.tlmRate.setFont(QFont('default', 12))
        self.tlmRate.move(247, 120)
        self.tlmRate.setStyleSheet("background-color: #00FFFFFF")

        hZlabel = QLabel('hZ', self) 
        hZlabel.setFont(QFont('default', 12))
        hZlabel.move(293, 120)
        hZlabel.setStyleSheet("background-color: #00FFFFFF")

    def TFACevents(self):
        # TFAC events main label

        eventsLbl = QLabel('TFAC Events', self) 
        eventsLbl.setFont(QFont('default', 17))
        eventsLbl.move(1730, 210)
        eventsLbl.setStyleSheet("background-color: #00FFFFFF")

        # calibration state stuff
        senScalibLbl = QLabel('0    Sens Calibration:', self) 
        senScalibLbl.setFont(QFont('default', 12))
        senScalibLbl.move(1665, 260)
        senScalibLbl.setStyleSheet("background-color: #00FFFFFF")

        self.senScalib = QLabel('Incomplete', self) 
        self.senScalib.setFont(QFont('default', 12))
        self.senScalib.move(1825, 260)
        self.senScalib.setStyleSheet("color: red;" "background-color: #00FFFFFF")

        # vane deflection  stuuff
        vaneDeflLLbl = QLabel('1         Vane Test:', self) 
        vaneDeflLLbl.setFont(QFont('default', 12))
        vaneDeflLLbl.move(1665, 290)
        vaneDeflLLbl.setStyleSheet("background-color: #00FFFFFF")

        self.vandeDefl = QLabel('Incomplete', self) 
        self.vandeDefl.setFont(QFont('default', 12))
        self.vandeDefl.move(1825, 290)
        self.vandeDefl.setStyleSheet("color: red;" "background-color: #00FFFFFF")

        # iDLE  stuuff
        idleLbl = QLabel('2  Waiting for launch:', self) 
        idleLbl.setFont(QFont('default', 12))
        idleLbl.move(1665, 320)
        idleLbl.setStyleSheet("background-color: #00FFFFFF")

        self.idleLbl = QLabel('Incomplete', self) 
        self.idleLbl.setFont(QFont('default', 12))
        self.idleLbl.move(1825, 320)
        self.idleLbl.setStyleSheet("color: red;" "background-color: #00FFFFFF")

        # liftoff  stuuff
        liftoffLbl = QLabel('3             Liftoff:', self) 
        liftoffLbl.setFont(QFont('default', 12))
        liftoffLbl.move(1665, 350)
        liftoffLbl.setStyleSheet("background-color: #00FFFFFF")

        self.liftoff = QLabel('Incomplete', self) 
        self.liftoff.setFont(QFont('default', 12))
        self.liftoff.move(1825, 350)
        self.liftoff.setStyleSheet("color: red;" "background-color: #00FFFFFF")

        # hovering  stuuff
        hoveringLbl = QLabel('4           Hovering:', self) 
        hoveringLbl.setFont(QFont('default', 12))
        hoveringLbl.move(1665, 380)
        hoveringLbl.setStyleSheet("background-color: #00FFFFFF")

        self.hovering = QLabel('Incomplete', self) 
        self.hovering.setFont(QFont('default', 12))
        self.hovering.move(1825, 380)
        self.hovering.setStyleSheet("color: red;" "background-color: #00FFFFFF")

        # divert  stuuff
        divertLbl = QLabel('5             Divert:', self) 
        divertLbl.setFont(QFont('default', 12))
        divertLbl.move(1665, 410)
        divertLbl.setStyleSheet("background-color: #00FFFFFF")

        self.diverting = QLabel('Incomplete', self) 
        self.diverting.setFont(QFont('default', 12))
        self.diverting.move(1825, 410)
        self.diverting.setStyleSheet("color: red;" "background-color: #00FFFFFF")

        # landing  stuuff
        autoLandLbl = QLabel('6          Auto Land:', self) 
        autoLandLbl.setFont(QFont('default', 12))
        autoLandLbl.move(1665, 440)
        autoLandLbl.setStyleSheet("background-color: #00FFFFFF")

        self.autoLand = QLabel('Incomplete', self) 
        self.autoLand.setFont(QFont('default', 12))
        self.autoLand.move(1825, 440)
        self.autoLand.setStyleSheet("color: red;" "background-color: #00FFFFFF")

        # data Dump  stuuff
        dumpDataLbl = QLabel('7        Data Dump:', self) 
        dumpDataLbl.setFont(QFont('Incomplete', 12))
        dumpDataLbl.move(1665, 470)
        dumpDataLbl.setStyleSheet("background-color: #00FFFFFF")

        self.dumpData = QLabel('Incomplete', self) 
        self.dumpData.setFont(QFont('default', 12))
        self.dumpData.move(1825, 470)
        self.dumpData.setStyleSheet("color: red;" "background-color: #00FFFFFF")

    def tvcData(self):

        # tvc vane Data
        tvcToplabel = QLabel('Stator Vanes', self) 
        tvcToplabel.setFont(QFont('default', 16))
        tvcToplabel.move(1730, 811)
        tvcToplabel.setStyleSheet("background-color: #00FFFFFF")

        # tvc vane status
        tvcStatuslabel = QLabel('Status: ', self) 
        tvcStatuslabel.setFont(QFont('default', 12))
        tvcStatuslabel.move(1738, 854)
        tvcStatuslabel.setStyleSheet("background-color: #00FFFFFF")

        self.tvcStatus = QLabel("Inactive", self)
        self.tvcStatus.setFont(QFont('default', 12))
        self.tvcStatus.move(1795, 854)
        self.tvcStatus.setStyleSheet("background-color: #00FFFFFF")

        # vane angles

        xposLabel = QLabel('X+: ', self) 
        xposLabel.setFont(QFont('default', 12))
        xposLabel.move(1700, 903)
        xposLabel.setStyleSheet("background-color: #00FFFFFF")

        self.xposVal = QLabel("0.00", self)
        self.xposVal.setFont(QFont('default', 12))
        self.xposVal.move(1730, 903)
        self.xposVal.setStyleSheet("background-color: #00FFFFFF")

        xnegLabel = QLabel('X-: ', self) 
        xnegLabel.setFont(QFont('default', 12))
        xnegLabel.move(1700, 940)
        xnegLabel.setStyleSheet("background-color: #00FFFFFF")

        self.xnegVal = QLabel("0.00", self)
        self.xnegVal.setFont(QFont('default', 12))
        self.xnegVal.move(1730, 940)
        self.xnegVal.setStyleSheet("background-color: #00FFFFFF")

        yposLabel = QLabel('Y+: ', self) 
        yposLabel.setFont(QFont('default', 12))
        yposLabel.move(1815, 903)
        yposLabel.setStyleSheet("background-color: #00FFFFFF")

        self.yposVal = QLabel("0.00", self)
        self.yposVal.setFont(QFont('default', 12))
        self.yposVal.move(1845, 903)
        self.yposVal.setStyleSheet("background-color: #00FFFFFF")

        ynegLabel = QLabel('Y-: ', self) 
        ynegLabel.setFont(QFont('default', 12))
        ynegLabel.move(1815, 940)
        ynegLabel.setStyleSheet("background-color: #00FFFFFF")

        self.ynegVal = QLabel("0.00", self)
        self.ynegVal.setFont(QFont('default', 12))
        self.ynegVal.move(1845, 940)
        self.ynegVal.setStyleSheet("background-color: #00FFFFFF")

    def allTlm(self):
        rawTLMLabel = QLabel('Raw Telemetry', self) 
        rawTLMLabel.setFont(QFont('Arial', 18))
        rawTLMLabel.move(85, 195)
        rawTLMLabel.setStyleSheet("background-color: #00FFFFFF") 

        allTlmDataPt1 = QLabel(' aX: \n aY: \n aZ: \n gX: \n gY: \n gZ: \n bTem: \n bAlt \n py1S: \n gFix: \n gVelD: \n gAlt: \n pZk: \n batV', self) 
        allTlmDataPt1.setFont(QFont('Futura', 10))
        allTlmDataPt1.move(15, 230)
        allTlmDataPt1.setStyleSheet("background-color: #00FFFFFF")

        self.imuRawDataPt1 = QLabel(' -00.0 \n -00.0 \n -00.0 \n -000.0 \n -000.0 \n -000.0 \n -00.0 \n -00.0 \n 00 \n 00 \n -000.00 \n -000.00 \n -00.00 \n 00.0', self) 
        self.imuRawDataPt1.setFont(QFont('Futura', 10))
        self.imuRawDataPt1.move(62, 230)                                                                                                                                                              
        self.imuRawDataPt1.setStyleSheet("background-color: #00FFFFFF")

        imuRawDatapt1_unitLbl =  QLabel(' mss \n mss \n mss \n deg/s \n deg/s \n deg/s \n °C \n m \n \n dmn \n ms \n m \n m \n V', self)
        imuRawDatapt1_unitLbl.setFont(QFont('Futura', 10)) 
        imuRawDatapt1_unitLbl.move(112, 230)
        imuRawDatapt1_unitLbl.setStyleSheet("background-color: #00FFFFFF")

        imuDatatypeLblpt2 = QLabel(' vX: \n vY: \n vZ: \n oriX: \n oriY: \n oriZ: \n bPre \n lAlt \n py2S: \n gSIV: \n pXi: \n pYi: \n pZi: \n syst', self) 
        imuDatatypeLblpt2.setFont(QFont('Futura', 10)) 
        imuDatatypeLblpt2.move(190, 230)
        imuDatatypeLblpt2.setStyleSheet("background-color: #00FFFFFF")

        self.imuRawDataPt2 = QLabel(' -00.0 \n -00.0 \n -00.0 \n -00.0 \n -00.0 \n -00.0 \n 000000.00 \n -00.0 \n 00 \n 00 \n -00.0 \n -00.0 \n -00.0 \n 0', self) 
        self.imuRawDataPt2.setFont(QFont('Futura', 10)) 
        self.imuRawDataPt2.move(225, 230)                                                                                                                                                              
        self.imuRawDataPt2.setStyleSheet("background-color: #00FFFFFF")

        imuRawDatapt1_unitLbl =  QLabel(' ms \n ms \n ms \n deg \n deg \n deg \n Pa \n cm \n \n sats \n m \n m \n m \n \n ', self) 
        imuRawDatapt1_unitLbl.setFont(QFont('Futura', 10)) 
        imuRawDatapt1_unitLbl.move(294, 230)
        imuRawDatapt1_unitLbl.setStyleSheet("background-color: #00FFFFFF")

    def main_telem(self):
        self.sysState = QLabel("INIT", self) 
        self.sysState.setAlignment(QtCore.Qt.AlignCenter)  # type: ignore
        self.sysState.move(1680, 19)
        self.sysState.setStyleSheet( "background-color:" + "#FFC0CB" + ";"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "font-size: 16pt;"
                                    "border-radius :5px")
        self.sysState.resize(214, 60) 

        stateLabel = QLabel('Av State: ', self) 
        stateLabel.setFont(QFont('default', 11))
        stateLabel.move(1670, 90)
        stateLabel.setStyleSheet("background-color: #00FFFFFF")

        self.state = QLabel("000", self)
        self.state.setFont(QFont('default', 11))
        self.state.move(1733, 90)
        self.state.setStyleSheet("background-color: #00FFFFFF")

        batVoltlbl = QLabel('Bat Volt: ', self) 
        batVoltlbl.setFont(QFont('default', 11))
        batVoltlbl.move(1670, 113)
        batVoltlbl.setStyleSheet("background-color: #00FFFFFF")

        self.batVolt = QLabel("00.00", self)
        self.batVolt.setFont(QFont('default', 11))
        self.batVolt.move(1730, 113)
        self.batVolt.setStyleSheet("background-color: #00FFFFFF")

        voltageUnitlbl = QLabel('V', self) 
        voltageUnitlbl.setFont(QFont('default', 11))
        voltageUnitlbl.move(1770, 113)
        voltageUnitlbl.setStyleSheet("background-color: #00FFFFFF")

        tempLbl = QLabel('Temp:', self) 
        tempLbl.setFont(QFont('default', 11))
        tempLbl.move(1670, 136)
        tempLbl.setStyleSheet("background-color: #00FFFFFF")

        self.Temp = QLabel("00.00", self)
        self.Temp.setFont(QFont('default', 11))
        self.Temp.move(1716, 136)
        self.Temp.setStyleSheet("background-color: #00FFFFFF")

        tempunitLbl = QLabel('°C', self) 
        tempunitLbl.setFont(QFont('default', 11))
        tempunitLbl.move(1757, 136)
        tempunitLbl.setStyleSheet("background-color: #00FFFFFF")

        vehMass = QLabel('Mass: 1.4kg', self) 
        vehMass.setFont(QFont('default', 11))
        vehMass.move(1670, 159)
        vehMass.setStyleSheet("background-color: #00FFFFFF")

        tlmSignalbl = QLabel('Signal:', self) 
        tlmSignalbl.setFont(QFont('default', 11))
        tlmSignalbl.move(1782, 90)
        tlmSignalbl.setStyleSheet("background-color: #00FFFFFF")

        self.tlmSignal = QLabel("-00.00", self)
        self.tlmSignal.setFont(QFont('default', 11))
        self.tlmSignal.move(1831, 90)
        self.tlmSignal.setStyleSheet("background-color: #00FFFFFF")

        tlmSigunitLbl = QLabel('dBm', self) 
        tlmSigunitLbl.setFont(QFont('default', 11))
        tlmSigunitLbl.move(1876, 90)
        tlmSigunitLbl.setStyleSheet("background-color: #00FFFFFF")

        sivLabel = QLabel('Sats:', self) 
        sivLabel.setFont(QFont('default', 11))
        sivLabel.move(1784, 113)
        sivLabel.setStyleSheet("background-color: #00FFFFFF")

        self.sats = QLabel("00.0", self)
        self.sats.setFont(QFont('default', 11))
        self.sats.move(1822, 113)
        self.sats.setStyleSheet("background-color: #00FFFFFF")

        posUnclbl = QLabel('Pos Unc:', self) 
        posUnclbl.setFont(QFont('default', 11))
        posUnclbl.move(1784, 136)
        posUnclbl.setStyleSheet("background-color: #00FFFFFF")

        self.posUnc = QLabel("00.00", self)
        self.posUnc.setFont(QFont('default', 11))
        self.posUnc.move(1849, 136)
        self.posUnc.setStyleSheet("background-color: #00FFFFFF")

        posUncunitLbl = QLabel('m', self) 
        posUncunitLbl.setFont(QFont('default', 11))
        posUncunitLbl.move(1890, 136)
        posUncunitLbl.setStyleSheet("background-color: #00FFFFFF")

        velUnclbl = QLabel('Vel Unc:', self) 
        velUnclbl.setFont(QFont('default', 11))
        velUnclbl.move(1784, 159)
        velUnclbl.setStyleSheet("background-color: #00FFFFFF")

        self.velUnc = QLabel("00.00", self)
        self.velUnc.setFont(QFont('default', 11))
        self.velUnc.move(1842, 159)
        self.velUnc.setStyleSheet("background-color: #00FFFFFF")

        velUncunitLbl = QLabel('m/s', self) 
        velUncunitLbl.setFont(QFont('default', 11))
        velUncunitLbl.move(1884, 159)
        velUncunitLbl.setStyleSheet("background-color: #00FFFFFF")

    def controlBoxLabels(self):
        edfControllbl = QLabel('Motor Controls', self) 
        edfControllbl.setFont(QFont('default', 17))
        edfControllbl.move(650, 275)
        edfControllbl.setStyleSheet("background-color: #00FFFFFF")

        camControllbl = QLabel('Cameras', self) 
        camControllbl.setFont(QFont('default', 17))
        camControllbl.move(674, 588)
        camControllbl.setStyleSheet("background-color: #00FFFFFF")

        sensorCalibLbl = QLabel('Calibrate Sensors', self) 
        sensorCalibLbl.setFont(QFont('default', 17))
        sensorCalibLbl.move(905, 275)
        sensorCalibLbl.setStyleSheet("background-color: #00FFFFFF")

        vehTestlbl = QLabel('Vehicle Tests', self) 
        vehTestlbl.setFont(QFont('default', 17))
        vehTestlbl.move(930, 588)
        vehTestlbl.setStyleSheet("background-color: #00FFFFFF")

        servoMoveLbl = QLabel('Servos', self) 
        servoMoveLbl.setFont(QFont('default', 17))
        servoMoveLbl.move(1230, 275)
        servoMoveLbl.setStyleSheet("background-color: #00FFFFFF")

        vehicleLaunchLabel = QLabel('Vehicle Control', self) 
        vehicleLaunchLabel.setFont(QFont('default', 17))
        vehicleLaunchLabel.move(1190, 665)
        vehicleLaunchLabel.setStyleSheet("background-color: #00FFFFFF")


 ######################################################################### Buttons ######################################################################################
    
    def transmitPushButtons(self):
        # edf buttons

        # 70% thrust
        self.HighThrustButton = QPushButton('Motors 70%', self)
        self.HighThrustButton.setFont(QFont("Futura", 16))
        self.HighThrustButton.setStyleSheet("background-color: #FFA500")
        self.HighThrustButton.resize(245, 60)
        self.HighThrustButton.move(597,344)

        self.HighThrustButton.clicked.connect(self.sendHighThrustSig)

        # 20% thrust
        self.IDLEButton = QPushButton('Motors 20%', self)
        self.IDLEButton.setFont(QFont("Futura", 16))
        self.IDLEButton.setStyleSheet("background-color: #87CEFA")
        self.IDLEButton.resize(245, 60)
        self.IDLEButton.move(597,410)

        self.IDLEButton.clicked.connect(self.sendIDLESig)

        # shutdown motors 0% thrust
        self.ShutdownButton = QPushButton('Motors SHUTDOWN', self)
        self.ShutdownButton.setFont(QFont("Futura", 16))
        self.ShutdownButton.setStyleSheet("background-color: #0BDA51")
        self.ShutdownButton.resize(245, 60)
        self.ShutdownButton.move(597,476)

        self.ShutdownButton.clicked.connect(self.sendShutdownSig)
        
        # camera buttons

        # camera on
        self.cameraOnButton = QPushButton('CAMERA ON', self)
        self.cameraOnButton.setFont(QFont("Futura", 16))
        self.cameraOnButton.setStyleSheet("background-color: #39FF14")
        self.cameraOnButton.resize(245, 80)
        self.cameraOnButton.move(597,660)

        self.cameraOnButton.clicked.connect(self.sendCamONsig)

        # camera off
        self.cameraOffButton = QPushButton('CAMERA OFF', self)
        self.cameraOffButton.setFont(QFont("Futura", 16))
        self.cameraOffButton.setStyleSheet("background-color: #7CB9E8")
        self.cameraOffButton.resize(245, 80)
        self.cameraOffButton.move(597,750)

        self.cameraOffButton.clicked.connect(self.sendCamOFFsig)

        # sensor calibrayshun buttons

        # accel calib
        self.calibAccelButton = QPushButton('Calibrate Accels', self)
        self.calibAccelButton.setFont(QFont("Futura", 16))
        self.calibAccelButton.setStyleSheet("background-color: #00BFFF")
        self.calibAccelButton.resize(245, 45)
        self.calibAccelButton.move(878,345)

        self.calibAccelButton.clicked.connect(self.sendCalibAccelSig)

        #gyro calib
        self.calibGyroButton = QPushButton('Calibrate Gyros', self)
        self.calibGyroButton.setFont(QFont("Futura", 16))
        self.calibGyroButton.setStyleSheet("background-color: #00BFFF")
        self.calibGyroButton.resize(245, 45)
        self.calibGyroButton.move(878,395)

        self.calibGyroButton.clicked.connect(self.sendCalibGyroSig)

        # baro calib
        self.calibOriButton = QPushButton('Calibrate Ori', self)
        self.calibOriButton.setFont(QFont("Futura", 16))
        self.calibOriButton.setStyleSheet("background-color: #00BFFF")
        self.calibOriButton.resize(245, 45)
        self.calibOriButton.move(878,445)

        self.calibOriButton.clicked.connect(self.sendCalibOriSig)

        # lidar calib
        self.calibLidarButton = QPushButton('Calibrate LiDAR', self)
        self.calibLidarButton.setFont(QFont("Futura", 16))
        self.calibLidarButton.setStyleSheet("background-color: #00BFFF")
        self.calibLidarButton.resize(245, 45)
        self.calibLidarButton.move(878,495)

        self.calibLidarButton.clicked.connect(self.sendCalibLidarSig)

        # vehicle test buttons

        # tvc testing
        self.tvcTestButton = QPushButton('TVC Test', self)
        self.tvcTestButton.setFont(QFont("Futura", 16))
        self.tvcTestButton.setStyleSheet("background-color: #FFC000")
        self.tvcTestButton.resize(245, 80)
        self.tvcTestButton.move(875,660)

        self.tvcTestButton.clicked.connect(self.sendtvcTestSig)

        # motor testing
        self.motorTestButton = QPushButton('Motor Test', self)
        self.motorTestButton.setFont(QFont("Futura", 16))
        self.motorTestButton.setStyleSheet("background-color: #FF5F1F")
        self.motorTestButton.resize(245, 80)
        self.motorTestButton.move(875,750)

        self.motorTestButton.clicked.connect(self.sendMotorTestSig)

        # servo control buttons

        ############################### lock servo
        self.lockServoButton = QPushButton('Lock Servos', self)
        self.lockServoButton.setFont(QFont("Futura", 16))
        self.lockServoButton.setStyleSheet("background-color: #7FFF00")
        self.lockServoButton.resize(245, 55)
        self.lockServoButton.move(1150,340)
        
        ############################### unlock servo
        self.unlockServoButton = QPushButton('Unlock Servos', self)
        self.unlockServoButton.setFont(QFont("Futura", 16))
        self.unlockServoButton.setStyleSheet("background-color: #EC5800")
        self.unlockServoButton.resize(245, 55)
        self.unlockServoButton.move(1150,400)

        ############################### -1 degree
        self.minusOneDegButton = QPushButton('-1°', self)
        self.minusOneDegButton.setFont(QFont("Futura", 16))
        self.minusOneDegButton.setStyleSheet("background-color: #3E8EDE")
        self.minusOneDegButton.resize(118, 40)
        self.minusOneDegButton.move(1150,462)

        self.minusOneDegButton.clicked.connect(self.sendNeg1DegreeSig)

        

        ############################### +1 degree
        self.plusOneDegButton = QPushButton('+1°', self)
        self.plusOneDegButton.setFont(QFont("Futura", 16))
        self.plusOneDegButton.setStyleSheet("background-color: #2774AE")
        self.plusOneDegButton.resize(118, 40)
        self.plusOneDegButton.move(1275,462)

        self.plusOneDegButton.clicked.connect(self.sendPos1DegreeSig)



        ############################### -2 degree
        self.minusTwoDegButton = QPushButton('-2°', self)
        self.minusTwoDegButton.setFont(QFont("Futura", 16))
        self.minusTwoDegButton.setStyleSheet("background-color: #3E8EDE")
        self.minusTwoDegButton.resize(118, 40)
        self.minusTwoDegButton.move(1150,510)

        self.minusTwoDegButton.clicked.connect(self.sendNeg2DegreeSig)



        ############################### +2 degree
        self.plusTwoDegButton = QPushButton('+2°', self)
        self.plusTwoDegButton.setFont(QFont("Futura", 16))
        self.plusTwoDegButton.setStyleSheet("background-color: #2774AE")
        self.plusTwoDegButton.resize(118, 40)
        self.plusTwoDegButton.move(1275,510)

        self.plusTwoDegButton.clicked.connect(self.sendPos2DegreeSig)




        ############################### -3 degree
        self.minusThreeDegButton = QPushButton('-3°', self)
        self.minusThreeDegButton.setFont(QFont("Futura", 16))
        self.minusThreeDegButton.setStyleSheet("background-color: #3E8EDE")
        self.minusThreeDegButton.resize(118, 40)
        self.minusThreeDegButton.move(1150,560)

        self.minusThreeDegButton.clicked.connect(self.sendNeg3DegreeSig)



        ############################### +3 degree
        self.plusThreeDegButton = QPushButton('+3°', self)
        self.plusThreeDegButton.setFont(QFont("Futura", 16))
        self.plusThreeDegButton.setStyleSheet("background-color: #2774AE")
        self.plusThreeDegButton.resize(118, 40)
        self.plusThreeDegButton.move(1275,560)
        
        self.plusThreeDegButton.clicked.connect(self.sendPos3DegreeSig)




        # vehicle control buttons

        ############################### auto launch
        self.autoLaunchButton = QPushButton('Auto-Launch', self)
        self.autoLaunchButton.setFont(QFont("Futura", 16))
        self.autoLaunchButton.setStyleSheet("background-color: #7FFF00")
        self.autoLaunchButton.resize(245, 55)
        self.autoLaunchButton.move(1150,720)
        
        self.autoLaunchButton.clicked.connect(self.sendautoLaunchSig)


        ############################### vheicle land
        self.vehicleLandButton = QPushButton('Land Vehicle', self)
        self.vehicleLandButton.setFont(QFont("Futura", 16))
        self.vehicleLandButton.setStyleSheet("background-color: #EC5800")
        self.vehicleLandButton.resize(245, 55)
        self.vehicleLandButton.move(1150,780)

        self.vehicleLandButton.clicked.connect(self.sendvehicleLandSig)


        

    # motor buttons
    def sendHighThrustSig(self):
        hex_value = 0x36
        hex_bytes = bytes([hex_value])

        # Send the hexadecimal value to Arduino
        ser.write(hex_bytes)

    def sendIDLESig(self):
        hex_value = 0x33
        hex_bytes = bytes([hex_value])

        # Send the hexadecimal value to Arduino
        ser.write(hex_bytes)

    def sendShutdownSig(self):
        hex_value = 0x3D
        hex_bytes = bytes([hex_value])

        # Send the hexadecimal value to Arduino
        ser.write(hex_bytes)

    # camera buttons
    def sendCamONsig(self):
        hex_value = 0x1B
        hex_bytes = bytes([hex_value])

        # Send the hexadecimal value to Arduino
        ser.write(hex_bytes)
    
    def sendCamOFFsig(self):
        hex_value = 0x12
        hex_bytes = bytes([hex_value])

        # Send the hexadecimal value to Arduino
        ser.write(hex_bytes)
    
    # calibration buttons
    def sendCalibAccelSig(self):
        hex_value = 0x58
        hex_bytes = bytes([hex_value])

        # Send the hexadecimal value to Arduino
        ser.write(hex_bytes)
    
    def sendCalibGyroSig(self):
        hex_value = 0x53
        hex_bytes = bytes([hex_value])

        # Send the hexadecimal value to Arduino
        ser.write(hex_bytes)
    
    def sendCalibOriSig(self):
        hex_value = 0x5F
        hex_bytes = bytes([hex_value])

        # Send the hexadecimal value to Arduino
        ser.write(hex_bytes)
    
    def sendCalibLidarSig(self):
        hex_value = 0x51
        hex_bytes = bytes([hex_value])

        # Send the hexadecimal value to Arduino
        ser.write(hex_bytes)
    
    # vehicle test buttons
    def sendtvcTestSig(self):
        hex_value = 0x66
        hex_bytes = bytes([hex_value])

        # Send the hexadecimal value to Arduino
        ser.write(hex_bytes)

    def sendMotorTestSig(self):
        hex_value = 0x6C
        hex_bytes = bytes([hex_value])

        # Send the hexadecimal value to Arduino
        ser.write(hex_bytes)



    # servo buttons
    def sendNeg1DegreeSig(self):
        hex_value = 0x76
        hex_bytes = bytes([hex_value])

        # Send the hexadecimal value to Arduino
        ser.write(hex_bytes)

    def sendNeg2DegreeSig(self):
        hex_value = 0x75
        hex_bytes = bytes([hex_value])

        # Send the hexadecimal value to Arduino
        ser.write(hex_bytes)
    
    def sendNeg3DegreeSig(self):
        hex_value = 0x7A
        hex_bytes = bytes([hex_value])

        # Send the hexadecimal value to Arduino
        ser.write(hex_bytes)
    
    def sendPos1DegreeSig(self):
        hex_value = 0x7B
        hex_bytes = bytes([hex_value])

        # Send the hexadecimal value to Arduino
        ser.write(hex_bytes)

    def sendPos2DegreeSig(self):
        hex_value = 0x7D
        hex_bytes = bytes([hex_value])

        # Send the hexadecimal value to Arduino
        ser.write(hex_bytes)
    
    def sendPos3DegreeSig(self):
        hex_value = 0x7F
        hex_bytes = bytes([hex_value])

        # Send the hexadecimal value to Arduino
        ser.write(hex_bytes)

    

    #vehicle controls
    def sendautoLaunchSig(self):
        hex_value = 0xFD
        hex_bytes = bytes([hex_value])

        # Send the hexadecimal value to Arduino
        ser.write(hex_bytes)
    
    def sendvehicleLandSig(self):
        hex_value = 0xF4
        hex_bytes = bytes([hex_value])

        # Send the hexadecimal value to Arduino
        ser.write(hex_bytes)
    
    



##################################################################### Telemetry Graphs ######################################################################################

    def tlmGraphs(self):
        # god bless the pyqtgraph documentation gods

        time = list(range(0, 100))  # type: ignore # 100 points for the "time"

        # oriX
        self.oriX_Graph = pg.PlotWidget(self)
        self.oriX_Graph.setGeometry(340, 11, 305, 165)
        self.oriX_Graph.setTitle('Orientation X', size="10pt")
        self.oriX_Graph.setLabel('left', 'degrees', **styles)
        self.oriX_Graph.setLabel('bottom', 'Time (sec)', **styles)

        self.oriX_val = [0 for _ in range(100)]

        self.oriX_graphLine = self.oriX_Graph.plot(time, self.oriX_val)

        # ori Y
        self.oriY_Graph = pg.PlotWidget(self)
        self.oriY_Graph.setGeometry(670, 11, 305, 165)
        self.oriY_Graph.setTitle('Orientation Y', size="10pt")
        self.oriY_Graph.setLabel('left', 'degrees', **styles)
        self.oriY_Graph.setLabel('bottom', 'Time (sec)', **styles)

        # we do this for every graph, 100 points for time and 100 random points for the actual value
        self.oriY_val = [0 for _ in range(100)]

        # plot the altitude value and time
        self.oriY_graphLine = self.oriY_Graph.plot(time, self.oriY_val)

        # ori Z
        self.oriZ_Graph = pg.PlotWidget(self)
        self.oriZ_Graph.setGeometry(1000, 11, 305, 165)
        self.oriZ_Graph.setTitle('Orientation Z', size="10pt")
        self.oriZ_Graph.setLabel('left', 'degrees', **styles)
        self.oriZ_Graph.setLabel('bottom', 'Time (sec)', **styles)

        self.oriZ_val = [0 for _ in range(100)]

        self.oriZ_graphLine = self.oriZ_Graph.plot(time, self.oriZ_val)

        # altitude
        self.altitudeGraph = pg.PlotWidget(self)
        self.altitudeGraph.setGeometry(1330, 11, 305, 165)
        self.altitudeGraph.setTitle('Altitude', size="10pt")
        self.altitudeGraph.setLabel('left', 'cm (AGL)', **styles)
        self.altitudeGraph.setLabel('bottom', 'Time (sec)', **styles)

        self.alt_val = [0 for x in range(100)]# type: ignore

        self.altitue_graphLine = self.altitudeGraph.plot(time, self.alt_val)

        # throttle
        self.throttle_Graph = pg.PlotWidget(self)
        self.throttle_Graph.setGeometry(1662, 549, 245, 240)
        self.throttle_Graph.setTitle('Throttle', size="10pt")
        self.throttle_Graph.setLabel('left', 'Percent', **styles)
        self.throttle_Graph.setLabel('bottom', 'Time (sec)', **styles)

        self.throttleVal = [0 for _ in range(100)]

        self.throttle_line = self.throttle_Graph.plot(time, self.throttleVal)

        # acceleration plots
        self.accel_graph = pg.PlotWidget(self)
        self.accel_graph.setGeometry(7, 835, 312, 165)
        self.accel_graph.setTitle('Accel', size="10pt")
        self.accel_graph.setLabel('left', 'm/s^2', **styles)
        self.accel_graph.setLabel('bottom', 'Time (sec)', **styles)

        self.accXVal = [0 for _ in range(100)]
        self.accYVal = [0 for _ in range(100)]
        self.accZVal = [0 for _ in range(100)]

        self.aXLine = self.accel_graph.plot(time, self.accXVal, pen='r')
        self.aYLine = self.accel_graph.plot(time, self.accYVal, pen='b')
        self.aZLine = self.accel_graph.plot(time, self.accZVal, pen='g')

        # vel plots
        self.velGraph = pg.PlotWidget(self)
        self.velGraph.setGeometry(7, 660, 312, 165)
        self.velGraph.setTitle('Velocity', size="10pt")
        self.velGraph.setLabel('left', 'm/s', **styles)
        self.velGraph.setLabel('bottom', 'Time (sec)', **styles)

        self.velVal = [0 for _ in range(100)]

        self.velocityLine = self.velGraph.plot(time, self.velVal)

        # pos plots
        self.positionGraph = pg.PlotWidget(self)
        self.positionGraph.setGeometry(7, 496, 312, 150)
        self.positionGraph.setTitle('Position', size="10pt")
        self.positionGraph.setLabel('left', 'm', **styles)
        self.positionGraph.setLabel('bottom', 'Time (sec)', **styles)

        self.posVal = [0 for _ in range(100)]

        self.posLine = self.positionGraph.plot(time, self.posVal)

##################################################################### Read and Parse Data ######################################################################################

    def break_data(self):
        # pre splitting stuff
        allData = ser.readline()
        allData = allData.decode()
        allData = allData.strip()
        
        # split data
        allData = str(allData)
        
        # your data should be printed to the serial monitor in this order (separated by comma and a space i.e. -  ", "):
        # acc X, acc Y, acc Z, gyro X, gyro Y, gyro Z, vel x, vel y, vel z, ori x, ori y, ori z, position x, gps fix, gps siv, 
        # position uncertainity, vel uncertainity, baro alt, baro pressure, baro temp, lidar altitude, pyro 1 state, pyro 2 state,
        # VOT, MET, tvc x+, tvc x-, tvc y+, tvc y-, tvc status, esc throttle, tlm signal, system state, batVolt, gnss Vel D, gnss Alt
        try:
            self.packetLost = 0
            self.accX, self.accY, self.accZ, self.gyroX, self.gyroY, self.gyroZ, self.velX, self.velY, self.velZ, self.oriX, self.oriY, self.oriZ, self.posX, self.gpsFix, self.gpsSats, self.realPosUnc, self.realVelUnc, self.baroAlt, self.baroPres, self.sysTemp, self.lidarAlt ,self.py1State, self.py2State, self.VOT, self.MET, self.tvcXpos, self.tvcYpos, self.tvcXneg, self.tvcYneg, self.realtvcStatus, self.throttle, self.tlmSig, self.realsysState, self.realbatVolt, self.realGNSSVel, self.realGNSSAlt, self.WDT, self.realRate  = allData.split(', ')  # type: ignore
        except ValueError:
            self.packetLost = 1
            self.WDT = allData
##################################################################### Telemetry Data Update ######################################################################################

    def packetLoss(self):
        if (self.packetLost != 0):
            self.timeDataBox.setStyleSheet( "background-color: #FAA0A0;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
            
        else:
            self.timeDataBox.setStyleSheet( "background-color: #90EE90;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")

    def update_plot_data(self):
        # orix plot
        self.oriX_val = self.oriX_val[1:]  # type: ignore # Remove the first
        self.oriX_val.append(float(self.oriX))  # type: ignore
        self.oriX_graphLine.setData(self.oriX_val)  # Update the data.

        # oriy plot
        self.oriY_val = self.oriY_val[1:]  # type: ignore # Remove the first
        self.oriY_val.append(float(self.oriY))  # type: ignore
        self.oriY_graphLine.setData(self.oriY_val)  # Update the data.

        # oriz plot
        self.oriZ_val = self.oriZ_val[1:]  # type: ignore # Remove the first
        self.oriZ_val.append(float(self.oriZ))  # type: ignore
        self.oriZ_graphLine.setData(self.oriZ_val)  # Update the data.

        # altitude plot
        self.alt_val = self.alt_val[1:]  # type: ignore # Remove the first
        self.alt_val.append(float(self.lidarAlt))  # type: ignore
        self.altitue_graphLine.setData(self.alt_val)  # Update the data.

        # throttle plot
        self.throttleVal = self.throttleVal[1:]  # type: ignore # Remove the first
        self.throttleVal.append(float(self.throttle))  # type: ignore
        self.throttle_line.setData(self.throttleVal)  # Update the data.

        # gyro plot
        self.accXVal = self.accXVal[1:]  # type: ignore # Remove the first
        self.accXVal.append(float(self.accX))  # type: ignore
        self.aXLine.setData(self.accXVal)  # Update the data.

        self.accYVal = self.accYVal[1:]  # type: ignore # Remove the first
        self.accYVal.append(float(self.accY))  # type: ignore
        self.aYLine.setData(self.accYVal)  # Update the data.

        self.accZVal = self.accZVal[1:]  # type: ignore # Remove the first
        self.accZVal.append(float(self.accZ))  # type: ignore
        self.aZLine.setData(self.accZVal)  # Update the data.

        # velocity plot
        self.velVal = self.velVal[1:]  # type: ignore # Remove the first
        self.velVal.append(float(self.velX))  # type: ignore
        self.velocityLine.setData(self.velVal)  # Update the data.

        # SIV plot
        self.posVal = self.posVal[1:]  # type: ignore # Remove the first
        self.posVal.append(float(self.lidarAlt))  # type: ignore
        self.posLine.setData(self.posVal)  # Update the data.

    def update_tlmText_data(self):
        # times
        now = datetime.now()

        current_time = now.strftime("%H:%M:%S")
        current_date = now.strftime("%Y-%m-%d")
        self.actualdate.setText(current_date)
        self.TimeUTC.setText(current_time)


        # on time converting from raw seconds to hour:min:second:millisecond
        onTimeMins = float(self.VOT)//60
        onTimeSecs = float(self.VOT) - (onTimeMins * 60)

        if (onTimeSecs < 10):
            realOnTimeSecs = "0" + str(onTimeSecs)[0:1] + ":" + str(onTimeSecs)[2::]
        else:
            realOnTimeSecs = str(onTimeSecs)[0:2] + ":" + str(onTimeSecs)[3::]


        if (onTimeMins < 10):
            realOntime = "00:0" + str(int(onTimeMins)) + ":" + realOnTimeSecs
        else:
            realOntime = "00:" + str(int(onTimeMins)) + ":" + realOnTimeSecs

        self.RealOnTime.setText(realOntime)


        # flight time converting from raw seconds to hour:min:second:millisecond
        fltTimeMins = float(self.MET)//60
        fltTimeSecs = float(self.MET) - (fltTimeMins * 60)

        if (fltTimeSecs < 10):
            realFltTimeSecs = "0" + str(fltTimeSecs)[0:1] + ":" + str(fltTimeSecs)[2::]
        else:
            realFltTimeSecs = str(fltTimeSecs)[0:2] + ":" + str(fltTimeSecs)[3::]


        if (fltTimeMins < 10):
            realFltTime = "00:0" + str(int(fltTimeMins)) + ":" + realFltTimeSecs
        else:
            realFltTime = "00:" + str(fltTimeMins) + ":" + realFltTimeSecs


        self.ActualFltTime.setText(realFltTime)



        self.watchDogTimer.setText(str(self.WDT))
        self.tlmRate.setText(str(self.realRate))

        #####################################################################################################################################################################

        # state box other stuff

        self.state.setText(str(self.realsysState))
        self.batVolt.setText(str(self.realbatVolt))
        self.Temp.setText(str(self.sysTemp))
        self.tlmSignal.setText(str(self.tlmSig))
        self.sats.setText(str(self.gpsSats))
        self.posUnc.setText(str(self.realPosUnc))
        self.velUnc.setText(str(self.realVelUnc))

        # vane box stuff

        if (self.realtvcStatus == 0):
            self.tvcStatus.setText(str("Inactive"))
        else:
            self.tvcStatus.setText(str("Active"))

        self.xposVal.setText(str(self.tvcXpos))
        self.xnegVal.setText(str(self.tvcXneg))
        self.yposVal.setText(str(self.tvcYpos))
        self.ynegVal.setText(str(self.tvcYneg))
        
        # all tlm box data
        # aX: aY: aZ: gX: gY: gZ: vX: vY: vZ: SIV: lat: lon: alt:
        self.imuRawDataPt1.setText(str(self.accX) + ' \n ' + str(self.accY) + ' \n ' + str(self.accZ) + ' \n ' + str(self.gyroX) + ' \n ' + str(self.gyroY) + ' \n ' + 
                                  str(self.gyroZ) + ' \n ' + str(self.sysTemp) + ' \n ' + str(self.baroAlt) + ' \n ' + str(self.py1State) + ' \n ' +
                                  str(self.gpsFix) + ' \n ' + str(self.realGNSSVel) + ' \n ' + str(self.realGNSSAlt) + ' \n ' + str(0) + ' \n ' + str(self.realbatVolt))


        # GPSVelX: GPSVelY: GPSVelZ:
        self.imuRawDataPt2.setText(str(self.velX) + ' \n ' + str(self.velY) + ' \n ' + str(self.velZ) + ' \n ' + str(self.oriX) + ' \n ' + str(self.oriY) + ' \n ' + 
                                  str(self.oriZ) + ' \n ' + str(self.baroPres) + ' \n ' + str(self.lidarAlt) + ' \n ' + str(self.py2State) + ' \n ' +
                                  str(self.gpsSats) + ' \n ' + str(0) + ' \n ' + str(0) + ' \n ' + str(0) + ' \n ' + str(self.realsysState))


    def state_Box(self):
        # the system states on my flight computer, you can replace the values with your flight computer's states
        statestr = " "
        color = " "

        if (int(self.realsysState) == 0):
            statestr = "INIT"
            color = "#FFC0CB" # hot pink

        elif (int(self.realsysState) == 1):
            statestr = "IDLE"
            color = "#90EE90" # green


            # vane deflection and sensor calib is complete at this stage
            self.senScalib.setText('Complete')
            self.senScalib.setStyleSheet("color: green;" "background-color: #00FFFFFF")

            self.vandeDefl.setText('Complete')
            self.vandeDefl.setStyleSheet("color: green;" "background-color: #00FFFFFF")

        elif (int(self.realsysState) == 2):
            statestr = "MOTOR INIT"
            color =  "#C3E6AD" # some green idk

            # no longer waiting for launch
            self.idleLbl.setText('Complete')
            self.idleLbl.setStyleSheet("color: green;" "background-color: #00FFFFFF")

        elif (int(self.realsysState) == 3):
            statestr = "TAKEOFF"
            color =  "#ADD8E6" # light blue

        elif (int(self.realsysState) == 4):
            statestr = "HOVER"
            color = "#FFC933" # yellow

        elif (int(self.realsysState) == 5):
            statestr = "ABORT" 
            color = "#924646" # red

        elif (int(self.realsysState) == 6):
            statestr = "HOVER END"
            color = "#69BBEA" # yellow

            self.liftoff.setText('Complete')
            self.liftoff.setStyleSheet("color: green;" "background-color: #00FFFFFF")

        elif (int(self.realsysState) == 7):
            statestr = "DESCENT"
            color = "#64EDD2" # teal

            self.hovering.setText('Complete')
            self.hovering.setStyleSheet("color: green;" "background-color: #00FFFFFF")

            self.diverting.setText('Complete')
            self.diverting.setStyleSheet("color: green;" "background-color: #00FFFFFF")

        elif (int(self.realsysState) == 8):
            statestr = "LANDED"
            color = "#64EDD2" # teal

            self.autoLand.setText('Complete')
            self.autoLand.setStyleSheet("color: green;" "background-color: #00FFFFFF")
        
        elif (int(self.realsysState) == 9):
            statestr = "FLIGHT COMPLETE"
            color = "#64EDD2" # teal

            self.dumpData.setText('Complete')
            self.dumpData.setStyleSheet("color: green;" "background-color: #00FFFFFF")

        self.sysState.setText(statestr) 
        self.sysState.setStyleSheet( "background-color:" + color + ";"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "font-size: 14pt;"
                                    "border-radius :5px")
##################################################################### End of GUI Class ######################################################################################


ser = serial.Serial('/dev/ttyACM0') # replace with your COM port

# style, font and colors for all the plots
pg.setConfigOption('background', 'white')
pg.setConfigOption('foreground', 'k')
styles = {'color':'black', 'font-size':'12px'}

app = QApplication(sys.argv)
window = GUI()

sys.exit(app.exec_())