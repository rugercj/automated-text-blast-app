from time import sleep
import serial
from curses import ascii

'''Run this file in your shell, the aim for this script is to try and allow you to
    send, read and delete messages from python, after playing around with this for a while i have
    realised that the most importain thing is good signal strength at the modem. For a full list of
    fuctions that a GSM modem is capable of google Haynes AT+ commands
    I have put the sleep function into many of the functions found within this script as it give the modem time
    to receive all the messages from the Mobile Network Operators servers'''

##set serial
ser = serial.Serial()

##Set port connection to USB port GSM modem 
ser.port = "COM3"

## set older phones to a baudrate of 9600 and new phones and 3G modems to 115200
##ser.baudrate = 9600
ser.baudrate = 115200
ser.timeout = 1
ser.open()
ser.write('AT+CMGF=1\r\n'.encode("ascii"))
##following line of code sets the prefered message storage area to modem memory
ser.write('AT+CPMS="ME","SM","ME"\r\n'.encode("ascii"))
 
def read_read_sms():
    ##returns all unread sms's on your sim card
    ser.write('AT+CMGS=1\r\n'.encode("ascii"))
    ser.read(100)
    ser.write('AT+CMGL="REC READ"\r\n'.encode("ascii"))
    ser.read(1)
    a = ser.readlines()
    for x in a:
        print (x)

print()