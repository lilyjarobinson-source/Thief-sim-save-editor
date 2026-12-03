from ThiefMenu import menu
class cheatMenu(menu):
    def __init__(self):
        super().__init__()
        self.saveManually = True
    
    def assignIconFunctions(self):
        self.icons["loadButton"].bindFunction(self.reload)
        self.icons["saveButton"].bindFunction(self.saveFile)
        self.icons["openDoorsButton"].bindFunction(self.openDoors)
        self.icons["breakWindowsButton"].bindFunction(self.breakDoors)
        self.icons["paranoiaButton"].bindFunction(self.makeParanoid)
        self.icons["calmButton"].bindFunction(self.makeCalm)
        self.icons["forgetButton"].bindFunction(self.forgetRoutines)
        self.icons["learnButton"].bindFunction(self.learnRoutines)
        self.icons["tpItemsButton"].bindFunction(self.tpItemsToPlayer)
        self.icons["tpCarButton"].bindFunction(self.tpCarToPlayer)
        self.icons["backButton"].bindFunction(lambda : self.main.changeMenu("mainMenu"))
        self.icons["saveWhenButton"].bindFunction(self.toggleSaveManually)
    
    def initialise(self, kwargs):
        self.reload()
    
    def reload(self):
        self.savedItems = self.main.itemsDataManager.loadItems("items")
        
        self.dataSingleVariables = {
            "cash" : None,
            "experience" : None,
            "skillPoints" : None,
            "currentVehicleId" : None,
            "isDoingTutorial" : None,
            "level" : None,
            "hour" : None,
            "minutes" : None,
            "day" : None,
            "hardmode" : None,
            "isNewGamePlus" : None,
            "turnDay" : None,
            "savedKeyInCarStealer" : None,
            "maxWarning" : None,
            "timesNoticed" : None,
            "currentContract" : None,
            "isHousePurchased" : None,
            "currentStolenCarId" : None,
        }
        
        self.dataMultiVariables = self.main.playerDataManager.loadData()

        for i in self.dataSingleVariables:
            self.dataSingleVariables[i] = self.dataMultiVariables.pop(i)
        
        self.nameData = self.main.readFile("name_")[4:-1]
        positionData = self.main.readFile("position_")[3:]
        self.sceneData = self.main.readFile("scene_")[4:-1]
        slottedItemsData = self.main.readFile("slottedItems")[3:]
        vehiclePositionData = self.main.readFile("vehicleposition_")[3:]
        vehicleRotationData = self.main.readFile("vehiclerotation_")[3:]

        self.playerX = positionData.split("x")[1].split(",")[0][2:]
        self.playerY = positionData.split("y")[1].split(",")[0][2:]
        self.playerZ = positionData.split("z")[1].split(",")[0][2:-1]

        self.vehicalX = vehiclePositionData.split("x")[1].split(",")[0][2:]
        self.vehicalY = vehiclePositionData.split("y")[1].split(",")[0][2:]
        self.vehicalZ = vehiclePositionData.split("z")[1].split(",")[0][2:-1]

        self.vehicalRotationX = vehicleRotationData.split("x")[1].split(",")[0][2:]
        self.vehicalRotationY = vehicleRotationData.split("y")[1].split(",")[0][2:]
        self.vehicalRotationZ = vehicleRotationData.split("z")[1].split(",")[0][2:-1]

        slottedItemsData = slottedItemsData.split("}")[:-2]
        self.slottedItemsData = []
        for i in slottedItemsData:
            item = {"slotId" : 0, "itemId" : ""}
            item["slotId"] = i.split("slotId")[1].split(",")[0][2:]
            item["itemId"] = i.split("itemId")[1][3:-1]
            self.slottedItemsData.append(item)
            

    def saveFile(self):
        self.main.itemsDataManager.saveItems(self.savedItems)
        
        dataDict = self.main.playerDataManager.loadData()
        
        for i in self.dataSingleVariables:
            dataDict[i] = self.dataSingleVariables[i]

        for i in self.dataMultiVariables:
            dataDict[i] = self.dataMultiVariables[i]

        self.main.playerDataManager.saveData(dataDict)
        
        self.main.writeFileStealth("name_", f"\"{self.nameData}\"")
        self.main.writeFileStealth("position_", "{" + f"\"x\":{self.playerX},\"y\":{self.playerY},\"z\":{self.playerZ}" + "}")
        self.main.writeFileStealth("scene_", f"\"{self.sceneData}\"")
        
        content = "{\"savedItems\":["
        for i in self.slottedItemsData:
            content += "{" + f"\"slotId\":{i['slotId']},\"itemId\":\"{i['itemId']}\"" + "},"
        self.main.writeFileStealth("slottedItems", f"{content[:-1]}]" + "}")
        self.main.writeFileStealth("vehicleposition_", "{" + f"\"x\":{self.vehicalX},\"y\":{self.vehicalY},\"z\":{self.vehicalZ}" + "}")
        self.main.writeFile("vehiclerotation_", "{" + f"\"x\":{self.vehicalRotationX},\"y\":{self.vehicalRotationY},\"z\":{self.vehicalRotationZ}" + "}")

    def checkToSave(self):
        if not self.saveManually:
            self.saveFile()

    def openDoors(self):
        for i in range(len(self.dataMultiVariables["doorsSaved"])):
            self.dataMultiVariables["doorsSaved"][i]["isOpen"] = "true"
        self.checkToSave()

    def breakDoors(self):
        for i in range(len(self.dataMultiVariables["doorsSaved"])):
            self.dataMultiVariables["doorsSaved"][i]["isBroken"] = "true"
        self.checkToSave()

    def makeParanoid(self):
        for i in range(len(self.dataMultiVariables["savedHouses"])):
            self.dataMultiVariables["savedHouses"][i]["paranoidPercent"] = "1.0"
        for i in range(len(self.dataMultiVariables["savedLocations"])):
            self.dataMultiVariables["savedLocations"][i]["alertPercent"] = "1.0"
        self.checkToSave()

    def makeCalm(self):
        for i in range(len(self.dataMultiVariables["savedHouses"])):
            self.dataMultiVariables["savedHouses"][i]["paranoidPercent"] = "0.0"
        for i in range(len(self.dataMultiVariables["savedLocations"])):
            self.dataMultiVariables["savedLocations"][i]["alertPercent"] = "0.0"
        self.checkToSave()

    def forgetRoutines(self):
        keys = ["firstRoutineSectionKnown", "secondRoutineSectionKnown", "thirdRoutineSectionKnown", "fourthRoutineSectionKnown"]
        for i in range(len(self.dataMultiVariables["savedHouses"])):
            for x in keys:
                self.dataMultiVariables["savedHouses"][i][x] = "false"
        self.checkToSave()

    def learnRoutines(self):
        keys = ["firstRoutineSectionKnown", "secondRoutineSectionKnown", "thirdRoutineSectionKnown", "fourthRoutineSectionKnown"]
        for i in range(len(self.dataMultiVariables["savedHouses"])):
            for x in keys:
                self.dataMultiVariables["savedHouses"][i][x] = "true"
        self.checkToSave()
    
    def tpItemsToPlayer(self):
        for i in range(len(self.savedItems)):
            if self.savedItems[i]["storagedIn"] == self.sceneData:
                self.savedItems[i]["position"]["x"] = self.playerX
                self.savedItems[i]["position"]["y"] = self.playerY
                self.savedItems[i]["position"]["z"] = self.playerZ
        self.checkToSave()
    
    def tpCarToPlayer(self):
        self.vehicalX = self.playerX
        self.vehicalY = self.playerY
        self.vehicalZ = self.playerZ
        
        self.checkToSave()

    def toggleSaveManually(self):
        self.saveManually = not self.saveManually
        self.icons["saveWhenButton"].set("Save manually" if self.saveManually else "Save on button press")
