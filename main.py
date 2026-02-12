import time
from plyer import notification

# notification.notify(title ="Hello Brother", message="GetUp Bro It's time to change your life!")

def Motivation_Alert():
    while True:
        notification.notify(
            title="Motivation_Alert",
            message="Getup Raushan Brother \nIt's time to change your life\nNo one want to see your success!",
            timeout=10
        )
        # time.sleep(3600)  # remind every hour
        time.sleep(5)  #  In second
        
Motivation_Alert()        

#    Terminate the program :-   "ctrl+C"
