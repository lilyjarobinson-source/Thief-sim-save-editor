from ThiefMenu import menu
import subprocess
class playerDataFileMenu(menu):
    def __init__(self):
        super().__init__()
        self.option = None
        self.loadedItem = None
        self.singleVarsShown = False
        self.filters = {}
        self.optionBoxIndexes = [12, 17]
        self.filtersLoaded = False

    def assignIconFunctions(self):
        self.icons["loadButton"].bindFunction(self.reload)
        self.icons["saveButton"].bindFunction(self.saveFile)
        self.icons["backButton"].bindFunction(lambda : self.main.changeMenu("mainMenu"))
        self.icons["whatIsShownSwitchButton"].bindFunction(self.switchVariablesToLists)
        self.icons["multiVarListMenu"].bindFunctionToChange(self.getMultiVarOption)
        self.icons["multiVarContentsListMenu"].bindFunctionToChange(self.getMultiItemOption)
        self.icons["multiVarBackButton"].bindFunction(self.backToLists)
        self.icons["filterResetButton"].bindFunction(self.resetFilters)
        self.icons["filterApplyButton"].bindFunction(self.getFilters)
        self.icons["filtersDisplayListbox"].bindFunctionToChange(self.removeFilter)
        self.icons["setAllButton"].bindFunction(self.setAllTo)
        self.icons["copyIdButton"].bindFunction(self.copyId)
        self.icons["filterTypeOptionMenu"].bindFunctionToChange(self.getFilters)
        self.icons["filterEntryBox"].bindFunctionToKeypress(self.getFilters)
    
    def initialise(self, kwargs):
        self.icons["fileEntry"].set("playerdata")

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


    def saveFile(self):
        dataDict = self.main.playerDataManager.loadData()
        
        for i in self.dataSingleVariables:
            dataDict[i] = self.dataSingleVariables[i]

        for i in self.dataMultiVariables:
            dataDict[i] = self.dataMultiVariables[i]

        self.main.playerDataManager.saveData(dataDict)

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

                self.icons["singleVarEntry"+str(i+1)].bindFunctionToChange(self.saveData)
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
        
