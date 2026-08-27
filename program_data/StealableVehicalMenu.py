from ThiefMenu import menu
class stealableVehicalMenu(menu):
    def initialise(self, kwargs):
        pass
    
    def reload(self):
        self.loadFile()
    
    def getReloadFunction(self):
        return self.reload
    
    def loadFile(self, root):
        self.location = self.path + "\\playerdata"
        file = open(self.location, "r")
        contents = file.read()
        file.close()

        self.preData = contents[0:3]

        savedPlayerCars = contents.split("savedVehicles")[1].split("savedVehicleSkins")[0].split("}")
        savedVanSkins = contents.split("savedVehicleSkins")[1].split("savedHouses")[0].split("}")
        
        self.savedPlayerCars = []
        for i in savedPlayerCars:
            item = {"id" : "", "isBought" : "", "currentSkinName" : ""}
            item["id"] = i.split("id")[1].split(",")[0][2:]
            item["isBought"] = i.split("isBought")[1].split(",")[0][2:]
            item["currentSkinName"] = i.split("currentSkinName")[1].split(",")[0][3:-1]
            self.savedPlayerCars.append(item)
            
        self.savedVanSkins = []
        for i in savedVanSkins:
            item = {"nameId" : "", "isBought" : ""}
            item["nameId"] = i.split("nameId")[1].split(",")[0][3:-1]
            item["isBought"] = i.split("isBought")[1].split(",")[0][2:]
            self.savedVanSkins.append(item)
    
