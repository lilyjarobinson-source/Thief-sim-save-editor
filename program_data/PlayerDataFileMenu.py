from ThiefMenu import menu
import subprocess
class playerDataFileMenu(menu):
    option = None
    loadedItem = None
    singleVarsShown = False
    filters = {}
    optionBoxIndexes = [12, 17]
    filtersLoaded = False

    def assignIconFunctions(self):
        self.icons["loadFileButton"].bindFunction(self.reload)
        self.icons["saveFileButton"].bindFunction(self.saveFile)
        self.icons["whatIsShownSwitchButton"].bindFunction(self.switchVariablesToLists)
        self.icons["multiVarListMenu"].bindFunctionToChange(self.getMultiVarOption)
        self.icons["multiVarContentsListMenu"].bindFunctionToChange(self.getMultiItemOption)
        self.icons["multiVarBackButton"].bindFunction(self.backToLists)
        self.icons["filterResetButton"].bindFunction(self.resetFilters)
        self.icons["filterApplyButton"].bindFunction(self.getFilters)
        self.icons["filtersDisplayListbox"].bindFunctionToChange(self.removeFilter)
        self.icons["setAllButton"].bindFunction(self.setAllTo)
        self.icons["copyIdButton"].bindFunction(self.copyId)
    
    def initialise(self, kwargs):
        self.icons["fileEntry"].set("playerdata")
        self.icons["filterTypeOptionMenu"].bindFunctionToKeypress(self.getFilters)
        self.icons["filterEntryBox"].bindFunctionToKeypress(self.getFilters)
        


        self.reload()

        self.loadSelectedMode()

        if self.option != None:
            self.loadMultiVarContents()
            if self.loadedItem != None:
                self.loadMultiItem()


    def unitialise(self):
        self.deloadVariablesAndLists()

    def reload(self):
        targetFile = self.icons["fileEntry"].get()
        
        self.location = self.path + "\\" + targetFile
        file = open(self.location, "r")
        contents = file.read()
        file.close()

        self.preData = contents[0:3]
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
            self.dataMultiVariables[i] = self.dataMultiVariables[i].split("}")[:-1]
            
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


    def saveFile(self):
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

        '''
        file = open(self.location, "r")
        contents = file.read()
        file.close()
        correct = True
        for i in range(len(content)):
            if content[i] != contents[i]:
                print("different at : " + str(i) + "\nWhere :     " + str(content[i-20:i+20]) + "\nShould be : " + str(contents[i-20:i+20]))
                correct = False
                break
        print("Correct Yippee!") if correct else None
        #'''
        file = open(self.location, "w")
        file.write(content)
        file.close()

        self.hashFunction()

    def switchVariablesToLists(self):
        self.singleVarsShown = not self.singleVarsShown

        self.deloadVariablesAndLists()
        
        if self.singleVarsShown:
            self.loadSingleVariables()
        else:
            self.loadMultiVariables()

    def loadSelectedMode(self):
        self.deloadVariablesAndLists()
        
        if self.singleVarsShown:
            self.loadSingleVariables()
        else:
            self.loadMultiVariables()

    def deloadVariablesAndLists(self):
        self.icons["multiVarListMenu"].deactivate()
        self.icons["multiVarContentsListMenu"].deactivate()
        
        self.icons["itemDisplayIdLabel1"].deactivate()
        self.icons["itemDisplayIdLabel3"].deactivate()
        
        self.filtersLoaded = False
        self.icons["filterOptionMenu"].deactivate()
        self.icons["filterTypeOptionMenu"].deactivate()
        self.icons["filterLabel"].deactivate()
        self.icons["filterResetButton"].deactivate()
        self.icons["filterEntryBox"].deactivate()
        self.icons["filterApplyButton"].deactivate()
        self.icons["filtersDisplayListbox"].deactivate()
        
        self.icons["setAllOptionMenu"].deactivate()
        self.icons["setAllButton"].deactivate()
        self.icons["setAllLabel"].deactivate()
        self.icons["setAllEntry"].deactivate()
        
        self.icons["itemCountLabel"].deactivate()
        self.icons["copyIdButton"].deactivate()
        
        self.icons["multiVarBackButton"].deactivate()
        
        for i in range(1,19):
            self.icons["singleVarLabel"+str(i)].deactivate()
            self.icons["singleVarEntry"+str(i)].deactivate()
            
        for i in range(1,9):
            self.icons["itemDisplayLabel"+str(i)].deactivate()
            self.icons["itemDisplayEntry"+str(i)].deactivate()

    def loadSingleVariables(self):
        self.icons["whatIsShownLabel"].set("Showing variables")
        keysList = list(self.dataSingleVariables.keys())
        for i in range(0,18):
            self.icons["singleVarLabel"+str(i+1)].activate(self.root, self.theme)
            self.icons["singleVarEntry"+str(i+1)].activate(self.root, self.theme)
            self.icons["singleVarLabel"+str(i+1)].set(keysList[i])
            if i in self.optionBoxIndexes:
                self.icons["singleVarEntry"+str(i+1)].setSelectedOption(self.dataSingleVariables[keysList[i]])
            else:
                self.icons["singleVarEntry"+str(i+1)].set(self.dataSingleVariables[keysList[i]])
            self.icons["singleVarEntry"+str(i+1)].bindFunctionToKeypress(self.saveData)

    def loadMultiVariables(self):
        self.icons["whatIsShownLabel"].set("Showing lists")
        self.icons["multiVarListMenu"].activate(self.root, self.theme)
        self.icons["multiVarListMenu"].clear()
        self.displayMultiVariables = self.dataMultiVariables.copy()
        for i in range(len(self.displayMultiVariables)):
            self.icons["multiVarListMenu"].insert(i, list(self.displayMultiVariables.keys())[i])
                
    def backToLists(self):
        for i in range(1,9):
            self.icons["itemDisplayLabel"+str(i)].deactivate()
            self.icons["itemDisplayEntry"+str(i)].deactivate()

        self.option = None
        self.loadedItem = None
        
        self.icons["multiVarContentsListMenu"].deactivate()
        
        self.icons["multiVarBackButton"].deactivate()
        
        self.icons["itemDisplayIdLabel1"].deactivate()
        self.icons["itemDisplayIdLabel3"].deactivate()
        
        self.filtersLoaded = False
        self.icons["filterOptionMenu"].deactivate()
        self.icons["filterTypeOptionMenu"].deactivate()
        self.icons["filterLabel"].deactivate()
        self.icons["filterResetButton"].deactivate()
        self.icons["filterEntryBox"].deactivate()
        self.icons["filterApplyButton"].deactivate()
        self.icons["filtersDisplayListbox"].deactivate()
        
        self.icons["setAllOptionMenu"].deactivate()
        self.icons["setAllButton"].deactivate()
        self.icons["setAllLabel"].deactivate()
        self.icons["setAllEntry"].deactivate()
        
        self.icons["itemCountLabel"].deactivate()
        self.icons["copyIdButton"].deactivate()
        
        self.icons["multiVarListMenu"].activate(self.root, self.theme)
        self.icons["multiVarListMenu"].clear()
        self.displayMultiVariables = self.dataMultiVariables.copy()
        for i in range(len(self.displayMultiVariables)):
            self.icons["multiVarListMenu"].insert(i, list(self.displayMultiVariables.keys())[i])

        
    def getMultiVarOption(self):
        indexTuple = self.icons["multiVarListMenu"].getIndex()
        if len(indexTuple) == 0:
            return None
        index = indexTuple[0]
        self.option = list(self.displayMultiVariables)[index]
        self.loadMultiVarContents()
        

    def loadMultiVarContents(self):
        self.icons["multiVarListMenu"].deactivate()
        for i in range(1,9):
            self.icons["itemDisplayLabel"+str(i)].deactivate()
            self.icons["itemDisplayEntry"+str(i)].deactivate()
        self.icons["itemDisplayIdLabel1"].deactivate()
        self.icons["itemDisplayIdLabel3"].deactivate()

        self.icons["multiVarContentsListMenu"].activate(self.root, self.theme)
        self.icons["multiVarContentsListMenu"].clear()
        
        self.icons["filterOptionMenu"].activate(self.root, self.theme)
        self.icons["filterTypeOptionMenu"].activate(self.root, self.theme)
        self.icons["filterLabel"].activate(self.root, self.theme)
        self.icons["filterResetButton"].activate(self.root, self.theme)
        self.icons["filterEntryBox"].activate(self.root, self.theme)
        self.icons["filterApplyButton"].activate(self.root, self.theme)
        self.icons["filtersDisplayListbox"].activate(self.root, self.theme)
        self.filtersLoaded = True
        
        self.icons["setAllOptionMenu"].activate(self.root, self.theme)
        self.icons["setAllButton"].activate(self.root, self.theme)
        self.icons["setAllLabel"].activate(self.root, self.theme)
        self.icons["setAllEntry"].activate(self.root, self.theme)
        
        self.icons["itemCountLabel"].activate(self.root, self.theme)
        
        self.icons["multiVarBackButton"].activate(self.root, self.theme)

        self.refreshFilters()
        self.refreshSetAllOptions()


    def getFiltersIfLoaded(self):
        if self.filtersLoaded:
            self.getFilters()

    def refreshFiltersIfLoaded(self):
        if self.filtersLoaded:
            self.refreshFilters()

    def getMultiItemOption(self):
        indexTuple = self.icons["multiVarContentsListMenu"].getIndex()
        if len(indexTuple) == 0:
            return None
        self.loadedItem = indexTuple[0]
        self.loadMultiItem()
    
    def loadMultiItem(self):        
        if self.option == "savedCarParts":
            self.itemIdentifier = ["partId", self.displayMultiVarContents[self.loadedItem]["partId"]]
        elif self.option == "savedVehicleSkins":
            self.itemIdentifier = ["nameId", self.displayMultiVarContents[self.loadedItem]["nameId"]]
        else:
            self.itemIdentifier = ["id", self.displayMultiVarContents[self.loadedItem]["id"]]


        for i in range(1,9):
            self.icons["itemDisplayLabel"+str(i)].deactivate()
            self.icons["itemDisplayEntry"+str(i)].deactivate()
        self.icons["itemDisplayIdLabel1"].deactivate()
        self.icons["itemDisplayIdLabel3"].deactivate()


        
        keysList = list(self.displayMultiVarContents[0].keys())
        if self.option == "savedCarParts":
            for i in range(len(self.displayMultiVarContents[0])-1):
                self.icons["itemDisplayLabel"+str(i+1)].activate(self.root, self.theme)
                self.icons["itemDisplayEntry"+str(i+1)].activate(self.root, self.theme)
                self.icons["itemDisplayLabel"+str(i+1)].set(keysList[i])
                self.icons["itemDisplayEntry"+str(i+1)].set(self.displayMultiVarContents[self.loadedItem][keysList[i]])
                self.icons["itemDisplayEntry"+str(i+1)].bindFunctionToKeypress(self.saveData)
            self.icons["itemDisplayLabel3"].activate(self.root, self.theme)
            self.icons["itemDisplayIdLabel3"].activate(self.root, self.theme)
            self.icons["itemDisplayLabel3"].set(keysList[2])
            self.icons["itemDisplayIdLabel3"].set(self.displayMultiVarContents[self.loadedItem][keysList[2]])
        else:
            for i in range(1, len(self.displayMultiVarContents[0])):
                self.icons["itemDisplayLabel"+str(i+1)].activate(self.root, self.theme)
                self.icons["itemDisplayEntry"+str(i+1)].activate(self.root, self.theme)
                self.icons["itemDisplayLabel"+str(i+1)].set(keysList[i])
                self.icons["itemDisplayEntry"+str(i+1)].set(self.displayMultiVarContents[self.loadedItem][keysList[i]])
                self.icons["itemDisplayEntry"+str(i+1)].bindFunctionToKeypress(self.saveData)
            self.icons["itemDisplayLabel1"].activate(self.root, self.theme)
            self.icons["itemDisplayLabel1"].set(keysList[0])
            self.icons["itemDisplayIdLabel1"].activate(self.root, self.theme)
            self.icons["itemDisplayIdLabel1"].set(self.displayMultiVarContents[self.loadedItem][keysList[0]])

        labelPlaces = [
            [[201, 51], [211, 19]],
            [[201, 71], [211, 19]],
            [[201, 91], [211, 19]],
            [[201, 111], [211, 19]],
            [[201, 131], [211, 19]],
            [[201, 151], [211, 19]],
            [[201, 171], [211, 19]],
            [[201, 191], [211, 19]],]
        entryPlaces = [
            [[413, 51], [211, 19]],
            [[413, 71], [211, 19]],
            [[413, 91], [211, 19]],
            [[413, 111], [211, 19]],
            [[413, 131], [211, 19]],
            [[413, 151], [211, 19]],
            [[413, 171], [211, 19]],
            [[413, 191], [211, 19]],]
        
        match self.option:
            case "savedHouseHints":
                labelPlaces[0] = [[201, 51], [111, 19]]
                entryPlaces[0] = [[313, 51], [311, 19]]
            case "savedCarParts":
                labelPlaces[2] = [[201, 91], [111, 19]]
                entryPlaces[2] = [[313, 91], [311, 19]]
            case "savedStory":
                labelPlaces[0] = [[201, 51], [41, 19]]
                entryPlaces[0] = [[243, 51], [391, 19]]
            case "stolenItemsSaved":
                labelPlaces[0] = [[201, 51], [111, 19]]
                entryPlaces[0] = [[313, 51], [311, 19]]
            case "doorsSaved":
                labelPlaces[0] = [[201, 51], [111, 19]]
                entryPlaces[0] = [[313, 51], [311, 19]]
            case "wallsSaved":
                labelPlaces[0] = [[201, 51], [111, 19]]
                entryPlaces[0] = [[313, 51], [311, 19]]
            
        #'''
        if self.option == "savedCarParts":
            for i in range(len(self.displayMultiVarContents[0])-1):
                self.icons["itemDisplayLabel"+str(i+1)].place(labelPlaces[i][0], labelPlaces[i][1])
                self.icons["itemDisplayEntry"+str(i+1)].place(entryPlaces[i][0], entryPlaces[i][1])
            self.icons["itemDisplayLabel3"].place(labelPlaces[2][0], labelPlaces[2][1])
            self.icons["itemDisplayIdLabel3"].place(entryPlaces[2][0], entryPlaces[2][1])
        else:
            for i in range(1, len(self.displayMultiVarContents[0])):
                self.icons["itemDisplayLabel"+str(i+1)].place(labelPlaces[i][0], labelPlaces[i][1])
                self.icons["itemDisplayEntry"+str(i+1)].place(entryPlaces[i][0], entryPlaces[i][1])
            self.icons["itemDisplayLabel1"].place(labelPlaces[0][0], labelPlaces[0][1])
            self.icons["itemDisplayIdLabel1"].place(entryPlaces[0][0], entryPlaces[0][1])
        #'''
        self.icons["copyIdButton"].activate(self.root, self.theme)
                

    def saveData(self):
        if self.singleVarsShown:
            keysList = list(self.dataSingleVariables.keys())
            for i in range(len(self.dataSingleVariables)):
                self.dataSingleVariables[keysList[i]] = self.icons["singleVarEntry"+str(i+1)].get()
        else:
            for i in range(len(self.dataMultiVariables[self.option])):
                keysList = list(self.dataMultiVariables[self.option][0].keys())
                if self.dataMultiVariables[self.option][i][self.itemIdentifier[0]] == self.itemIdentifier[1]:
                    for x in range(len(keysList)):
                        self.dataMultiVariables[self.option][i][keysList[x]] = self.icons["itemDisplayEntry"+str(x+1)].get()
                    if self.option == "savedCarParts":
                        self.dataMultiVariables[self.option][i][keysList[2]] = self.icons["itemDisplayIdLabel3"].get()
                    else:
                        self.dataMultiVariables[self.option][i][keysList[0]] = self.icons["itemDisplayIdLabel1"].get()
                    break
            self.applyFilters()
            if self.option == "savedCarParts":
                self.itemIdentifier = ["partId", self.displayMultiVarContents[self.loadedItem]["partId"]]
            elif self.option == "savedVehicleSkins":
                self.itemIdentifier = ["nameId", self.displayMultiVarContents[self.loadedItem]["nameId"]]
            else:
                self.itemIdentifier = ["id", self.displayMultiVarContents[self.loadedItem]["id"]]
            self.applyFilters()

    def refreshFilters(self):
        self.icons["filterOptionMenu"].setOptions(self.root, self.theme, list(self.displayMultiVariables[self.option][0].keys()))
        self.icons["filterOptionMenu"].setSelectedOption(list(self.displayMultiVariables[self.option][0].keys())[0])
        self.resetFilters()

    def getFilters(self):
        print("filtering")
        if self.option == None:
            return None
        
        filterTerm = self.icons["filterOptionMenu"].get()
        filterContents = self.icons["filterEntryBox"].get().lower()
        filterType = self.icons["filterTypeOptionMenu"].get().lower()
        if filterContents == "" and not (filterType == "is null" or filterType == "is not null"):
            if filterTerm in list(self.filters.keys()):
                self.filters.pop(filterTerm)
        else:
            self.filters.update({filterTerm : [filterContents, filterType]})


        self.icons["filtersDisplayListbox"].clear()
        if len(self.filters) > 0:
            filtersKeys = list(self.filters.keys())
            for i in range(len(self.filters)):
                if filterType == "is null" or filterType == "is not null":
                    filterLabelContent = filtersKeys[i] + " " + self.filters[filtersKeys[i]][1] + "\n"
                else:
                    filterLabelContent = filtersKeys[i] + " " + self.filters[filtersKeys[i]][1] + " " + self.filters[filtersKeys[i]][0] + "\n"
                self.icons["filtersDisplayListbox"].append(filterLabelContent)
        else:
            self.resetFilters()
        self.applyFilters()

    def applyFilters(self):
        filtersKeys = list(self.filters.keys())
        #print(self.filters)
        self.multiVarContents = self.dataMultiVariables[self.option].copy()
        self.displayMultiVarContents = []
        for i in self.multiVarContents:
            criteria = 0
            for x in filtersKeys:
                if self.filters[x][1] == "includes":
                    if self.filters[x][0] in i[x].lower():
                        criteria += 1
                if self.filters[x][1] == "doesn't include":
                    if not self.filters[x][0] in i[x].lower():
                        criteria += 1
                elif self.filters[x][1] == "is":
                    if self.filters[x][0] == i[x].lower():
                        criteria += 1
                elif self.filters[x][1] == "isn't":
                    if not self.filters[x][0] == i[x].lower():
                        criteria += 1
                elif self.filters[x][1] == "starts with":
                    if i[x].lower().startswith(self.filters[x][0]):
                        criteria += 1
                elif self.filters[x][1] == "ends with":
                    if i[x].lower().endswith(self.filters[x][0]):
                        criteria += 1
                elif self.filters[x][1] == "is null":
                    if len(i[x]) == 0:
                        criteria += 1
                elif self.filters[x][1] == "is not null":
                    if len(i[x]) > 0:
                        criteria += 1
            if criteria == len(self.filters):
                self.displayMultiVarContents.append(i)

        self.icons["itemCountLabel"].set(len(self.displayMultiVarContents))
        
        self.icons["multiVarContentsListMenu"].clear()
        for i in range(len(self.displayMultiVarContents)):
            self.icons["multiVarContentsListMenu"].insert(i, self.displayMultiVarContents[i][list(self.displayMultiVarContents[i].keys())[0]])
                
    def resetFilters(self):
        self.icons["filtersDisplayListbox"].clear()

        self.filters = {}

        self.applyFilters()

    def removeFilter(self):
        filterIndex = self.icons["filtersDisplayListbox"].getIndex()
        if len(filterIndex) > 0:
            filterToRemove = self.icons["filtersDisplayListbox"].getItemFromIndex(filterIndex[0]).split(" ")[0]
            self.filters.pop(filterToRemove)
            self.icons["filtersDisplayListbox"].delete(filterIndex[0])
        self.applyFilters()

    def refreshSetAllOptions(self):
        if self.option == "stolenItemsSaved":
            self.icons["setAllOptionMenu"].deactivate()
            self.icons["setAllButton"].deactivate()
            self.icons["setAllLabel"].deactivate()
            self.icons["setAllEntry"].deactivate()
        elif not self.icons["setAllOptionMenu"].active:
            self.icons["setAllOptionMenu"].activate(self.root, self.theme)
            self.icons["setAllButton"].activate(self.root, self.theme)
            self.icons["setAllLabel"].activate(self.root, self.theme)
            self.icons["setAllEntry"].activate(self.root, self.theme)
        else:
            if self.option == "savedCarParts":
                self.icons["setAllOptionMenu"].setOptions(self.root, self.theme, list(self.displayMultiVariables[self.option][0].keys())[:-1])
                self.icons["setAllOptionMenu"].setSelectedOption(list(self.displayMultiVariables[self.option][0].keys())[0])

            else:
                self.icons["setAllOptionMenu"].setOptions(self.root, self.theme, list(self.displayMultiVariables[self.option][0].keys())[1:])
                self.icons["setAllOptionMenu"].setSelectedOption(list(self.displayMultiVariables[self.option][0].keys())[1])
            
            self.icons["setAllButton"].raiseObj()
            self.icons["setAllLabel"].raiseObj()
            self.icons["setAllEntry"].raiseObj()

    def setAllTo(self):
        dataPoint = self.icons["setAllOptionMenu"].get()
        if dataPoint == "":
            return None
        data = self.icons["setAllEntry"].get()
        

        for i in range(len(self.displayMultiVarContents)):
            self.displayMultiVarContents[i][dataPoint] = data
            
        if self.option == "savedCarParts":
            for i in self.displayMultiVarContents:
                for x in range(len(self.multiVarContents)):
                    if i["partId"] == self.displayMultiVarContents[x]["partId"]:
                        self.multiVarContents[x] = i
                        break
        else:
            for i in self.displayMultiVarContents:
                for x in range(len(self.multiVarContents)):
                    if i["id"] == self.displayMultiVarContents[x]["id"]:
                        self.multiVarContents[x] = i
                        break
        
        self.applyFilters()

    def copyId(self):
        key = ""
        for i in self.displayMultiVarContents[self.loadedItem].keys():
            if "id" in i.lower():
                key = i
                break
        
        subprocess.run("clip", text=True, input=self.displayMultiVarContents[self.loadedItem][key])
        
