from subject import subject
from calculations import * 
def run():
    obj = subject(72.0,100.0,39.0,1.2,37.0,450.0,65.0,120.0)
    
    WBGT = WetBulbGlobeTemperature()
    print("Wet Bulb Globe Temperature: ", WBGT)
    
if __name__ == "__main__":
    run()