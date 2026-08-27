import os, subprocess
from ThiefMenu import menu
class itemsFileMenu(menu):
    def __init__(self):
        super().__init__()
        self.filters = {}
        self.displayItems = []
        self.placeholderItemIndex = 0
        self.targetItemIndex = 0
        self.previousIndex = -1
        self.itemIndex = -1

    def assignIconFunctions(self):
        self.icons["loadFileButton"].bindFunction(self.reload)
        self.icons["saveFileButton"].bindFunction(self.saveFile)
        self.icons["backButton"].bindFunction(lambda : self.main.changeMenu(2))
        self.icons["itemList"].bindFunctionToChange(self.loadItem)
        self.icons["filterResetButton"].bindFunction(self.resetFilters)
        self.icons["filterApplyButton"].bindFunction(self.getFilters)
        self.icons["filtersDisplayListbox"].bindFunctionToChange(self.removeFilter)
        self.icons["mapButton"].bindFunction(lambda : self.main.loadMenuWithItem(11, True, False, self.returnSelectedItemId()))
        self.icons["masterListButton"].bindFunction(lambda : self.main.loadMenuWithItem(7, True, False, self.returnSelectedItemId()))
        self.icons["stolenItemsButton"].bindFunction(lambda : self.main.loadMenuWithItem(15, True, False, self.returnSelectedItemId()))
        self.icons["setAllButton"].bindFunction(self.setAllTo)
        self.icons["spoofButton"].bindFunction(self.spoofItems)
        self.icons["spoofSetPlaceholderButton"].bindFunction(self.setSpoofPlaceholder)
        self.icons["spoofSetTargetButton"].bindFunction(self.setSpoofTarget)
        self.icons["copyIdButton"].bindFunction(self.copyId)
        self.icons["copyPositionButton"].bindFunction(self.main.copyItemPosition)
        self.icons["pastePositionButton"].bindFunction(self.main.pasteItemPosition)
        self.icons["exportDisplayedItemsAsSaveButton"].bindFunction(self.exportDisplayAsSave)
        self.icons["previousMenuButton"].bindFunction(lambda : self.main.changeMenu(self.returnPreviousIndex()))
        self.icons["itemAssetNameEntry"].bindFunctionToKeypress(self.saveItem)
        self.icons["position xEntry"].bindFunctionToKeypress(self.saveItem)
        self.icons["position yEntry"].bindFunctionToKeypress(self.saveItem)
        self.icons["position zEntry"].bindFunctionToKeypress(self.saveItem)
        self.icons["rotation xEntry"].bindFunctionToKeypress(self.saveItem)
        self.icons["rotation yEntry"].bindFunctionToKeypress(self.saveItem)
        self.icons["rotation zEntry"].bindFunctionToKeypress(self.saveItem)
        self.icons["parentNameEntry"].bindFunctionToKeypress(self.saveItem)
        self.icons["stealableCarNameEntry"].bindFunctionToKeypress(self.saveItem)
        self.icons["isPickedEntry"].bindFunctionToKeypress(self.saveItem)
        self.icons["durabilityEntry"].bindFunctionToKeypress(self.saveItem)
        self.icons["storagedInEntry"].bindFunctionToKeypress(self.saveItem)
        
        self.icons["filterEntryBox"].bindFunctionToKeypress(self.getFilters)
        self.icons["filterTypeOptionMenu"].bindFunctionToKeypress(self.getFilters)

        self.icons["sortTermOptionBox"].bindFunctionToKeypress(self.sortItems)
        self.icons["sortTypeOptionBox"].bindFunctionToKeypress(self.sortItems)

    def initialise(self, kwargs):
        self.icons["fileEntry"].set("items")
        self.reload()
        self.getFilters()
        
        if "inbound" in kwargs:
            if kwargs["itemId"] != "":
                self.loadItem(kwargs["itemId"])

            if kwargs["inbound"]:
                self.icons["previousMenuButton"].raiseObj()
                self.icons["loadFileButton"].place([304, 1], [75, 19])
                self.icons["saveFileButton"].place([380, 1], [75, 19])
                self.previousIndex = previousIndex
            else:
                self.icons["saveFileButton"].raiseObj()
                self.icons["loadFileButton"].place([304, 1], [100, 19])
                self.icons["saveFileButton"].place([405, 1], [100, 19])
        else:
            self.icons["saveFileButton"].raiseObj()
            self.icons["loadFileButton"].place([304, 1], [100, 19])
            self.icons["saveFileButton"].place([405, 1], [100, 19])
        
    
    def reload(self):
        targetFile = self.icons["fileEntry"].get()
        self.location = self.path + "/" + targetFile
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
        self.applyFilters()
    
    def loadItem(self, givenId=""):
        if givenId == "":
            self.itemIndex = self.icons["itemList"].getIndex()
            if len(self.itemIndex) == 0:
                self.itemIndex = None
                return None
            self.itemIndex = self.itemIndex[0]
        else:
            for i in range(len(self.displayItems)):
                if self.displayItems[i]["id"] == givenId:
                    self.itemIndex = i
                    break
        item = self.displayItems[self.itemIndex]
        self.icons["itemAssetNameEntry"].set(item["itemAssetName"])
        self.icons["idDisplayLabel"].set(item["id"])
        self.icons["position xEntry"].set(item["position"]["x"])
        self.icons["position yEntry"].set(item["position"]["y"])
        self.icons["position zEntry"].set(item["position"]["z"])
        self.icons["rotation xEntry"].set(item["rotation"]["x"])
        self.icons["rotation yEntry"].set(item["rotation"]["y"])
        self.icons["rotation zEntry"].set(item["rotation"]["z"])
        self.icons["parentNameEntry"].set(item["parentName"])
        self.icons["stealableCarNameEntry"].set(item["stealableCarName"])
        self.icons["isPickedEntry"].set(item["isPicked"])
        self.icons["durabilityEntry"].set(item["durability"])
        self.icons["storagedInEntry"].set(item["storagedIn"])

    def saveItem(self):
        for x in range(len(self.savedItems)):
            if self.icons["idDisplayLabel"].get() == self.savedItems[x]["id"]:
                self.savedItems[x]["itemAssetName"] = self.icons["itemAssetNameEntry"].get()
                self.savedItems[x]["position"]["x"] = self.icons["position xEntry"].get()
                self.savedItems[x]["position"]["y"] = self.icons["position yEntry"].get()
                self.savedItems[x]["position"]["z"] = self.icons["position zEntry"].get()
                self.savedItems[x]["rotation"]["x"] = self.icons["rotation xEntry"].get()
                self.savedItems[x]["rotation"]["y"] = self.icons["rotation yEntry"].get()
                self.savedItems[x]["rotation"]["z"] = self.icons["rotation zEntry"].get()
                self.savedItems[x]["parentName"] = self.icons["parentNameEntry"].get()
                self.savedItems[x]["stealableCarName"] = self.icons["stealableCarNameEntry"].get()
                self.savedItems[x]["isPicked"] = self.icons["isPickedEntry"].get()
                self.savedItems[x]["durability"] = self.icons["durabilityEntry"].get()
                self.savedItems[x]["storagedIn"] = self.icons["storagedInEntry"].get()
                break
        
        self.applyFilters()

    def saveFile(self):
        for i in self.displayItems:
            for x in range(len(self.savedItems)):
                if i["id"] == self.savedItems[x]["id"]:
                    self.savedItems[x] = i
                    break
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
        file = open(self.location, "w")
        file.write(contents)
        file.close()
        self.hashFunction()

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

        self.refreshList()
        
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

    def setSpoofPlaceholder(self):
        index = self.icons["itemList"].getIndex()
        if len(index) == 0:
            return None
        index = index[0]
        item = self.displayItems[index]
        for i in range(len(self.savedItems)):
            if item["id"] == self.savedItems[i]["id"]:
                self.placeholderItemIndex = i
                break
        self.icons["spoofPlaceholderItemDisplay"].set(self.savedItems[self.placeholderItemIndex]["itemAssetName"])

    def setSpoofTarget(self):
        index = self.icons["itemList"].getIndex()
        if len(index) == 0:
            return None
        index = index[0]
        item = self.displayItems[index]
        for i in range(len(self.savedItems)):
            if item["id"] == self.savedItems[i]["id"]:
                self.targetItemIndex = i
                break
        self.icons["spoofTargetItemDisplay"].set(self.savedItems[self.targetItemIndex]["itemAssetName"])

    def spoofItems(self):
        self.savedItems[self.targetItemIndex]["position"]["x"] = self.savedItems[self.placeholderItemIndex]["position"]["x"]
        self.savedItems[self.targetItemIndex]["position"]["y"] = self.savedItems[self.placeholderItemIndex]["position"]["y"]
        self.savedItems[self.targetItemIndex]["position"]["z"] = self.savedItems[self.placeholderItemIndex]["position"]["z"]
        self.savedItems[self.targetItemIndex]["rotation"]["x"] = self.savedItems[self.placeholderItemIndex]["rotation"]["x"]
        self.savedItems[self.targetItemIndex]["rotation"]["y"] = self.savedItems[self.placeholderItemIndex]["rotation"]["y"]
        self.savedItems[self.targetItemIndex]["rotation"]["z"] = self.savedItems[self.placeholderItemIndex]["rotation"]["z"]
        self.savedItems[self.targetItemIndex]["parentName"] = self.savedItems[self.placeholderItemIndex]["parentName"]
        self.savedItems[self.targetItemIndex]["storagedIn"] = self.savedItems[self.placeholderItemIndex]["storagedIn"]
        self.savedItems[self.placeholderItemIndex]["parentName"] = ""
        self.savedItems[self.placeholderItemIndex]["storagedIn"] = "inventory"

    def setAllTo(self):
        dataPoint = self.icons["setAllOptionMenu"].get()
        if dataPoint == "":
            return None
        data = self.icons["setAllEntry"].get()
        
        if "tion" in dataPoint:
            for x in ["x", "y", "z"]:
                if dataPoint[-1] == x:
                    for i in range(len(self.displayItems)):
                        self.displayItems[i][dataPoint[0:7]]["x"] = data
        else:
            for i in range(len(self.displayItems)):
                self.displayItems[i][dataPoint] = data
            
        
        for i in self.displayItems:
            for x in range(len(self.savedItems)):
                if i["id"] == self.savedItems[x]["id"]:
                    self.savedItems[x] = i
                    break

        
        self.applyFilters()

    def copyPosition(self):
        position = []
        position.append(self.icons["position xEntry"].get())
        position.append(self.icons["position yEntry"].get())
        position.append(self.icons["position zEntry"].get())
        position.append(self.icons["storagedInEntry"].get())
        return position

    def pastePosition(self, position):
        self.icons["position xEntry"].set(position[0])
        self.icons["position yEntry"].set(position[1])
        self.icons["position zEntry"].set(position[2])
        self.icons["storagedInEntry"].set(position[3])

        self.saveItem()

    def exportDisplayAsSave(self):
        existingFiles = []
        for root, dirs, files in os.walk("editor_data/out"):
            for file in files:
                existingFiles.append(file)


        fileName = ""
        keys = list(self.filters.keys())
        if "id" in keys:
            fileName = "items where id " + self.filters["id"][1] + " " + self.filters["id"][0]
        else:
            if "itemAssetName" in keys:
                fileName = self.filters["itemAssetName"][0] + "s"
            else:
                fileName = "items"
        if "storagedIn" in keys:
            fileName += " stored in " + self.filters["storagedIn"][0]
        if "parentName" in keys:
            fileName += " from " + self.filters["parentName"][0]
        
            
        contents = self.preData + '{"savedItems":['
        for i in self.displayItems:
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
        file = open("editor_data/out/" + fileName, "w")
        file.write(contents)
        file.close()

    def copyId(self):
        subprocess.run("clip", text=True, input=self.icons["idDisplayLabel"].get())

    def sortItems(self):
        key = self.icons["sortTermOptionBox"].get()
        ascending = self.icons["sortTypeOptionBox"].get()
        if ascending == "ascending":
            ascending = True
        else:
            ascending = False
        if key == "Unsorted":
            self.applyFilters()
        else:
            if key.split(" ")[0].endswith("tion"):
                if key[0] == "p":
                    key1 = "position"
                else:
                    key1 = "rotation"
                key2 = key[-1]
            else:
                key1 = key
                key2 = None
            self.applyFilters()
            self.displayItems = self.sortFunction(self.displayItems, key1, key2, ascending)
            
            self.refreshList()

    def refreshList(self):
        self.icons["itemList"].clear()
        for i in range(len(self.displayItems)):
            self.icons["itemList"].insert(i, self.displayItems[i]["itemAssetName"])

    def returnSelectedItemId(self):
        return self.displayItems[self.itemIndex]["id"]
    
    def returnPreviousIndex(self):
        return self.previousIndex








