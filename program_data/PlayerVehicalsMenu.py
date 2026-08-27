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
        self.icons["isBoughtOptionBox"].bindFunctionToKeypress(self.updateLoadedSkinData)
        self.icons["currentVehicalOptionBox"].bindFunctionToKeypress(self.getCurrentVehicalToId)
        self.icons["vanIsBoughtOptionBox"].bindFunctionToKeypress(self.setIsVanBought)
        self.icons["vanCurrentSkinNameOptionBox"].bindFunctionToKeypress(self.equipSkinFromOptionBox)
        
        self.icons["backButton"].bindFunction(lambda : self.main.changeMenu(2))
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
        self.location = self.path + "\\playerdata"
        file = open(self.location, "r")
        contents = file.read()
        file.close()

        self.preData = contents[0:3]

        self.currentVehicleId = contents.split("currentVehicleId")[1].split(",")[0][2:]

        savedPlayerVehicals = contents.split("savedVehicles")[1].split("savedVehicleSkins")[0].split("}")[:-1]
        savedVanSkins = contents.split("savedVehicleSkins")[1].split("savedHouses")[0].split("}")[:-1]

        savedStealableCar = contents.split("savedStealableCar")[1].split("savedCarParts")[0].split("}")[:-1]
        savedCarParts = contents.split("savedCarParts")[1].split("savedContracts")[0].split("}")[:-1]

        self.savedPlayerVehicals = []
        for i in savedPlayerVehicals:
            item = {"id" : "", "isBought" : "", "currentSkinName" : ""}
            item["id"] = i.split("id")[1].split(",")[0][2:]
            item["isBought"] = i.split("isBought")[1].split(",")[0][2:]
            item["currentSkinName"] = i.split("currentSkinName")[1].split(",")[0][3:-1]
            self.savedPlayerVehicals.append(item)
            
        self.savedVanSkins = []
        for i in savedVanSkins:
            item = {"nameId" : "", "isBought" : ""}
            item["nameId"] = i.split("nameId")[1].split(",")[0][3:-1]
            item["isBought"] = i.split("isBought")[1].split(",")[0][2:]
            self.savedVanSkins.append(item)

        self.savedStealableCar = []
        for i in savedStealableCar:
            item = {"id" : "", "wasStolen" : "", "timeStolen" : ""}
            item["id"] = i.split('"id"')[1].split(",")[0][2:-1]
            item["wasStolen"] = i.split("wasStolen")[1].split(",")[0][2:]
            item["timeStolen"] = i.split("timeStolen")[1].split(",")[0][2:]
            self.savedStealableCar.append(item)

        self.savedCarParts = []
        for i in savedCarParts:
            item = {"partName" : "", "carName" : "", "partId" : ""}
            item["partName"] = i.split("partName")[1].split(",")[0][3:-1]
            item["carName"] = i.split("carName")[1].split(",")[0][3:-1]
            item["partId"] = i.split("partId")[1].split(",")[0][3:-1]
            self.savedCarParts.append(item)
        
        file = open(self.path + "/vehicleposition_", "r")
        vehiclepositionData = file.read()[3:]
        file.close()
        
        file = open(self.path + "/vehiclerotation_", "r")
        vehiclerotationData = file.read()[3:]
        file.close()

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
        self.icons["currentVehicalOptionBox"].setSelectedOption("Hatchback" if self.currentVehicleId == "0" else "Van")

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
        file = open(self.path + "/vehicleposition_", "w")
        file.write(self.preData + '{"x":' + self.vehicalX + ',"y":' + self.vehicalY + ',"z":' + self.vehicalZ + '}')
        file.close()
        
        file = open(self.path + "/vehiclerotation_", "w")
        file.write(self.preData + '{"x":' + self.vehicalRotationX + ',"y":' + self.vehicalRotationY + ',"z":' + self.vehicalRotationZ + '}')
        file.close()
        
        self.hashFunction()

    def updateLoadedSkinData(self):
        if self.loadedSkin != None:
            self.loadedSkin["isBought"] = self.icons["isBoughtOptionBox"].get()

    def getDataToSave(self):
        self.savedPlayerVehicals[1]["isBought"] = self.icons["vanIsBoughtOptionBox"].get()
        self.savedPlayerVehicals[1]["currentSkinName"] = self.icons["vanCurrentSkinNameOptionBox"].get()

        
        if self.loadedSkin != None:
            for i in range(len(self.savedVanSkins)):
                if self.savedVanSkins[i]["nameId"] == self.loadedSkin["nameId"]:
                    self.savedVanSkins[i]["isBought"] = self.loadedSkin["isBought"]
                    break

    def getCurrentVehicalToId(self):
        vehical = self.icons["currentVehicalOptionBox"].get()

        self.currentVehicleId = "0" if vehical == "Hatchback" else "1"
        
    def savePlayerData(self):
        self.getDataToSave()
        
        file = open(self.path + "/playerdata", "r")
        content = file.read()
        file.close()

        contentsBefore = content.split("currentVehicleId")[0]
        contentsAfter = content.split("isDoingTutorial")[1]
        contentsToSave = contentsBefore + 'currentVehicleId":' + self.currentVehicleId + ',"isDoingTutorial' + contentsAfter
        content = contentsToSave

        contentsBefore = content.split("savedVehicles")[0]
        contentsAfter = content.split("savedVehicleSkins")[1]
        contentsToSave = contentsBefore + 'savedVehicles":['
        for i in self.savedPlayerVehicals:
            contentsToSave += '{"id":' + i["id"] + ',"isBought":' + i["isBought"] + ',"currentSkinName":"' + i["currentSkinName"] + '"},'
        contentsToSave = contentsToSave[:-1] + '],'
        contentsToSave += '"savedVehicleSkins' + contentsAfter
        content = contentsToSave

        contentsBefore = content.split("savedVehicleSkins")[0]
        contentsAfter = content.split("savedHouses")[1]
        contentsToSave = contentsBefore + 'savedVehicleSkins":['
        for i in self.savedVanSkins:
            contentsToSave += '{"nameId":"' + i["nameId"] + '","isBought":' + i["isBought"] + '},'
        contentsToSave = contentsToSave[:-1] + '],'
        contentsToSave += '"savedHouses' + contentsAfter
            
        '''
        file = open(self.path + "/playerdata", "r")
        contents = file.read()
        file.close()
        correct = True
        for i in range(len(contentsToSave)):
            if contentsToSave[i] != contents[i]:
                print("different at : " + str(i) + "\nWhere :     " + str(contentsToSave[i-20:i+20]) + "\nShould be : " + str(contents[i-20:i+20]))
                correct = False
                break
        print("Correct Yippee!") if correct else None
        #'''

        #'''
        file = open(self.path + "/playerdata", "w")
        file.write(contentsToSave)
        file.close()
        #'''

        self.hashFunction()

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












