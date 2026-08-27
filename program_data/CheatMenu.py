from ThiefMenu import menu
class cheatMenu(menu):
    def assignIconFunctions(self):
        self.icons["loadFileButtons"].bindFunction(self.reload)
        self.icons["saveFileButtons"].bindFunction(self.saveFile)
        self.icons["openDoorsButton"].bindFunction(self.openDoors)
        self.icons["breakWindowsButton"].bindFunction(self.breakDoors)
        self.icons["paranoiaButton"].bindFunction(self.makeParanoid)
        self.icons["calmButton"].bindFunction(self.makeCalm)
        self.icons["forgetButton"].bindFunction(self.forgetRoutines)
        self.icons["learnButton"].bindFunction(self.learnRoutines)
        self.icons["tpItemsButton"].bindFunction(self.tpItemsToPlayer)
        self.icons["tpCarButton"].bindFunction(self.tpCarToPlayer)
    
    def initialise(self, kwargs):
        self.reload()
    
    def reload(self):
        file = open(self.path + "/items", "r")
        contents = file.read()
        file.close()

        self.preData = contents[:3] 
        contents = contents[3:].split("[")
        contents[1] = contents[1].split("]")[0]
        items = contents[1].split("itemAssetName")
        self.savedItems = []
        for i in items[1:]:
            item = i.split(",")
            itemToSave = {"itemAssetName":"","id":"","position":{"x":0.0,"y":0.0,"z":0.0},"rotation":{"x":0.0,"y":0.0,"z":0.0},"parentName":"","stealableCarName":"","isPicked":"","durability":0.0,"storagedIn":""}
            for x in range(len(item)):
                item[x] = item[x].split('"')
            itemToSave["itemAssetName"] = item[0][2]
            itemToSave["id"] = item[1][3]
            itemToSave["position"]["x"] = item[2][4][1:]
            itemToSave["position"]["y"] = item[3][2][1:]
            itemToSave["position"]["z"] = item[4][2][1:-1]
            itemToSave["rotation"]["x"] = item[5][4][1:]
            itemToSave["rotation"]["y"] = item[6][2][1:]
            itemToSave["rotation"]["z"] = item[7][2][1:-1]
            itemToSave["parentName"] = item[8][3]
            itemToSave["stealableCarName"] = item[9][3]
            itemToSave["isPicked"] = item[10][2][1:]
            itemToSave["durability"] = item[11][2][1:]
            itemToSave["storagedIn"] = item[12][3]
            self.savedItems.append(itemToSave)
        

        
        file = open(self.path + "/playerdata", "r")
        contents = file.read()
        file.close()

        self.dataSingleVariables = {
            "cash" : contents.split("cash")[1].split(",")[0][2:],
            "experience" : contents.split("experience")[1].split(",")[0][2:],
            "skillPoints" : contents.split("skillPoints")[1].split(",")[0][2:],
            "currentVehicleId" : contents.split("currentVehicleId")[1].split(",")[0][2:],
            "isDoingTutorial" : contents.split("isDoingTutorial")[1].split(",")[0][2:],
            "level" : contents.split("level")[1].split(",")[0][2:],
            "hour" : contents.split("hour")[1].split(",")[0][2:],
            "minutes" : contents.split("minutes")[1].split(",")[0][2:],
            "day" : contents.split("day")[1].split(",")[0][2:],
            "hardmode" : contents.split("hardmode")[1].split(",")[0][2:],
            "isNewGamePlus" : contents.split("isNewGamePlus")[1].split(",")[0][2:],
            "turnDay" : contents.split("turnDay")[1].split(",")[0][2:],
            "savedKeyInCarStealer" : contents.split("savedKeyInCarStealer")[1].split(",")[0][3:-1],
            "maxWarning" : contents.split("maxWarning")[1].split(",")[0][2:],
            "timesNoticed" : contents.split("timesNoticed")[1].split(",")[0][2:],
            "currentContract" : contents.split("currentContract")[1].split(",")[0][3:-1],
            "isHousePurchased" : contents.split("isHousePurchased")[1].split(",")[0][2:],
            "currentStolenCarId" : contents.split("currentStolenCarId")[1].split(":")[0][1:-2],
        }

        self.dataMultiVariables = {
            "savedAuctions" : contents.split("savedAuctions")[1].split("savedSkills")[0],
            "savedSkills" : contents.split("savedSkills")[1].split("savedLocations")[0],
            "savedLocations" : contents.split("savedLocations")[1].split("savedAchievements")[0],
            "savedAchievements" : contents.split("savedAchievements")[1].split("savedVehicles")[0],
            "savedVehicles" : contents.split("savedVehicles")[1].split("savedVehicleSkins")[0],
            "savedVehicleSkins" : contents.split("savedVehicleSkins")[1].split("savedHouses")[0],
            "savedHouses" : contents.split("savedHouses")[1].split("savedHouseHints")[0],
            "savedHouseHints" : contents.split("savedHouseHints")[1].split("savedStealableCar")[0],
            "savedStealableCar" : contents.split("savedStealableCar")[1].split("savedCarParts")[0],
            "savedCarParts" : contents.split("savedCarParts")[1].split("savedContracts")[0],
            "savedContracts" : contents.split("savedContracts")[1].split("savedStory")[0],
            "savedStory" : contents.split("savedStory")[1].split("savedTutorials")[0],
            "savedTutorials" : contents.split("savedTutorials")[1].split("stolenItemsSaved")[0],
            "stolenItemsSaved" : contents.split("stolenItemsSaved")[1].split("doorsSaved")[0],
            "doorsSaved" : contents.split("doorsSaved")[1].split("wallsSaved")[0],
            "wallsSaved" : contents.split("wallsSaved")[1].split("currentStolenCarId")[0],
        }
        
        for i in self.dataMultiVariables.keys():
            self.dataMultiVariables[i] = self.dataMultiVariables[i].split("}")
            self.dataMultiVariables[i].pop(-1)

        savedAuctions = []
        for i in self.dataMultiVariables["savedAuctions"]:
            item = {"id" : 0, "isFav" : "", "isDone" : ""}
            item["id"] = i.split("id")[1].split(",")[0][2:]
            item["isFav"] = i.split("isFav")[1].split(",")[0][2:]
            item["isDone"] = i.split("isDone")[1].split(",")[0][2:]
            savedAuctions.append(item)
        self.dataMultiVariables["savedAuctions"] = savedAuctions

        savedSkills = []
        for i in self.dataMultiVariables["savedSkills"]:
            item = {"id" : 0, "isBought" : ""}
            item["id"] = i.split("id")[1].split(",")[0][3:-1]
            item["isBought"] = i.split("isBought")[1].split(",")[0][2:]
            savedSkills.append(item)
        self.dataMultiVariables["savedSkills"] = savedSkills

        savedLocations = []
        for i in self.dataMultiVariables["savedLocations"]:
            item = {"id" : 0, "alertPercent" : ""}
            item["id"] = i.split("id")[1].split(",")[0][3:-1]
            item["alertPercent"] = i.split("alertPercent")[1].split(",")[0][2:]
            savedLocations.append(item)
        self.dataMultiVariables["savedLocations"] = savedLocations

        savedAchievements = []
        for i in self.dataMultiVariables["savedAchievements"]:
            item = {"id" : 0, "currentProgress" : ""}
            item["id"] = i.split("id")[1].split(",")[0][3:-1]
            item["currentProgress"] = i.split("currentProgress")[1].split(",")[0][2:]
            savedAchievements.append(item)
        self.dataMultiVariables["savedAchievements"] = savedAchievements

        savedVehicles = []
        for i in self.dataMultiVariables["savedVehicles"]:
            item = {"id" : 0, "isBought" : "", "currentSkinName" : ""}
            item["id"] = i.split("id")[1].split(",")[0][2:]
            item["isBought"] = i.split("isBought")[1].split(",")[0][2:]
            item["currentSkinName"] = i.split("currentSkinName")[1].split(",")[0][3:-1]
            savedVehicles.append(item)
        self.dataMultiVariables["savedVehicles"] = savedVehicles

        savedVehicleSkins = []
        for i in self.dataMultiVariables["savedVehicleSkins"]:
            item = {"nameId" : "", "isBought" : ""}
            item["nameId"] = i.split("nameId")[1].split(",")[0][3:-1]
            item["isBought"] = i.split("isBought")[1].split(",")[0][2:]
            savedVehicleSkins.append(item)
        self.dataMultiVariables["savedVehicleSkins"] = savedVehicleSkins

        savedHouses = []
        for i in self.dataMultiVariables["savedHouses"]:
            item = {"id" : "", "isKnown" : "", "paranoidPercent" : "", "isFav" : "", "firstRoutineSectionKnown" : "", "secondRoutineSectionKnown" : "", "thirdRoutineSectionKnown" : "", "fourthRoutineSectionKnown" : ""}
            item["id"] = i.split("id")[1].split(",")[0][3:-1]
            item["isKnown"] = i.split("isKnown")[1].split(",")[0][2:]
            item["paranoidPercent"] = i.split("paranoidPercent")[1].split(",")[0][2:]
            item["isFav"] = i.split("isFav")[1].split(",")[0][2:]
            item["firstRoutineSectionKnown"] = i.split("firstRoutineSectionKnown")[1].split(",")[0][2:]
            item["secondRoutineSectionKnown"] = i.split("secondRoutineSectionKnown")[1].split(",")[0][2:]
            item["thirdRoutineSectionKnown"] = i.split("thirdRoutineSectionKnown")[1].split(",")[0][2:]
            item["fourthRoutineSectionKnown"] = i.split("fourthRoutineSectionKnown")[1].split(",")[0][2:]
            savedHouses.append(item)
        self.dataMultiVariables["savedHouses"] = savedHouses

        savedHouseHints = []
        for i in self.dataMultiVariables["savedHouseHints"]:
            item = {"id" : "", "isKnown" : "", "isDone" : "", "wasSeen" : "", "currentProgress" : "", "cameraUnlockDay" : "", "cameraUnlockHour" : ""}
            item["id"] = i.split('"id"')[1].split(",")[0][2:-1]
            item["isKnown"] = i.split("isKnown")[1].split(",")[0][2:]
            item["isDone"] = i.split("isDone")[1].split(",")[0][2:]
            item["wasSeen"] = i.split("wasSeen")[1].split(",")[0][2:]
            item["currentProgress"] = i.split("currentProgress")[1].split(",")[0][2:]
            item["cameraUnlockDay"] = i.split("cameraUnlockDay")[1].split(",")[0][2:]
            item["cameraUnlockHour"] = i.split("cameraUnlockHour")[1].split(",")[0][2:]
            savedHouseHints.append(item)
        self.dataMultiVariables["savedHouseHints"] = savedHouseHints

        savedStealableCar = []
        for i in self.dataMultiVariables["savedStealableCar"]:
            item = {"id" : "", "wasStolen" : "", "timeStolen" : ""}
            item["id"] = i.split('"id"')[1].split(",")[0][2:-1]
            item["wasStolen"] = i.split("wasStolen")[1].split(",")[0][2:]
            item["timeStolen"] = i.split("timeStolen")[1].split(",")[0][2:]
            savedStealableCar.append(item)
        self.dataMultiVariables["savedStealableCar"] = savedStealableCar

        savedCarParts = []
        for i in self.dataMultiVariables["savedCarParts"]:
            item = {"partName" : "", "carName" : "", "partId" : ""}
            item["partName"] = i.split("partName")[1].split(",")[0][3:-1]
            item["carName"] = i.split("carName")[1].split(",")[0][3:-1]
            item["partId"] = i.split("partId")[1].split(",")[0][3:-1]
            savedCarParts.append(item)
        self.dataMultiVariables["savedCarParts"] = savedCarParts

        savedContracts = []
        for i in self.dataMultiVariables["savedContracts"]:
            item = {"id" : "", "reputationPoints" : "", "isDone" : "", "isTaken" : ""}
            item["id"] = i.split("id")[1].split(",")[0][3:-1]
            item["reputationPoints"] = i.split("reputationPoints")[1].split(",")[0][2:]
            item["isDone"] = i.split("isDone")[1].split(",")[0][2:]
            item["isTaken"] = i.split("isTaken")[1].split(",")[0][2:]
            savedContracts.append(item)
        self.dataMultiVariables["savedContracts"] = savedContracts

        savedStory = []
        for i in self.dataMultiVariables["savedStory"]:
            item = {"id" : "", "isDone" : "", "dialogWasShown" : ""}
            item["id"] = i.split('"id"')[1].split(",")[0][2:-1]
            item["isDone"] = i.split("isDone")[1].split(",")[0][2:]
            item["dialogWasShown"] = i.split("dialogWasShown")[1].split(",")[0][2:]
            savedStory.append(item)
        self.dataMultiVariables["savedStory"] = savedStory

        savedTutorials = []
        for i in self.dataMultiVariables["savedTutorials"]:
            item = {"id" : "", "isKnown" : "", "wasShown" : ""}
            item["id"] = i.split("id")[1].split(",")[0][3:-1]
            item["isKnown"] = i.split("isKnown")[1].split(",")[0][2:]
            item["wasShown"] = i.split("wasShown")[1].split(",")[0][2:]
            savedTutorials.append(item)
        self.dataMultiVariables["savedTutorials"] = savedTutorials

        stolenItemsSaved = []
        for i in self.dataMultiVariables["stolenItemsSaved"]:
            item = {"id" : ""}
            item["id"] = i.split("id")[1].split(",")[0][3:-1]
            stolenItemsSaved.append(item)
        self.dataMultiVariables["stolenItemsSaved"] = stolenItemsSaved

        doorsSaved = []
        for i in self.dataMultiVariables["doorsSaved"]:
            item = {"id" : "", "isOpen" : "", "isLocked" : "", "isBroken" : "", "isTooled" : ""}
            item["id"] = i.split('"id"')[1].split(",")[0][2:-1]
            item["isOpen"] = i.split("isOpen")[1].split(",")[0][2:]
            item["isLocked"] = i.split("isLocked")[1].split(",")[0][2:]
            item["isBroken"] = i.split("isBroken")[1].split(",")[0][2:]
            item["isTooled"] = i.split("isTooled")[1].split(",")[0][2:]
            doorsSaved.append(item)
        self.dataMultiVariables["doorsSaved"] = doorsSaved

        wallsSaved = []
        for i in self.dataMultiVariables["wallsSaved"]:
            item = {"id" : "", "wallpaperName" : ""}
            item["id"] = i.split('"id"')[1].split(",")[0][2:-1]
            item["wallpaperName"] = i.split("wallpaperName")[1].split(",")[0][3:-1]
            wallsSaved.append(item)
        self.dataMultiVariables["wallsSaved"] = wallsSaved
        
        
        file = open(self.path + "/name_", "r")
        nameData = file.read()
        file.close()
        
        file = open(self.path + "/position_", "r")
        positionData = file.read()[3:]
        file.close()
        
        file = open(self.path + "/scene_", "r")
        self.sceneData = file.read()[4:-1]
        file.close()
        
        file = open(self.path + "/slottedItems", "r")
        slottedItemsData = file.read()[3:]
        file.close()
        
        file = open(self.path + "/vehicleposition_", "r")
        vehiclepositionData = file.read()[3:]
        file.close()

        file = open(self.path + "/vehiclerotation_", "r")
        vehiclerotationData = file.read()[3:]
        file.close()
        
        self.preData = nameData[:3]
        self.nameData = nameData[4:-1]

        self.playerX = positionData.split("x")[1].split(",")[0][2:]
        self.playerY = positionData.split("y")[1].split(",")[0][2:]
        self.playerZ = positionData.split("z")[1].split(",")[0][2:-1]

        self.vehicalX = vehiclepositionData.split("x")[1].split(",")[0][2:]
        self.vehicalY = vehiclepositionData.split("y")[1].split(",")[0][2:]
        self.vehicalZ = vehiclepositionData.split("z")[1].split(",")[0][2:-1]

        self.vehicalRotationX = vehiclerotationData.split("x")[1].split(",")[0][2:]
        self.vehicalRotationY = vehiclerotationData.split("y")[1].split(",")[0][2:]
        self.vehicalRotationZ = vehiclerotationData.split("z")[1].split(",")[0][2:-1]

        slottedItemsData = slottedItemsData.split("}")[:-2]
        self.slottedItemsData = []
        for i in slottedItemsData:
            item = {"slotId" : 0, "itemId" : ""}
            item["slotId"] = i.split("slotId")[1].split(",")[0][2:]
            item["itemId"] = i.split("itemId")[1][3:-1]
            self.slottedItemsData.append(item)
            

    def saveFile(self):
        contents = self.preData + '{"savedItems":['
        for i in self.savedItems:
            contents += '{"itemAssetName":"'
            contents += i["itemAssetName"] + '","id":"'
            contents += i["id"] + '","position":{"x":'
            contents += i["position"]["x"] + ',"y":'
            contents += i["position"]["y"] + ',"z":'
            contents += i["position"]["z"] + '},"rotation":{"x":'
            contents += i["rotation"]["x"] + ',"y":'
            contents += i["rotation"]["y"] + ',"z":'
            contents += i["rotation"]["z"] + '},"parentName":"'
            contents += i["parentName"] + '","stealableCarName":"'
            contents += i["stealableCarName"] + '","isPicked":'
            contents += i["isPicked"] + ',"durability":'
            contents += i["durability"] + ',"storagedIn":"'
            contents += i["storagedIn"] + '"},'
        contents += '],"savedStolenItems":[]}'
        file = open(self.path + "/items", "w")
        file.write(contents)
        file.close()
        
        content = self.preData + "{"
        keysFromSingle = list(self.dataSingleVariables.keys())
        keysFromMulti = list(self.dataMultiVariables.keys())
        
        for i in range(12):
            content += '"' + keysFromSingle[i] + '":' + self.dataSingleVariables[keysFromSingle[i]] + ","
        content += '"savedKeyInCarStealer":"' + self.dataSingleVariables["savedKeyInCarStealer"] + '",'
        for i in range(13, 15):
            content += '"' + keysFromSingle[i] + '":' + self.dataSingleVariables[keysFromSingle[i]] + ","
        content += '"currentContract":"' + self.dataSingleVariables["currentContract"] + '",'
        for i in range(16, 17):
            content += '"' + keysFromSingle[i] + '":' + self.dataSingleVariables[keysFromSingle[i]] + ","

        
        content += '"savedAuctions":['
        for i in self.dataMultiVariables["savedAuctions"]:
            content += '{"id":' + i["id"] + ',"isFav":' + i["isFav"] + ',"isDone":' + i["isDone"] + '},'
        content = content[:-1] + '],'

        content += '"savedSkills":['
        for i in self.dataMultiVariables["savedSkills"]:
            content += '{"id":"' + i["id"] + '","isBought":' + i["isBought"] + '},'
        content = content[:-1] + '],'

        content += '"savedLocations":['
        for i in self.dataMultiVariables["savedLocations"]:
            content += '{"id":"' + i["id"] + '","alertPercent":' + i["alertPercent"] + '},'
        content = content[:-1] + '],'

        content += '"savedAchievements":['
        for i in self.dataMultiVariables["savedAchievements"]:
            content += '{"id":"' + i["id"] + '","currentProgress":' + i["currentProgress"] + '},'
        content = content[:-1] + '],'

        content += '"savedVehicles":['
        for i in self.dataMultiVariables["savedVehicles"]:
            content += '{"id":' + i["id"] + ',"isBought":' + i["isBought"] + ',"currentSkinName":"' + i["currentSkinName"] + '"},'
        content = content[:-1] + '],'

        content += '"savedVehicleSkins":['
        for i in self.dataMultiVariables["savedVehicleSkins"]:
            content += '{"nameId":"' + i["nameId"] + '","isBought":' + i["isBought"] + '},'
        content = content[:-1] + '],'

        content += '"savedHouses":['
        for i in self.dataMultiVariables["savedHouses"]:
            content += '{"id":"' + i["id"] + '","isKnown":' + i["isKnown"] + ',"paranoidPercent":' + i["paranoidPercent"] + ',"isFav":' + i["isFav"] + ',"firstRoutineSectionKnown":' + i["firstRoutineSectionKnown"] + ',"secondRoutineSectionKnown":' + i["secondRoutineSectionKnown"] + ',"thirdRoutineSectionKnown":' + i["thirdRoutineSectionKnown"] + ',"fourthRoutineSectionKnown":' + i["fourthRoutineSectionKnown"] + '},'
        content = content[:-1] + '],'

        content += '"savedHouseHints":['
        for i in self.dataMultiVariables["savedHouseHints"]:
            content += '{"id":"' + i["id"] + '","isKnown":' + i["isKnown"] + ',"isDone":' + i["isDone"] + ',"wasSeen":' + i["wasSeen"] + ',"currentProgress":' + i["currentProgress"] + ',"cameraUnlockDay":' + i["cameraUnlockDay"] + ',"cameraUnlockHour":' + i["cameraUnlockHour"] + '},'
        content = content[:-1] + '],'

        content += '"savedStealableCar":['
        for i in self.dataMultiVariables["savedStealableCar"]:
            content += '{"id":"' + i["id"] + '","wasStolen":' + i["wasStolen"] + ',"timeStolen":' + i["timeStolen"] + '},'
        content = content[:-1] + '],'

        content += '"savedCarParts":['
        for i in self.dataMultiVariables["savedCarParts"]:
            content += '{"partName":"' + i["partName"] + '","carName":"' + i["carName"] + '","partId":"' + i["partId"] + '"},'
        content = content[:-1] + '],'

        content += '"savedContracts":['
        for i in self.dataMultiVariables["savedContracts"]:
            content += '{"id":"' + i["id"] + '","reputationPoints":' + i["reputationPoints"] + ',"isDone":' + i["isDone"] + ',"isTaken":' + i["isTaken"] + '},'
        content = content[:-1] + '],'

        content += '"savedStory":['
        for i in self.dataMultiVariables["savedStory"]:
            content += '{"id":"' + i["id"] + '","isDone":' + i["isDone"] + ',"dialogWasShown":' + i["dialogWasShown"] + '},'
        content = content[:-1] + '],'

        content += '"savedTutorials":['
        for i in self.dataMultiVariables["savedTutorials"]:
            content += '{"id":"' + i["id"] + '","isKnown":' + i["isKnown"] + ',"wasShown":' + i["wasShown"] + '},'
        content = content[:-1] + '],'

        content += '"stolenItemsSaved":['
        for i in self.dataMultiVariables["stolenItemsSaved"]:
            content += '{"id":"' + i["id"] + '"},'
        content = content[:-1] + '],'

        content += '"doorsSaved":['
        for i in self.dataMultiVariables["doorsSaved"]:
            content += '{"id":"' + i["id"] + '","isOpen":' + i["isOpen"] + ',"isLocked":' + i["isLocked"] + ',"isBroken":' + i["isBroken"] + ',"isTooled":' + i["isTooled"] + '},'
        content = content[:-1] + '],'

        content += '"wallsSaved":['
        for i in self.dataMultiVariables["wallsSaved"]:
            content += '{"id":"' + i["id"] + '","wallpaperName":"' + i["wallpaperName"] + '"},'
        content = content[:-1] + '],'

        content += '"currentStolenCarId":"' + self.dataSingleVariables["currentStolenCarId"] + '"}'

        file = open(self.path + "/playerdata", "w")
        file.write(content)
        file.close()

        file = open(self.path + "/name_", "w")
        file.write(self.preData + '"' + self.nameData + '"')
        file.close()
        
        file = open(self.path + "/position_", "w")
        file.write(self.preData + '{"x":' + self.playerX + ',"y":' + self.playerY + ',"z":' + self.playerZ + '}')
        file.close()
        
        file = open(self.path + "/scene_", "w")
        file.write(self.preData + '"' + self.sceneData + '"')
        file.close()
        
        content = self.preData + '{"savedItems":['
        for i in self.slottedItemsData:
            content += '{"slotId":' + i["slotId"] + ',"itemId":"' + i["itemId"] + '"},'
        file = open(self.path + "/slottedItems", "w")
        file.write(content[:-1] + ']}')
        file.close()
        
        file = open(self.path + "/vehicleposition_", "w")
        file.write(self.preData + '{"x":' + self.vehicalX + ',"y":' + self.vehicalY + ',"z":' + self.vehicalZ + '}')
        file.close()
        
        file = open(self.path + "/vehiclerotation_", "w")
        file.write(self.preData + '{"x":' + self.vehicalRotationX + ',"y":' + self.vehicalRotationY + ',"z":' + self.vehicalRotationZ + '}')
        file.close()

        self.hashFunction()

    def openDoors(self):
        for i in range(len(self.dataMultiVariables["doorsSaved"])):
            self.dataMultiVariables["doorsSaved"][i]["isOpen"] = "true"
        self.saveFile()

    def breakDoors(self):
        for i in range(len(self.dataMultiVariables["doorsSaved"])):
            self.dataMultiVariables["doorsSaved"][i]["isBroken"] = "true"
        self.saveFile()

    def makeParanoid(self):
        for i in range(len(self.dataMultiVariables["savedHouses"])):
            self.dataMultiVariables["savedHouses"][i]["paranoidPercent"] = "1.0"
        for i in range(len(self.dataMultiVariables["savedLocations"])):
            self.dataMultiVariables["savedLocations"][i]["alertPercent"] = "1.0"
        self.saveFile()

    def makeCalm(self):
        for i in range(len(self.dataMultiVariables["savedHouses"])):
            self.dataMultiVariables["savedHouses"][i]["paranoidPercent"] = "0.0"
        for i in range(len(self.dataMultiVariables["savedLocations"])):
            self.dataMultiVariables["savedLocations"][i]["alertPercent"] = "0.0"
        self.saveFile()

    def forgetRoutines(self):
        keys = ["firstRoutineSectionKnown", "secondRoutineSectionKnown", "thirdRoutineSectionKnown", "fourthRoutineSectionKnown"]
        for i in range(len(self.dataMultiVariables["savedHouses"])):
            for x in keys:
                self.dataMultiVariables["savedHouses"][i][x] = "false"
        self.saveFile()

    def learnRoutines(self):
        keys = ["firstRoutineSectionKnown", "secondRoutineSectionKnown", "thirdRoutineSectionKnown", "fourthRoutineSectionKnown"]
        for i in range(len(self.dataMultiVariables["savedHouses"])):
            for x in keys:
                self.dataMultiVariables["savedHouses"][i][x] = "true"
        self.saveFile()
    
    def tpItemsToPlayer(self):
        for i in range(len(self.savedItems)):
            if self.savedItems[i]["storagedIn"] == self.sceneData:
                self.savedItems[i]["position"]["x"] = self.playerX
                self.savedItems[i]["position"]["y"] = self.playerY
                self.savedItems[i]["position"]["z"] = self.playerZ
            
        self.saveFile()
    
    def tpCarToPlayer(self):
        self.vehicalX = self.playerX
        self.vehicalY = self.playerY
        self.vehicalZ = self.playerZ
        
        self.saveFile()
