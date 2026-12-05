class subject():
    #constructor
    def __init__(self,bodyMass,hydration,airTemperature,windSpeed,coreTemperature,metabolicHeat,humidty,exposure):
        self.bodymass = bodyMass
        self.hydration = hydration
        self.airTemperature = airTemperature
        self.windSpeed = windSpeed
        self.coreTemp = coreTemperature
        self.metabolicHeat = metabolicHeat
        self.humidity = humidty
        self.exposure = exposure
    
    #getter functions
    def getBodyMass(self):
        return self.bodymass

    def getHydration(self):
        return self.hydration
    
    def getAirTemperature(self):
        return self.airTemperature
    
    def getWindspeed(self):
        return self.windSpeed
    
    def getMetabolicHeat(self):
        return self.metabolicHeat
    
    def getHumidity(self):
        return self.humidity
    
    def getExposure(self):
        return self.exposure
    
    def getSubject(self):
        return self.bodymass,self.hydration,self.airTemperature,self.windSpeed,self.metabolicHeat,self.humidity,self.exposure
    