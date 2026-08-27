from ThiefMenu import menu

class resetItemsMenu(menu):
    def __init__(self):
        super().__init__()
        self.defaultDisplayItems = []
        self.defaultSavedItems = []
        self.displayItems = []
        self.stolenItemsSaved = []
        self.savedItems = []
        self.itemId = ""
        self.filters = {}
    
    def assignIconFunctions(self):
        self.icons["backButton"].bindFunction(lambda : self.main.changeMenu(2))

        self.icons["loadFileButton"].bindFunction(self.reload)
        self.icons["saveFileButton"].bindFunction(self.saveFile)
        
        self.icons["itemList"].bindFunctionToChange(self.loadItem)
        
        self.icons["filterResetButton"].bindFunction(self.resetFilters)
        self.icons["filterApplyButton"].bindFunction(self.getFilters)
        self.icons["filtersDisplayListbox"].bindFunctionToChange(self.removeFilter)
        self.icons["filterEntryBox"].bindFunctionToKeypress(self.getFilters)
        self.icons["filterTypeOptionMenu"].bindFunctionToKeypress(self.getFilters)

        self.icons["resetItemButton"].bindFunction(self.resetItem)
        self.icons["resetAllButton"].bindFunction(self.resetDisplayedItems)
        
        
    def initialise(self, kwargs):
        self.loadDefaultFile()
        self.reload()
        self.getFilters()
    
    def reload(self):
        self.loadStolenItemsSaved()
        file = open(self.path + "/items", "r")
        contents = file.read()
        file.close()

        self.preData = contents[0:3] 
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
        self.getFilters()

    def save(self):
        self.saveItemsFile()
        self.saveStolenItemsSaved()
        self.hashFunction()

    def saveItemsFile(self):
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


    def loadDefaultFile(self):
        file = open("editor_data/masterList.txt", "r")
        contents = file.read()
        file.close()

        self.preData = contents[0:3] 
        contents = contents[3:].split("[")
        contents[1] = contents[1].split("]")[0]
        items = contents[1].split("itemAssetName")
        self.defaultSavedItems = []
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
            self.defaultSavedItems.append(itemToSave)


    def loadItem(self):
        self.itemIndex = self.icons["itemList"].getIndex()
        if len(self.itemIndex) == 0:
            self.itemIndex = None
            return None
        self.itemIndex = self.itemIndex[0]
        item = self.displayItems[self.itemIndex]
        self.itemId = item["id"]
        self.icons["itemAssetNameDisplayLabel"].set(item["itemAssetName"])
        self.icons["idDisplayLabel"].set(item["id"])
        self.icons["position xDisplayLabel"].set(item["position"]["x"])
        self.icons["position yDisplayLabel"].set(item["position"]["y"])
        self.icons["position zDisplayLabel"].set(item["position"]["z"])
        self.icons["rotation xDisplayLabel"].set(item["rotation"]["x"])
        self.icons["rotation yDisplayLabel"].set(item["rotation"]["y"])
        self.icons["rotation zDisplayLabel"].set(item["rotation"]["z"])
        self.icons["parentNameDisplayLabel"].set(item["parentName"])
        self.icons["stealableCarNameDisplayLabel"].set(item["stealableCarName"])
        self.icons["isPickedDisplayLabel"].set(item["isPicked"])
        self.icons["durabilityDisplayLabel"].set(item["durability"])
        self.icons["storagedInDisplayLabel"].set(item["storagedIn"])
    
    def loadStolenItemsSaved(self):
        self.location = self.path + "\\playerdata"
        file = open(self.location, "r")
        contents = file.read()
        file.close()

        self.preData = contents[0:3]
        isDoingTutorial = contents.split("isDoingTutorial")[1].split(",")[0][2:]

        stolenItemsSaved = contents.split("stolenItemsSaved")[1].split("doorsSaved")[0].split("}")[:-1]
        
        self.stolenItemsSaved = []
        for i in stolenItemsSaved:
            item = {"id" : ""}
            item["id"] = i.split("id")[1].split(",")[0][3:-1]
            self.stolenItemsSaved.append(item)

    def saveStolenItemsSaved(self):
        file = open(self.path + "/playerdata", "r")
        contents = file.read()
        file.close()

        contentsBefore = contents.split("stolenItemsSaved")[0]
        contentsAfter = contents.split("doorsSaved")[1]
        
        contentsToSave = contentsBefore + 'stolenItemsSaved":['
        for i in self.stolenItemsSaved:
            contentsToSave += '{"id":"' + i["id"] + '"},'
        contentsToSave = contentsToSave[:-1] + '],'
        contentsToSave += '"doorsSaved' + contentsAfter

        file = open(self.path + "/playerdata", "w")
        file.write(contentsToSave)
        file.close()
        content = contentsToSave



    def resetItem(self):
        if self.itemId != "":
            self.resetItemById(self.itemId)
        self.loadItem("")
        self.applyFilters()

    def resetDisplayedItems(self):
        for i in self.displayItems:
            self.resetItemById(i["id"])
        self.loadItem("")
        self.applyFilters()

    def resetItemById(self, itemId):
        for x in range(len(self.savedItems)):
            if itemId == self.savedItems[x]["id"]:
                self.savedItems.pop(x)
                break
        for x in range(len(self.stolenItemsSaved)):
            if itemId == self.stolenItemsSaved[x]["id"]:
                self.stolenItemsSaved.pop(x)
                break

    def resetItemByIdOld(self, itemId):
        for i in self.defaultSavedItems:
            if itemId == i["id"]:
                for x in range(len(self.savedItems)):
                    if itemId == self.savedItems[x]["id"]:
                        keysList = list(self.savedItems[x].keys())
                        for k in keysList:
                            self.savedItems[x][k] = i[k]
                        break
                break
        
    def getFilters(self):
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
        self.displayItems = []
        for i in self.savedItems:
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
                self.displayItems.append(i)

        self.icons["itemList"].clear()
        for i in range(len(self.displayItems)):
            self.icons["itemList"].insert(i, self.displayItems[i]["itemAssetName"])

        self.icons["itemCountLabel"].set(len(self.displayItems))
                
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








        
