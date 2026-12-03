from ThiefMenu import menu
class stealableVehicalMenu(menu):
    def __init__(self):
        super().__init__()
        self.vehicalOnLifter = None
        self.vehicals = []
        self.parts = []
        self.loadedVehical = None
    
    def assignIconFunctions(self):
        self.icons["backButton"].bindFunction(lambda : self.main.changeMenu("mainMenu"))
        self.icons["vehicalsListBox"].bindFunctionToChange(self.loadVehcial)

    def initialise(self, kwargs):
        self.reload()
    
    def reload(self):
        self.loadFile()
        self.populateVehicalsList()
    
    def getReloadFunction(self):
        return self.reload

    def populateVehicalsList(self):
        self.icons["vehicalsListBox"].clear()
        for i in self.vehicals:
            self.icons["vehicalsListBox"].append(i["id"])
    
    def loadFile(self):
        self.vehicalOnLifter = self.main.playerDataManager.loadData("currentStolenCarId")
        self.vehicals = self.main.playerDataManager.loadData("savedStealableCar")
        self.parts = self.main.playerDataManager.loadData("savedCarParts")

    def loadVehcial(self):
        index = self.icons["vehicalsListBox"].getIndex()
        if len(index) == 0:
            return None
        self.loadedVehical = self.vehicals[index[0]]
        self.icons["vehicalNameLabel"].set(self.loadedVehical["id"])
        self.icons["wasStolenOptionBox"].setSelectedOption(self.loadedVehical["wasStolen"])
        self.icons["timeStolenEntry"].set(self.loadedVehical["timeStolen"])
        
