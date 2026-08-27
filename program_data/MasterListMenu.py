import os
from ThiefMenu import menu

class masterListMenu(menu):
    def __init__(self):
        super().__init__()
        self.defaultDisplayItems = []
        self.defaultSavedItems = []
        self.filters = {}
        self.isAffectedBySaveChange = False
    
    def assignIconFunctions(self):
        self.icons["backButton"].bindFunction(lambda : self.main.changeMenu(2))
        self.icons["previousMenuButton"].bindFunction(lambda : self.main.loadMenuWithItem(self.returnPreviousIndex(), False, True, self.returnSelectedItemId()))
        
        self.icons["loadFileButton"].bindFunction(self.loadDefaultFile)
        self.icons["saveFileButton"].bindFunction(self.saveFile)
        
        self.icons["itemList"].bindFunctionToChange(self.loadItem)
        
        self.icons["filterResetButton"].bindFunction(self.resetFilters)
        self.icons["filterApplyButton"].bindFunction(self.getFilters)
        self.icons["filtersDisplayListbox"].bindFunctionToChange(self.removeFilter)
        self.icons["filterEntryBox"].bindFunctionToKeypress(self.getFilters)
        self.icons["filterTypeOptionMenu"].bindFunctionToKeypress(self.getFilters)
        
        #self.icons["copyIdButton"].bindFunction(self.loadDefaultFile)
        self.icons["updateButton"].bindFunction(self.loadFiles)
        
        self.icons["ExportDisplayedItemsAsSaveButton"].bindFunction(self.exportDisplayAsSave)


    
    def initialise(self, kwargs):
        self.loadDefaultFile()
        self.applyFilters()
        
        if "inbound" in kwargs:
            if kwargs["itemId"] != "":
                self.loadItem(kwargs["itemId"])

            if kwargs["inbound"]:
                self.icons["previousMenuButton"].raiseObj()
                self.icons["loadFileButton"].place([304, 1], [75, 19])
                self.icons["saveFileButton"].place([380, 1], [75, 19])
                self.previousIndex = kwargs["previousIndex"]
            else:
                self.icons["saveFileButton"].raiseObj()
                self.icons["loadFileButton"].place([304, 1], [100, 19])
                self.icons["saveFileButton"].place([405, 1], [100, 19])
        else:
            self.icons["saveFileButton"].raiseObj()
            self.icons["loadFileButton"].place([304, 1], [100, 19])
            self.icons["saveFileButton"].place([405, 1], [100, 19])


    def loadFiles(self):
        items = []
        for root, dirs, files in os.walk("default savoes"):
            for i in files:
                items.append(i)
        
        self.loadDefaultFile()

        for i in items:
            self.loadDefaultFileOld(i)
        self.applyFilters()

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
        self.applyFilters()

    def saveFile(self):
        for i in self.defaultDisplayItems:
            for x in range(len(self.defaultSavedItems)):
                if i["id"] == self.defaultSavedItems[x]["id"]:
                    self.defaultSavedItems[x] = i
                    break
        
        contents = self.preData + '{"savedItems":['
        for i in self.defaultSavedItems:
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
        file = open("masterList.txt", "w")
        file.write(contents)
        file.close()


    def loadDefaultFileOld(self, targetFile=""):
        self.location = "default saves/" + targetFile
        file = open(self.location, "r")
        contents = file.read()
        file.close()

        self.preData = contents[0:3] 
        contents = contents[3:].split("[")
        contents[1] = contents[1].split("]")[0]
        items = contents[1].split("itemAssetName")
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
            exists = False
            for x in self.defaultSavedItems:
                if itemToSave["id"] == x["id"]:
                    exists = True
                    print(itemToSave["itemAssetName"])
                    break
            if not exists:
                self.defaultSavedItems.append(itemToSave)

    def loadItem(self, givenId=""):
        self.itemIndex = -1
        if givenId == "":
            self.itemIndex = self.icons["itemList"].getIndex()
            if len(self.itemIndex) == 0:
                self.itemIndex = None
                return None
            self.itemIndex = self.itemIndex[0]
        else:
            for i in range(len(self.defaultDisplayItems)):
                if self.defaultDisplayItems[i]["id"] == givenId:
                    self.itemIndex = i
                    break
        if self.itemIndex == -1:
            return None
        item = self.defaultDisplayItems[self.itemIndex]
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
        self.defaultDisplayItems = []
        for i in self.defaultSavedItems:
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
                self.defaultDisplayItems.append(i)

        self.icons["itemList"].clear()
        for i in range(len(self.defaultDisplayItems)):
            self.icons["itemList"].insert(i, self.defaultDisplayItems[i]["itemAssetName"])

        self.icons["itemCountLabel"].set(len(self.defaultDisplayItems))
    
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

    def exportDisplayAsSave(self):
        existingFiles = []
        for root, dirs, files in os.walk("editor_data/out"):
            for file in files:
                existingFiles.append(file)

        fileNumber = 0
        for i in existingFiles:
            if i.startswith("items "):
                number = int(i.split(" ")[1])
                if number >= fileNumber:
                    fileNumber += 1
        
            
        contents = self.preData + '{"savedItems":['
        for i in self.defaultDisplayItems:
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
        file = open("editor_data/out/items " + str(fileNumber), "w")
        file.write(contents)
        file.close()

    def returnSelectedItemId(self):
        return self.defaultDisplayItems[self.itemIndex]["id"]
    
    def returnPreviousIndex(self):
        return self.previousIndex
