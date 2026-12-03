class playerDataManager:
    def __init__(self, main):
        self.main = main
        self.contentsOrder = {
            "cash" : [1],
            "experience" : [1],
            "skillPoints" : [1],
            "currentVehicleId" : [1],
            "isDoingTutorial" : [1],
            "level" : [1],
            "hour" : [1],
            "minutes" : [1],
            "day" : [1],
            "hardmode" : [1],
            "isNewGamePlus" : [1],
            "turnDay" : [1],
            "savedKeyInCarStealer" : [2, -1],
            "maxWarning" : [1],
            "timesNoticed" : [1],
            "currentContract" : [2, -1],
            "isHousePurchased" : [1],
            "savedAuctions" : {"id" : [1], "isFav" : [1], "isDone" : [1]},
            "savedSkills" : {"id" : [2, -1], "isBought" : [1]},
            "savedLocations" : {"id" : [2, -1], "alertPercent" : [1]},
            "savedAchievements" : {"id" : [2, -1], "currentProgress" : [1]},
            "savedVehicles" : {"id" : [1], "isBought" : [1], "currentSkinName" : [2, -1]},
            "savedVehicleSkins" : {"nameId" : [2, -1], "isBought" : [1]},
            "savedHouses" : {"id" : [2, -1], "isKnown" : [1], "paranoidPercent" : [1], "isFav" : [1], "firstRoutineSectionKnown" : [1], "secondRoutineSectionKnown" : [1], "thirdRoutineSectionKnown" : [1], "fourthRoutineSectionKnown" : [1]},
            "savedHouseHints" : {"id" : [2, -1], "isKnown" : [1], "isDone" : [1], "wasSeen" : [1], "currentProgress" : [1], "cameraUnlockDay" : [1], "cameraUnlockHour" : [1]},
            "savedStealableCar" : {"id" : [2, -1], "wasStolen" : [1], "timeStolen" : [1]},
            "savedCarParts" : {"partName" : [2, -1], "carName" : [2, -1], "partId" : [2, -1]},
            "savedContracts" : {"id" : [2, -1], "reputationPoints" : [1], "isDone" : [1], "isTaken" : [1]},
            "savedStory" : {"id" : [2, -1], "isDone" : [1], "dialogWasShown" : [1]},
            "savedTutorials" : {"id" : [2, -1], "isKnown" : [1], "wasShown" : [1]},
            "stolenItemsSaved" : {"id" : [2, -1]},
            "doorsSaved" : {"id" : [2, -1], "isOpen" : [1], "isLocked" : [1], "isBroken" : [1], "isTooled" : [1]},
            "wallsSaved" : {"id" : [2, -1], "wallpaperName" : [2, -1]},
            "currentStolenCarId" : [2, -2]
        }
        self.keyList = list(self.contentsOrder.keys())

    def loadData(self, dataValue=None):
        if dataValue == None:
            return self.loadAllData()
        return self.loadDataFor(dataValue)
    
    def loadAllData(self):
        contents = self.main.readFile("playerdata")
        dataDictionary = {}
        for i in range(len(self.keyList)):
            if isinstance(self.contentsOrder[self.keyList[i]], dict):
                dataDictionary.update({self.keyList[i] : []})
                for x in contents.split(self.keyList[i])[1].split(self.keyList[i+1])[0].split("}")[:-1]:
                    item = self.contentsOrder[self.keyList[i]].copy()
                    for key in item:
                        if len(item[key]) == 1:
                            item[key] = x.split(f"\"{key}\"")[1].split(",")[0][item[key][0]:]
                        else:
                            item[key] = x.split(f"\"{key}\"")[1].split(",")[0][item[key][0]:item[key][1]]
                    dataDictionary[self.keyList[i]].append(item)
            else:
                item = self.contentsOrder[self.keyList[i]]
                if len(item) == 1:
                    dataDictionary.update({self.keyList[i] : contents.split(f"\"{self.keyList[i]}\"")[1].split(",")[0][item[0]:]})
                else:
                    dataDictionary.update({self.keyList[i] : contents.split(f"\"{self.keyList[i]}\"")[1].split(",")[0][item[0]:item[1]]})
        return dataDictionary

    def loadDataFor(self, dataName):
        contents = self.main.readFile("playerdata")
        dataList = []
        if isinstance(self.contentsOrder[dataName], dict):
            for i in contents.split(dataName)[1].split(self.keyList[self.keyList.index(dataName)+1])[0].split("}")[:-1]:
                item = self.contentsOrder[dataName].copy()
                for key in item:
                    if len(item[key]) == 1:
                        item[key] = i.split(f"\"{key}\"")[1].split(",")[0][item[key][0]:]
                    else:
                        item[key] = i.split(f"\"{key}\"")[1].split(",")[0][item[key][0]:item[key][1]]
                dataList.append(item)
        else:
            item = self.contentsOrder[dataName]
            if len(item) == 1:
                dataList = contents.split(f"\"{dataName}\"")[1].split(",")[0][item[0]:]
            else:
                dataList = contents.split(f"\"{dataName}\"")[1].split(",")[0][item[0]:item[1]]
        return dataList

    def saveData(self, dataToSave, dataValue=None):
        if dataValue == None:
            result = self.saveAllData(dataToSave)
        else:
            result = self.saveDataPortion(dataToSave, dataValue)
        self.main.writeFile("playerdata", result)

    def saveDataPortion(self, dataToSave, dataValue):
        contents = self.main.readFile("playerdata").split(dataValue)
        header = contents[0][3:]
        footer = contents[1].split(self.keyList[self.keyList.index(dataValue)+1])[1]
        if isinstance(self.contentsOrder[dataValue], dict):
            result = f"{dataValue}\":[{{"
            
            hasQuotes = []
            for x in self.contentsOrder[dataValue]:
                hasQuotes.append(len(self.contentsOrder[dataValue][x]) == 2)

            itemKeys = list(self.contentsOrder[dataValue].keys())

            for i in dataToSave:
                for x in range(len(i)):
                    if hasQuotes[x]:
                        result += f"\"{itemKeys[x]}\":\"{i[itemKeys[x]]}\","
                    else:
                        result += f"\"{itemKeys[x]}\":{i[itemKeys[x]]},"
                result = result[:-1] + "},{"
            result = result[:-2] + "],\""
        else:
            hasQuotes = len(self.contentsOrder[dataValue]) == 2
            if hasQuotes:
                result = f"{dataValue}\":\"{dataToSave}\",\""
            else:
                result = f"{dataValue}\":{dataToSave},\""
            
        return header + result + self.keyList[self.keyList.index(dataValue)+1] + footer

    def saveAllData(self, dataDictionary):
        saveKeys = list(dataDictionary.keys())
        dataToSave = "{"
        for i in saveKeys:
            if isinstance(self.contentsOrder[i], dict):
                dataToSave += f"\"{i}\":[{{"
                
                hasQuotes = []
                for x in self.contentsOrder[i]:
                    hasQuotes.append(len(self.contentsOrder[i][x]) == 2)
                itemKeys = list(self.contentsOrder[i].keys())
                for y in dataDictionary[i]:
                    for x in range(len(y)):
                        if hasQuotes[x]:
                            dataToSave += f"\"{itemKeys[x]}\":\"{y[itemKeys[x]]}\","
                        else:
                            dataToSave += f"\"{itemKeys[x]}\":{y[itemKeys[x]]},"
                    dataToSave = dataToSave[:-1] + "},{"
                dataToSave = dataToSave[:-2] + "],"
            else:
                if len(self.contentsOrder[i]) == 1:
                    dataToSave += f"\"{i}\":{dataDictionary[i]},"
                else:
                    dataToSave += f"\"{i}\":\"{dataDictionary[i]}\","
        return dataToSave[:-1] + "}"
