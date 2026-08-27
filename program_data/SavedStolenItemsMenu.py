from ThiefMenu import menu
class savedStolenItemsMenu(menu):
    def __init__(self):
        super().__init__()
        self.preData = ""
        self.stolenItemsSaved = []
        self.savedItems = []
        self.defaultSavedItems = []
        self.itemId = None
        self.itemDefault = None
        self.itemAsSaved = None
        self.keyList = {"parentName", "stealableCarName", "isPicked", "durability", "storagedIn"}
        self.xyz = {"x", "y", "z"}
        self.keyListAsSaved = {"parentNameAsSaved", "stealableCarNameAsSaved", "isPickedAsSaved", "durabilityAsSaved", "storagedInAsSaved"}
        self.stolenItemsDictionary = {}
        self.displayStolenItemsDictionary = {}
        self.filters = {}

    def assignIconFunctions(self):
        self.icons["backButton"].bindFunction(lambda : self.main.changeMenu(2))

        self.icons["itemList"].bindFunctionToChange(self.loadItem)

        self.icons["filterResetButton"].bindFunction(self.resetFilters)
        self.icons["filterApplyButton"].bindFunction(self.getFilters)
        self.icons["filtersDisplayListbox"].bindFunctionToChange(self.removeFilter)
        self.icons["filterEntryBox"].bindFunctionToKeypress(self.getFilters)

        self.icons["loadInMapButtonDefault"].bindFunction(lambda : self.main.loadMenuWithItem(11, True, self.returnIfItemInMasterListWithArgs(True), self.returnSelectedItemId()))
        self.icons["loadInMapButtonSaved"].bindFunction(lambda : self.main.loadMenuWithItem(11, True, self.returnIfItemInMasterListWithArgs(False), self.returnSelectedItemId()))
        
        self.icons["previousMenuButton"].bindFunction(lambda : self.main.changeMenu(self.returnPreviousIndex()))
        

    def initialise(self, kwargs):
        self.reload()
        self.getFilters()
        if "inbound" in kwargs:
            if kwargs["itemId"] != "":
                self.loadItem(kwargs["itemId"])

            if kwargs["inbound"]:
                self.icons["previousMenuButton"].raiseObj()
                self.icons["previousMenuButton"].place([456, 1], [49, 19])
                self.previousIndex = kwargs["previousIndex"]
            else:
                self.icons["previousMenuButton"].place([506, 1], [49, 19])
                self.icons["backButton"].raiseObj()
        else:
            self.icons["previousMenuButton"].place([506, 1], [49, 19])
            self.icons["backButton"].raiseObj()
    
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

    def loadItemsFile(self):
        self.location = self.path + "/items"
        file = open(self.location, "r")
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

    def loadDefaultFile(self):
        file = open("editor_data/masterList.txt", "r")
        contents = file.read()
        file.close()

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

    def reload(self):
        self.loadStolenItemsSaved()
        self.loadDefaultFile()
        self.loadItemsFile()
        self.findItemNames()

    def findItemNames(self):
        for i in self.stolenItemsSaved:
            self.itemDefault = None
            self.itemAsSaved = None
            for x in self.defaultSavedItems:
                if x["id"] == i["id"]:
                    self.itemDefault = x
                    break
            for x in self.savedItems:
                if x["id"] == i["id"]:
                    self.itemAsSaved = x
                    break
            if self.itemDefault != None:
                self.stolenItemsDictionary.update({i["id"] : self.itemDefault})
            elif self.itemAsSaved != None:
                self.stolenItemsDictionary.update({i["id"] : self.itemAsSaved})
            else:
                self.stolenItemsDictionary.update({i["id"] : {"itemAssetName":"Unknown"}})
            

    def populateListBox(self):
        self.icons["itemList"].clear()
        for i in self.displayStolenItemsDictionary.values():
            self.icons["itemList"].append(i["itemAssetName"])
        self.icons["itemCountLabel"].set(len(self.displayStolenItemsDictionary))

    def loadItem(self, givenId=""):
        if givenId == "":
            item = self.icons["itemList"].getIndex()
            if len(item) == 0:
                return None
            self.itemId = list(self.displayStolenItemsDictionary.keys())[item[0]]
        else:
            self.itemId = givenId
        
        self.itemDefault = None
        self.itemAsSaved = None
        for i in self.defaultSavedItems:
            if i["id"] == self.itemId:
                self.itemDefault = i
                break
        for i in self.savedItems:
            if i["id"] == self.itemId:
                self.itemAsSaved = i
                break
        #print(self.itemDefault)
        #print(self.itemAsSaved)
        self.populateItemDetails()

    def populateItemDetails(self):
        self.icons["id"].set(self.itemId)
        if self.itemDefault != None:
            self.icons["itemAssetName"].set(self.itemDefault["itemAssetName"])
            for i in self.keyList:
                self.icons[i + "Default"].set(self.itemDefault[i])

            for i in self.itemDefault["position"].keys():
                self.icons["defaultPos" + i.upper()].set(self.itemDefault["position"][i])
                self.icons["defaultRot" + i.upper()].set(self.itemDefault["rotation"][i])
        else:
            if self.itemAsSaved != None:
                self.icons["itemAssetName"].set(self.itemAsSaved["itemAssetName"])
            else:
                self.icons["itemAssetName"].set("Item not in either list")
            for i in self.keyList:
                self.icons[i + "Default"].set("")

            for i in self.xyz:
                self.icons["defaultPos" + i.upper()].set("")
                self.icons["defaultRot" + i.upper()].set("")
            
        
        if self.itemAsSaved != None:
            for i in self.keyList:
                self.icons[i + "AsSaved"].set(self.itemAsSaved[i])

            for i in self.itemAsSaved["position"].keys():
                self.icons["asSavedPos" + i.upper()].set(self.itemAsSaved["position"][i])
                self.icons["asSavedRot" + i.upper()].set(self.itemAsSaved["rotation"][i])
        else:
            for i in self.keyList:
                self.icons[i + "AsSaved"].set("")

            for i in self.xyz:
                self.icons["asSavedPos" + i.upper()].set("")
                self.icons["asSavedRot" + i.upper()].set("")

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
        self.applyFilters()

    def applyFilters(self):
        filtersKeys = list(self.filters.keys())
        self.displayStolenItemsDictionary = {}
        values = list(self.stolenItemsDictionary.values())
        keys = list(self.stolenItemsDictionary.keys())
        for y in range(len(self.stolenItemsDictionary)):
            i = values[y]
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
                self.displayStolenItemsDictionary.update({keys[y] : i})

        self.populateListBox()
        
    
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

    def returnSelectedItemId(self):
        return self.itemId

    def returnIfItemInMasterListWithArgs(self, showDefault):
        return showDefault if self.itemDefault != None and self.itemAsSaved != None else True if self.itemDefault != None else False if self.itemAsSaved != None else None
    
    def returnPreviousIndex(self):
        return self.previousIndex


















