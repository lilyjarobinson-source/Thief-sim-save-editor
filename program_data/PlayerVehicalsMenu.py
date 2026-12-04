from ThiefMenu import menu
from tkinter import PhotoImage
class playerVehicalsMenu(menu):
    def __init__(self):
        super().__init__()
        self.preData = ""
        self.loadedSkin = None
        self.loadedSkinIndex = -1
        self.currentVehicleId = ""
        self.savedPlayerVehicals = None
        self.savedVanSkins = None
        self.savedStealableCar = None
        self.savedCarParts = None
        self.imageDictionary = None

    def assignIconFunctions(self):
        for i in ["Position", "Rotation"]:
            for x in ["X", "Y", "Z"]:
                self.icons[f"vehical{i}{x}Entry"].bindFunctionToKeypress(self.saveVehicalTranlation)
        self.icons["isBoughtOptionBox"].bindFunctionToChange(self.updateLoadedSkinData)
        self.icons["currentVehicalOptionBox"].bindFunctionToChange(self.getCurrentVehicalToId)
        self.icons["vanIsBoughtOptionBox"].bindFunctionToChange(self.setIsVanBought)
        self.icons["vanCurrentSkinNameOptionBox"].bindFunctionToChange(self.equipSkinFromOptionBox)

        self.icons["loadButton"].bindFunction(self.reload)
        self.icons["saveButton"].bindFunction(self.savePlayerData)
        
        self.icons["backButton"].bindFunction(lambda : self.main.changeMenu("mainMenu"))
        self.icons["vanSkinListBox"].bindFunctionToChange(self.loadVanSkin)
        self.icons["skinShowButton"].bindFunction(lambda : self.displayPicture(True))
        self.icons["skinSelectButton"].bindFunction(self.equipSkin)
    
    def initialise(self, kwargs):
        self.loadedSkin = None
        self.loadedSkinIndex = -1
        self.reload()
    
    def reload(self):
        self.icons["nameIdDisplayLabel"].set("")
        self.loadFile()
        self.loadPictures()
        self.displayPicture(True)
        self.displayData()

    def displayData(self):
        self.loadVanSkins()
        self.loadVanData()
        self.loadCurrentVehical()
        self.loadVehicalPosition()
    
    def loadFile(self):
        self.savedPlayerVehicals = self.main.playerDataManager.loadData("savedVehicles")
        self.savedVanSkins = self.main.playerDataManager.loadData("savedVehicleSkins")
        self.currentVehicleId = self.main.playerDataManager.loadData("currentVehicleId")
        
        vehiclepositionData = self.main.readFile("vehicleposition_")[3:]
        vehiclerotationData = self.main.readFile("vehiclerotation_")[3:]

        self.vehicalX = vehiclepositionData.split("x")[1].split(",")[0][2:]
        self.vehicalY = vehiclepositionData.split("y")[1].split(",")[0][2:]
        self.vehicalZ = vehiclepositionData.split("z")[1].split(",")[0][2:-1]

        self.vehicalRotationX = vehiclerotationData.split("x")[1].split(",")[0][2:]
        self.vehicalRotationY = vehiclerotationData.split("y")[1].split(",")[0][2:]
        self.vehicalRotationZ = vehiclerotationData.split("z")[1].split(",")[0][2:-1]
    

    def loadVanSkins(self):
        self.icons["vanSkinListBox"].clear()
        for i in self.savedVanSkins:
            self.icons["vanSkinListBox"].append(i["nameId"])

    def loadVanSkin(self):
        index = self.icons["vanSkinListBox"].getIndex()
        if len(index) == 0:
            return None
        self.loadedSkinIndex = index[0]
        self.loadedSkin = self.savedVanSkins[self.loadedSkinIndex]
        self.icons["nameIdDisplayLabel"].set(self.loadedSkin["nameId"])
        self.icons["isBoughtOptionBox"].setSelectedOption(self.loadedSkin["isBought"])
        self.displayPicture()

    def loadVanData(self):
        self.icons["vanIsBoughtOptionBox"].setSelectedOption(self.savedPlayerVehicals[1]["isBought"])
        self.icons["vanCurrentSkinNameOptionBox"].setSelectedOption(self.savedPlayerVehicals[1]["currentSkinName"])

    def setIsVanBought(self):
        self.savedPlayerVehicals[1]["isBought"] = self.icons["vanIsBoughtOptionBox"].get()
        self.savePlayerData()

    def equipSkinFromOptionBox(self):
        self.savedPlayerVehicals[1]["currentSkinName"] = self.icons["vanCurrentSkinNameOptionBox"].get()
        self.displayPicture(True)
        self.savePlayerData()

    def loadCurrentVehical(self):
        self.icons["currentVehicalOptionBox"].setSelectedOption("Van" if self.currentVehicleId == "1" else ("Hatchback" if self.currentVehicleId == "0" else "None"))

    def loadVehicalPosition(self):
        self.icons["vehicalPositionXEntry"].set(self.vehicalX)
        self.icons["vehicalPositionYEntry"].set(self.vehicalY)
        self.icons["vehicalPositionZEntry"].set(self.vehicalZ)
        self.icons["vehicalRotationXEntry"].set(self.vehicalRotationX)
        self.icons["vehicalRotationYEntry"].set(self.vehicalRotationY)
        self.icons["vehicalRotationZEntry"].set(self.vehicalRotationZ)

    def equipSkin(self):
        if self.loadedSkin != None:
            self.savedPlayerVehicals[1]["currentSkinName"] = self.loadedSkin["nameId"]
            self.icons["vanCurrentSkinNameOptionBox"].setSelectedOption(self.savedPlayerVehicals[1]["currentSkinName"])
            self.savePlayerData()

    def saveVehicalTranlation(self):
        self.main.writeFileStealth("vehicleposition_", "{" + f"\"x\":{self.vehicalX},\"y\":{self.vehicalY},\"z\":{self.vehicalZ}" + "}")
        self.main.writeFile("vehiclerotation_", "{" + f"\"x\":{self.vehicalRotationX},\"y\":{self.vehicalRotationY},\"z\":{self.vehicalRotationZ}" + "}")

    def updateLoadedSkinData(self):
        if self.loadedSkin != None:
            self.loadedSkin["isBought"] = self.icons["isBoughtOptionBox"].get()

    def getDataToSave(self):
        self.savedPlayerVehicals[1]["isBought"] = self.icons["vanIsBoughtOptionBox"].get()
        self.savedPlayerVehicals[1]["currentSkinName"] = self.icons["vanCurrentSkinNameOptionBox"].get()
        self.getCurrentVehicalToId()
        
        if self.loadedSkin != None:
            for i in range(len(self.savedVanSkins)):
                if self.savedVanSkins[i]["nameId"] == self.loadedSkin["nameId"]:
                    self.savedVanSkins[i]["isBought"] = self.loadedSkin["isBought"]
                    break

    def getCurrentVehicalToId(self):
        vehical = self.icons["currentVehicalOptionBox"].get()
        self.currentVehicleId = "0" if vehical == "Hatchback" else "1" if vehical == "Van" else ""
        
    def savePlayerData(self):
        self.getDataToSave()

        self.main.playerDataManager.saveData(self.currentVehicleId, "currentVehicleId")
        self.main.playerDataManager.saveData(self.savedPlayerVehicals, "savedVehicles")
        self.main.playerDataManager.saveData(self.savedVanSkins, "savedVehicleSkins")

    def loadPictures(self):
        location = "editor_data/images/"
        
        self.imageDictionary = {}

        self.imageDictionary.update({"front h" : PhotoImage(file=location + "front h.png")})
        self.imageDictionary.update({"rear h" : PhotoImage(file=location + "rear h.png")})
            
        for i in range(0, 7):
            self.imageDictionary.update({f"front {i}" : PhotoImage(file=location + f"front {i}.png")})
            self.imageDictionary.update({f"rear {i}" : PhotoImage(file=location + f"rear {i}.png")})
        
    def displayPicture(self, equippedSkin=False):
        self.icons["hatchBackImg1"].set(self.imageDictionary["front h"])
        self.icons["hatchBackImg2"].set(self.imageDictionary["rear h"])
        self.checkAndDisplayVanSkin(equippedSkin)

    def checkAndDisplayVanSkin(self, equippedSkin):
        if len(self.savedPlayerVehicals[1]["currentSkinName"]) == 0:
            self.savedPlayerVehicals[1]["currentSkinName"] = "van skin 0"
        value = self.savedPlayerVehicals[1]["currentSkinName"][-1] if equippedSkin else self.loadedSkinIndex
        try:
            self.imageDictionary[f"front {value}"]
            self.imageDictionary[f"rear {value}"]
        except:
            self.savedPlayerVehicals[1]["currentSkinName"] = "van skin 0"
            value = self.savedPlayerVehicals[1]["currentSkinName"][-1]
        finally:
            self.icons["vanImg1"].set(self.imageDictionary[f"front {value}"])
            self.icons["vanImg2"].set(self.imageDictionary[f"rear {value}"])












