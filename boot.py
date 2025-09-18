# This file is executed on every boot (including wake-boot from deepsleep)
#import esp
#esp.osdebug(None)
#import webrepl
#webrepl.start()
from wi_fi_connect import connect_to_wifi
from timer_menager import sync_time

try:
    connect_to_wifi()
    sync_time()
    import core
except:
    import core


