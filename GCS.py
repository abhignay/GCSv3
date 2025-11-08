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
        self.timer.setInterval(150)

        # updates data in every 60 milliseconds
        self.timer.timeout.connect(self.break_data)
        self.timer.timeout.connect(self.update_plot_data)
        self.timer.timeout.connect(self.update_tlmText_data)
        self.timer.timeout.connect(self.state_Box)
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
        rawTlmBox = QLabel('   ', self) # nothing 
        rawTlmBox.move(5, 185)
        rawTlmBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        rawTlmBox.resize(324, 305) 

        # box for general vehile state
        timeDataBox = QLabel('   ', self) # nothing 
        timeDataBox.move(5, 10)
        timeDataBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        timeDataBox.resize(324, 170)

        # box for general vehile state
        stateDataBox = QLabel('   ', self) # nothing 
        stateDataBox.move(1655, 10)
        stateDataBox.setStyleSheet( "background-color: #FFFFFF;"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "border-radius :5px")
        stateDataBox.resize(260, 185)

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
        UTCLabel.move(140, 98)
        UTCLabel.setStyleSheet("background-color: #00FFFFFF")

    def TFAC_times(self):
        # tfac is the name of my flight computer, this function basically shows the on time and flight time sent by the fc

        # on time
        OnTimeLabel = QLabel('VOT:', self) 
        OnTimeLabel.setFont(QFont('default', 12))
        OnTimeLabel.move(203, 76)
        OnTimeLabel.setStyleSheet("background-color: #00FFFFFF")

        self.RealOnTime = QLabel('00:00:00', self)
        self.RealOnTime.setFont(QFont('default', 12))
        self.RealOnTime.move(240, 76)
        self.RealOnTime.setStyleSheet("background-color: #00FFFFFF")

        # flight time
        Flight_TimeLabel = QLabel('MET:', self)
        Flight_TimeLabel.setFont(QFont('default', 12))
        Flight_TimeLabel.move(200, 98)
        Flight_TimeLabel.setStyleSheet("background-color: #00FFFFFF")

        self.ActualFltTime = QLabel('00:00:00', self)
        self.ActualFltTime.setFont(QFont('default', 12))
        self.ActualFltTime.move(240, 98)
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
        secondLabelWDT.move(115, 120)
        secondLabelWDT.setStyleSheet("background-color: #00FFFFFF")

        # tlm Rate
        tlmRateLabel = QLabel('TLM Rate:', self) 
        tlmRateLabel.setFont(QFont('default', 12))
        tlmRateLabel.move(180, 120)
        tlmRateLabel.setStyleSheet("background-color: #00FFFFFF")

        self.tlmRate = QLabel('0.00', self)
        self.tlmRate.setFont(QFont('default', 12))
        self.tlmRate.move(257, 120)
        self.tlmRate.setStyleSheet("background-color: #00FFFFFF")

        hZlabel = QLabel('hZ', self) 
        hZlabel.setFont(QFont('default', 12))
        hZlabel.move(295, 120)
        hZlabel.setStyleSheet("background-color: #00FFFFFF")

    def TFACevents(self):
        # TFAC events main label

        eventsLbl = QLabel('TFAC Events', self) 
        eventsLbl.setFont(QFont('default', 17))
        eventsLbl.move(1730, 210)
        eventsLbl.setStyleSheet("background-color: #00FFFFFF")

        # calibration state stuff
        senScalibLbl = QLabel('0   Sensor Calibration:', self) 
        senScalibLbl.setFont(QFont('default', 12))
        senScalibLbl.move(1665, 260)
        senScalibLbl.setStyleSheet("background-color: #00FFFFFF")

        self.senScalib = QLabel('Complete', self) 
        self.senScalib.setFont(QFont('default', 12))
        self.senScalib.move(1835, 260)
        self.senScalib.setStyleSheet("background-color: #00FFFFFF")

        # vane deflection  stuuff
        vaneDeflLLbl = QLabel('1         Vane Test:', self) 
        vaneDeflLLbl.setFont(QFont('default', 12))
        vaneDeflLLbl.move(1665, 290)
        vaneDeflLLbl.setStyleSheet("background-color: #00FFFFFF")

        self.vandeDefl = QLabel('Complete', self) 
        self.vandeDefl.setFont(QFont('default', 12))
        self.vandeDefl.move(1835, 290)
        self.vandeDefl.setStyleSheet("background-color: #00FFFFFF")

        # iDLE  stuuff
        idleLbl = QLabel('2  Waiting for launch:', self) 
        idleLbl.setFont(QFont('default', 12))
        idleLbl.move(1665, 320)
        idleLbl.setStyleSheet("background-color: #00FFFFFF")

        self.idleLbl = QLabel('Complete', self) 
        self.idleLbl.setFont(QFont('default', 12))
        self.idleLbl.move(1835, 320)
        self.idleLbl.setStyleSheet("background-color: #00FFFFFF")

        # liftoff  stuuff
        liftoffLbl = QLabel('3             Liftoff:', self) 
        liftoffLbl.setFont(QFont('default', 12))
        liftoffLbl.move(1665, 350)
        liftoffLbl.setStyleSheet("background-color: #00FFFFFF")

        self.liftoff = QLabel('Complete', self) 
        self.liftoff.setFont(QFont('default', 12))
        self.liftoff.move(1835, 350)
        self.liftoff.setStyleSheet("background-color: #00FFFFFF")

        # hovering  stuuff
        hoveringLbl = QLabel('4           Hovering:', self) 
        hoveringLbl.setFont(QFont('default', 12))
        hoveringLbl.move(1665, 380)
        hoveringLbl.setStyleSheet("background-color: #00FFFFFF")

        self.hovering = QLabel('Complete', self) 
        self.hovering.setFont(QFont('default', 12))
        self.hovering.move(1835, 380)
        self.hovering.setStyleSheet("background-color: #00FFFFFF")

        # divert  stuuff
        hoveringLbl = QLabel('5             Divert:', self) 
        hoveringLbl.setFont(QFont('default', 12))
        hoveringLbl.move(1665, 410)
        hoveringLbl.setStyleSheet("background-color: #00FFFFFF")

        self.hovering = QLabel('Complete', self) 
        self.hovering.setFont(QFont('default', 12))
        self.hovering.move(1835, 410)
        self.hovering.setStyleSheet("background-color: #00FFFFFF")

        # landing  stuuff
        autoLandLbl = QLabel('6          Auto Land:', self) 
        autoLandLbl.setFont(QFont('default', 12))
        autoLandLbl.move(1665, 440)
        autoLandLbl.setStyleSheet("background-color: #00FFFFFF")

        self.autoLand = QLabel('Complete', self) 
        self.autoLand.setFont(QFont('default', 12))
        self.autoLand.move(1835, 440)
        self.autoLand.setStyleSheet("background-color: #00FFFFFF")

        # data Dump  stuuff
        dumpDataLbl = QLabel('7        Data Dump:', self) 
        dumpDataLbl.setFont(QFont('default', 12))
        dumpDataLbl.move(1665, 470)
        dumpDataLbl.setStyleSheet("background-color: #00FFFFFF")

        self.dumpData = QLabel('Complete', self) 
        self.dumpData.setFont(QFont('default', 12))
        self.dumpData.move(1835, 470)
        self.dumpData.setStyleSheet("background-color: #00FFFFFF")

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

        self.tvcStatus = QLabel("Active", self)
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

        allTlmDataPt1 = QLabel(' aX: \n aY: \n aZ: \n gX: \n gY: \n gZ: \n bTem: \n bAlt \n py1S: \n gFix: \n pXk: \n pYk: \n pZk: \n batV', self) 
        allTlmDataPt1.setFont(QFont('Futura', 10))
        allTlmDataPt1.move(15, 230)
        allTlmDataPt1.setStyleSheet("background-color: #00FFFFFF")

        self.imuRawDataPt1 = QLabel(' -00.0 \n -00.0 \n -00.0 \n -000.0 \n -000.0 \n -000.0 \n -00.0 \n -00.0 \n 00 \n 00 \n -00.0 \n -00.0 \n -00.0 \n 00.0', self) 
        self.imuRawDataPt1.setFont(QFont('Futura', 10))
        self.imuRawDataPt1.move(62, 230)                                                                                                                                                              
        self.imuRawDataPt1.setStyleSheet("background-color: #00FFFFFF")

        imuRawDatapt1_unitLbl =  QLabel(' mss \n mss \n mss \n rps \n rps \n rps \n °C \n m \n \n dmn \n m \n m \n m \n V', self)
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
        voltageUnitlbl.move(1760, 113)
        voltageUnitlbl.setStyleSheet("background-color: #00FFFFFF")

        tempLbl = QLabel('Temp:', self) 
        tempLbl.setFont(QFont('default', 11))
        tempLbl.move(1670, 136)
        tempLbl.setStyleSheet("background-color: #00FFFFFF")

        self.sysTemp = QLabel("00.000", self)
        self.sysTemp.setFont(QFont('default', 11))
        self.sysTemp.move(1710, 136)
        self.sysTemp.setStyleSheet("background-color: #00FFFFFF")

        tempunitLbl = QLabel('°C', self) 
        tempunitLbl.setFont(QFont('default', 11))
        tempunitLbl.move(1757, 136)
        tempunitLbl.setStyleSheet("background-color: #00FFFFFF")

        vehMass = QLabel('Mass: 0.9kg', self) 
        vehMass.setFont(QFont('default', 11))
        vehMass.move(1670, 159)
        vehMass.setStyleSheet("background-color: #00FFFFFF")

        tlmSignalbl = QLabel('Signal:', self) 
        tlmSignalbl.setFont(QFont('default', 11))
        tlmSignalbl.move(1784, 90)
        tlmSignalbl.setStyleSheet("background-color: #00FFFFFF")

        self.tlmSignal = QLabel("-00.00", self)
        self.tlmSignal.setFont(QFont('default', 11))
        self.tlmSignal.move(1835, 90)
        self.tlmSignal.setStyleSheet("background-color: #00FFFFFF")

        tlmSigunitLbl = QLabel('dBm', self) 
        tlmSigunitLbl.setFont(QFont('default', 11))
        tlmSigunitLbl.move(1862, 90)
        tlmSigunitLbl.setStyleSheet("background-color: #00FFFFFF")

        sivLabel = QLabel('Sats:', self) 
        sivLabel.setFont(QFont('default', 11))
        sivLabel.move(1784, 113)
        sivLabel.setStyleSheet("background-color: #00FFFFFF")

        self.sats = QLabel("000", self)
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
        posUncunitLbl.move(1884, 136)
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
        edfControllbl = QLabel('EDF Controls', self) 
        edfControllbl.setFont(QFont('default', 17))
        edfControllbl.move(655, 275)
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

        # self.servoLockedState = QLabel('WARNING: Servos Unlocked', self) 
        # self.servoLockedState.setFont(QFont('default', 14))
        # self.servoLockedState.move(1150, 308)
        # self.servoLockedState.setStyleSheet("background-color: #00FFFFFF")

        vehicleLaunchLabel = QLabel('Vehicle Control', self) 
        vehicleLaunchLabel.setFont(QFont('default', 17))
        vehicleLaunchLabel.move(1190, 665)
        vehicleLaunchLabel.setStyleSheet("background-color: #00FFFFFF")


 ######################################################################### Buttons ######################################################################################
    
    def transmitPushButtons(self):
        # edf buttons
        edfHighThrustButton = QPushButton('Motors 70%', self)
        edfHighThrustButton.setFont(QFont("Futura", 16))
        edfHighThrustButton.setStyleSheet("background-color: #FFA500")
        edfHighThrustButton.resize(245, 60)
        edfHighThrustButton.move(597,344)

        edfIDLEButton = QPushButton('Motors COOLDOWN', self)
        edfIDLEButton.setFont(QFont("Futura", 16))
        edfIDLEButton.setStyleSheet("background-color: #87CEFA")
        edfIDLEButton.resize(245, 60)
        edfIDLEButton.move(597,410)

        edfShutdownButton = QPushButton('Motors SHUTDOWN', self)
        edfShutdownButton.setFont(QFont("Futura", 16))
        edfShutdownButton.setStyleSheet("background-color: #0BDA51")
        edfShutdownButton.resize(245, 60)
        edfShutdownButton.move(597,476)

        # camera buttons
        cameraOnButton = QPushButton('CAMERA ON', self)
        cameraOnButton.setFont(QFont("Futura", 16))
        cameraOnButton.setStyleSheet("background-color: #39FF14")
        cameraOnButton.resize(245, 80)
        cameraOnButton.move(597,660)

        cameraOffButton = QPushButton('CAMERA OFF', self)
        cameraOffButton.setFont(QFont("Futura", 16))
        cameraOffButton.setStyleSheet("background-color: #7CB9E8")
        cameraOffButton.resize(245, 80)
        cameraOffButton.move(597,750)

        # sensor calibrayshun buttons
        calibAccelButton = QPushButton('Calibrate Accels', self)
        calibAccelButton.setFont(QFont("Futura", 16))
        calibAccelButton.setStyleSheet("background-color: #00BFFF")
        calibAccelButton.resize(245, 45)
        calibAccelButton.move(878,345)

        calibGyroButton = QPushButton('Calibrate Gyros', self)
        calibGyroButton.setFont(QFont("Futura", 16))
        calibGyroButton.setStyleSheet("background-color: #00BFFF")
        calibGyroButton.resize(245, 45)
        calibGyroButton.move(878,395)

        calibBaroButton = QPushButton('Calibrate Baro', self)
        calibBaroButton.setFont(QFont("Futura", 16))
        calibBaroButton.setStyleSheet("background-color: #00BFFF")
        calibBaroButton.resize(245, 45)
        calibBaroButton.move(878,445)

        calibLidarButton = QPushButton('Calibrate LiDAR', self)
        calibLidarButton.setFont(QFont("Futura", 16))
        calibLidarButton.setStyleSheet("background-color: #00BFFF")
        calibLidarButton.resize(245, 45)
        calibLidarButton.move(878,495)

        # vehicle test buttons
        tvcTestButton = QPushButton('TVC Test', self)
        tvcTestButton.setFont(QFont("Futura", 16))
        tvcTestButton.setStyleSheet("background-color: #FFC000")
        tvcTestButton.resize(245, 80)
        tvcTestButton.move(875,660)

        edfTestButton = QPushButton('EDF Test', self)
        edfTestButton.setFont(QFont("Futura", 16))
        edfTestButton.setStyleSheet("background-color: #FF5F1F")
        edfTestButton.resize(245, 80)
        edfTestButton.move(875,750)

        # servo control buttons
        lockServoButton = QPushButton('Lock Servos', self)
        lockServoButton.setFont(QFont("Futura", 16))
        lockServoButton.setStyleSheet("background-color: #7FFF00")
        lockServoButton.resize(245, 55)
        lockServoButton.move(1150,340)

        unlockServoButton = QPushButton('Unlock Servos', self)
        unlockServoButton.setFont(QFont("Futura", 16))
        unlockServoButton.setStyleSheet("background-color: #EC5800")
        unlockServoButton.resize(245, 55)
        unlockServoButton.move(1150,400)

        minusOneDegButton = QPushButton('-1°', self)
        minusOneDegButton.setFont(QFont("Futura", 16))
        minusOneDegButton.setStyleSheet("background-color: #3E8EDE")
        minusOneDegButton.resize(118, 40)
        minusOneDegButton.move(1150,462)

        plusOneDegButton = QPushButton('+1°', self)
        plusOneDegButton.setFont(QFont("Futura", 16))
        plusOneDegButton.setStyleSheet("background-color: #2774AE")
        plusOneDegButton.resize(118, 40)
        plusOneDegButton.move(1275,462)

        minusTwoDegButton = QPushButton('-2°', self)
        minusTwoDegButton.setFont(QFont("Futura", 16))
        minusTwoDegButton.setStyleSheet("background-color: #3E8EDE")
        minusTwoDegButton.resize(118, 40)
        minusTwoDegButton.move(1150,510)

        plusTwoDegButton = QPushButton('+2°', self)
        plusTwoDegButton.setFont(QFont("Futura", 16))
        plusTwoDegButton.setStyleSheet("background-color: #2774AE")
        plusTwoDegButton.resize(118, 40)
        plusTwoDegButton.move(1275,510)

        minusThreeDegButton = QPushButton('-3°', self)
        minusThreeDegButton.setFont(QFont("Futura", 16))
        minusThreeDegButton.setStyleSheet("background-color: #3E8EDE")
        minusThreeDegButton.resize(118, 40)
        minusThreeDegButton.move(1150,560)

        plusThreeDegButton = QPushButton('+3°', self)
        plusThreeDegButton.setFont(QFont("Futura", 16))
        plusThreeDegButton.setStyleSheet("background-color: #2774AE")
        plusThreeDegButton.resize(118, 40)
        plusThreeDegButton.move(1275,560)

        # vehicle control buttons
        autoLaunchButton = QPushButton('Auto-Launch', self)
        autoLaunchButton.setFont(QFont("Futura", 16))
        autoLaunchButton.setStyleSheet("background-color: #7FFF00")
        autoLaunchButton.resize(245, 55)
        autoLaunchButton.move(1150,720)

        vehicleLandButton = QPushButton('Land Vehicle', self)
        vehicleLandButton.setFont(QFont("Futura", 16))
        vehicleLandButton.setStyleSheet("background-color: #EC5800")
        vehicleLandButton.resize(245, 55)
        vehicleLandButton.move(1150,780)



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

        self.oriX_val = [randint(-10,1000) for _ in range(100)]

        self.oriX_graphLine = self.oriX_Graph.plot(time, self.oriX_val)

        # ori Y
        self.oriY_Graph = pg.PlotWidget(self)
        self.oriY_Graph.setGeometry(670, 11, 305, 165)
        self.oriY_Graph.setTitle('Orientation Y', size="10pt")
        self.oriY_Graph.setLabel('left', 'degrees', **styles)
        self.oriY_Graph.setLabel('bottom', 'Time (sec)', **styles)

        # we do this for every graph, 100 points for time and 100 random points for the actual value
        self.oriY_val = [randint(-10,1000) for _ in range(100)]

        # plot the altitude value and time
        self.oriY_graphLine = self.oriY_Graph.plot(time, self.oriY_val)

        # ori Z
        self.oriZ_Graph = pg.PlotWidget(self)
        self.oriZ_Graph.setGeometry(1000, 11, 305, 165)
        self.oriZ_Graph.setTitle('Orientation Z', size="10pt")
        self.oriZ_Graph.setLabel('left', 'degrees', **styles)
        self.oriZ_Graph.setLabel('bottom', 'Time (sec)', **styles)

        self.oriZ_val = [randint(-100,1000) for _ in range(100)]

        self.oriZ_graphLine = self.oriZ_Graph.plot(time, self.oriZ_val)

        # altitude
        self.altitudeGraph = pg.PlotWidget(self)
        self.altitudeGraph.setGeometry(1330, 11, 305, 165)
        self.altitudeGraph.setTitle('Altitude', size="10pt")
        self.altitudeGraph.setLabel('left', 'm (AGL)', **styles)
        self.altitudeGraph.setLabel('bottom', 'Time (sec)', **styles)

        self.alt_val = [randint(-100,1000) for _ in range(100)]# type: ignore

        self.altitue_graphLine = self.altitudeGraph.plot(time, self.alt_val)

        # throttle
        self.throttle_Graph = pg.PlotWidget(self)
        self.throttle_Graph.setGeometry(1662, 549, 245, 240)
        self.throttle_Graph.setTitle('Throttle', size="10pt")
        self.throttle_Graph.setLabel('left', 'Percent', **styles)
        self.throttle_Graph.setLabel('bottom', 'Time (sec)', **styles)

        self.throttleVal = [randint(1,100) for _ in range(100)]

        self.throttle_line = self.throttle_Graph.plot(time, self.throttleVal)

        # gyroscope plots
        self.gyros_graph = pg.PlotWidget(self)
        self.gyros_graph.setGeometry(7, 835, 312, 165)
        self.gyros_graph.setTitle('Gyros', size="10pt")
        self.gyros_graph.setLabel('left', 'rad/s', **styles)
        self.gyros_graph.setLabel('bottom', 'Time (sec)', **styles)

        self.gXVal = [randint(-100,1000) for _ in range(100)]
        self.gYVal = [randint(-100,1000) for _ in range(100)]
        self.gZVal = [randint(-100,1000) for _ in range(100)]

        self.gXLine = self.gyros_graph.plot(time, self.gXVal, pen='r')
        self.gYLine = self.gyros_graph.plot(time, self.gYVal, pen='b')
        self.gZLine = self.gyros_graph.plot(time, self.gZVal, pen='g')

        # vel plots
        self.velGraph = pg.PlotWidget(self)
        self.velGraph.setGeometry(7, 660, 312, 165)
        self.velGraph.setTitle('Velocity', size="10pt")
        self.velGraph.setLabel('left', 'm/s', **styles)
        self.velGraph.setLabel('bottom', 'Time (sec)', **styles)

        self.velVal = [randint(-10,10) for _ in range(100)]

        self.velocityLine = self.velGraph.plot(time, self.velVal)

        # pos plots
        self.positionGraph = pg.PlotWidget(self)
        self.positionGraph.setGeometry(7, 496, 312, 150)
        self.positionGraph.setTitle('Position', size="10pt")
        self.positionGraph.setLabel('left', 'm', **styles)
        self.positionGraph.setLabel('bottom', 'Time (sec)', **styles)

        self.posVal = [randint(-10,10) for _ in range(100)]

        self.posLine = self.positionGraph.plot(time, self.posVal)

##################################################################### Read and Parse Data ######################################################################################

    def break_data(self):
        # pre splitting stuff
        allData = ser.readline()
        allData = allData.decode()
        allData = allData.strip()
        
        # split data
        allData = str(allData)
        
        # your data should be printed to the serial monitor in this order (separated by commas) acc X, acc Y, acc Z, gyro X, gyro Y, gyro Z, temp, baro alt, pyro 1 state, pyro 2 state, gps fix, kalman position X, kalman position Y, kalman pos Z, battery volt, vel x, vel y, vel z, ori x, ori y, ori z, baro pressure, lidar altitude, pyro 2 state, gps siv, inertia pos x, intertial pos y, interial pos z, system state, watchdog, on time, flight time, tlm rate, tlm signal, position uncertainity, vel uncertainity, tvc status, tvc x+, tvc y+, tvc x-, tvcy-
        # print each data packet in one line (use Serial.print(); for everything except the last value)

        self.accX, self.accY, self.accZ, self.gyroX, self.gyroY, self.gyroZ, self.baroTemp, self.baroAlt, self.py1State, self.gpsFix, self.kposX, self.kposY, self.kposZ, self.realbatVolt, self.velX, self.velY, self.velZ, self.oriX, self.oriX, self.oriY, self.oriZ, self.baroPres, self.lidarAlt, self.py2State, self.gpsSats, self.iposX, self.iposY, self.iposZ, self.realsysState, self.WDT, self.VOT, self.MET, self.tlmRte, self.tlmSig, self.realPosUnc, self.realVelUnc, self.throttle, self.realtvcStatus, self.tvcXpos, self.tvcYpos, self.tvcXneg, self.tvcYneg   = allData.split(',')  # type: ignore


##################################################################### Telemetry Data Update ######################################################################################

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
        self.alt_val.append(float(self.baroAlt))  # type: ignore
        self.altitue_graphLine.setData(self.alt_val)  # Update the data.

        # throttle plot
        self.throttleVal = self.throttleVal[1:]  # type: ignore # Remove the first
        self.throttleVal.append(float(self.throttle))  # type: ignore
        self.throttle_line.setData(self.throttleVal)  # Update the data.

        # gyro plot
        self.gXVal = self.gXVal[1:]  # type: ignore # Remove the first
        self.gXVal.append(float(self.gyroX))  # type: ignore
        self.gXLine.setData(self.gXVal)  # Update the data.

        self.gYVal = self.gYVal[1:]  # type: ignore # Remove the first
        self.gYVal.append(float(self.gyroY))  # type: ignore
        self.gYLine.setData(self.gYVal)  # Update the data.

        self.gZVal = self.gZVal[1:]  # type: ignore # Remove the first
        self.gZVal.append(float(self.gyroZ))  # type: ignore
        self.gZLine.setData(self.gZVal)  # Update the data.

        # velocity plot
        self.velVal = self.velVal[1:]  # type: ignore # Remove the first
        self.velVal.append(float(self.velX))  # type: ignore
        self.velocityLine.setData(self.velVal)  # Update the data.

        # SIV plot
        self.posVal = self.posVal[1:]  # type: ignore # Remove the first
        self.posVal.append(float(self.kposX))  # type: ignore
        self.posLine.setData(self.posVal)  # Update the data.

    def update_tlmText_data(self):
        # times
        now = datetime.now()

        current_time = now.strftime("%H:%M:%S")
        current_date = now.strftime("%Y-%m-%d")
        self.actualdate.setText(current_date)
        self.TimeUTC.setText(current_time)
        self.RealOnTime.setText(str(self.VOT))
        self.ActualFltTime.setText(str(self.MET))

        self.watchDogTimer.setText(str(self.WDT))
        self.tlmRate.setText(str(self.tlmRte))

        # state box other stuff

        self.state.setText(str(self.realsysState))
        self.batVolt.setText(str(self.realbatVolt))
        self.sysTemp.setText(str(self.baroTemp))
        self.tlmSignal.setText(str(self.tlmSig))
        self.sats.setText(str(self.gpsSats))
        self.posUnc.setText(str(self.realPosUnc))
        self.velUnc.setText(str(self.realVelUnc))

        # vane box stuff

        self.tvcStatus.setText(str(self.realtvcStatus))
        self.xposVal.setText(str(self.tvcXpos))
        self.xnegVal.setText(str(self.tvcXneg))
        self.yposVal.setText(str(self.tvcYpos))
        self.ynegVal.setText(str(self.tvcYneg))
        
        # all tlm box data
        # aX: aY: aZ: gX: gY: gZ: vX: vY: vZ: SIV: lat: lon: alt:
        self.imuRawDataPt1.setText('  ' + str(self.accX) + ' \n ' + str(self.accY) + ' \n ' + str(self.accZ) + ' \n ' + str(self.gyroX) + ' \n ' + str(self.gyroY) + ' \n ' + 
                                  str(self.gyroZ) + ' \n ' + str(self.baroTemp) + ' \n ' + str(self.baroAlt) + ' \n ' + str(self.py1State) + ' \n ' +
                                  str(self.gpsFix) + ' \n ' + str(self.kposX) + ' \n ' + str(self.kposY) + ' \n ' + str(self.kposZ) + ' \n ' + str(self.realbatVolt))


        # GPSVelX: GPSVelY: GPSVelZ:
        self.imuRawDataPt2.setText('  ' + str(self.velX) + ' \n ' + str(self.velY) + ' \n ' + str(self.velZ) + ' \n ' + str(self.oriX) + ' \n ' + str(self.oriY) + ' \n ' + 
                                  str(self.oriZ) + ' \n ' + str(self.baroPres) + ' \n ' + str(self.lidarAlt) + ' \n ' + str(self.py2State) + ' \n ' +
                                  str(self.gpsSats) + ' \n ' + str(self.iposX) + ' \n ' + str(self.iposY) + ' \n ' + str(self.iposZ) + ' \n ' + str(self.realsysState))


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
        elif (int(self.realsysState) == 2):
            statestr = "ASCENT"
            color =  "#ADD8E6" # light blue
        elif (int(self.realsysState) == 3):
            statestr = "DESCENT"
            color = "#FFC933" # yellow
        elif (int(self.realsysState) == 4 or int(self.realsysState) == 5):
            statestr = "LANDED"
            color = "#64EDD2" # teal

        self.sysState.setText(statestr) 
        self.sysState.setStyleSheet( "background-color:" + color + ";"
                                    "border-style: solid;"
                                    "border-width: 1px;"
                                    "border-color: #000000;"
                                    "font-size: 14pt;"
                                    "border-radius :5px")
##################################################################### End of GUI Class ######################################################################################


ser = serial.Serial('COM4') # replace with your COM port

# style, font and colors for all the plots
pg.setConfigOption('background', 'white')
pg.setConfigOption('foreground', 'k')
styles = {'color':'black', 'font-size':'12px'}

app = QApplication(sys.argv)
window = GUI()
window.show()

sys.exit(app.exec_())