from ThiefMenu import menu
from tkinter import PhotoImage

class camera:
    position = [0,0]
    zoomScale = 1

    def translate(self, vector):
        self.position[0] += vector[0]
        self.position[1] += vector[1]

    def seePoint(self, point):
        newX = 313.5 + (-point[0] - self.position[0]) / self.zoomScale
        newY = 166.5 + (point[1] - self.position[1]) / self.zoomScale
        return [newX, newY]

class locationViewMenu(menu):
    displayItems = []
    savedItems = []
    filters = {}
    canvasDisplayList = []
    displayNames = False
    defaultItems = False
    
    showPlayer = False
    showPlayerName = False
    showVehical = False
    showVehicalName = False

    scene = ""
    locationFilter = ""
    
    playerX = 0
    playerY = 0
    playerZ = 0

    playerCameraPos = [0,0]

    vehicalX = 0
    vehicalY = 0
    vehicalZ = 0

    vehicalCameraPos = [0,0]

    vehicalRotationX = 0
    vehicalRotationY = 0
    vehicalRotationY = 0

    camera = camera()

    itemSelected = False
    selectedItemIndex = -1
    noneItemSelected = True
    playerClosest = False
    selectedItemDataString = ""

    
    relevantSettings = ["mapPointerIcon"]
    showArrow = False
    showWojack = False
    wojack = None

    previousIndex = -1

    oldMousePos = [0, 0]
    
    def assignIconFunctions(self):
        self.icons["backButton"].bindFunction(lambda : self.main.changeMenu(2))

        self.icons["displayButton"].bindFunction(self.updateCanvas)
        self.icons["resetButton"].bindFunction(self.resetCanvas)

        self.icons["dsplayItemsButton"].bindFunction(self.toggleDisplayedFile)
        self.icons["displayNameButton"].bindFunction(self.toggleDisplayNames)

        self.icons["displayPlayerButton"].bindFunction(self.togglePlayer)
        self.icons["displayPlayerNameButton"].bindFunction(self.togglePlayerName)

        self.icons["dsplayVehicalButton"].bindFunction(self.toggleVehical)
        self.icons["displayVehicalNameButton"].bindFunction(self.toggleVehicalName)

        self.icons["previousMenuButton"].bindFunction(lambda : self.main.loadMenuWithItem(self.returnPreviousIndex(), False, self.returnIfItemInMasterList(), self.returnSelectedItemId()))

        self.icons["canvas"].obj.bind('<ButtonPress-3>', self.dragCanvasStart)
        self.icons["canvas"].obj.bind('<B3-Motion>', lambda event : self.drag(event))
        self.icons["canvas"].obj.bind('<MouseWheel>', self.zoom)
        self.icons["canvas"].obj.bind('<Button-1>', self.selectItem)

        self.icons["locationOptionMenu"].bindFunctionToKeypress(self.getLocationFilter)

        self.icons["filterResetButton"].bindFunction(self.resetFilters)
        self.icons["filterApplyButton"].bindFunction(self.getFilters)
        self.icons["filtersDisplayListbox"].bindFunctionToChange(self.removeFilter)
        self.icons["filterEntryBox"].bindFunctionToKeypress(self.getFilters)
        self.icons["filterTypeOptionMenu"].bindFunctionToKeypress(self.getFilters)
    
    def initialise(self, kwargs):
        inbound = kwargs["inbound"] if "inbound" in kwargs else False

        
        settings = self.queryRelevantSettings()
        self.showWojack = False
        self.showArrow = False
        if len(settings) > 0:
            if settings["mapPointerIcon"] == "Wojack":
                self.showWojack = True
                self.wojack = PhotoImage(file="editor_data/images/wojack_pointing.png")
            elif settings["mapPointerIcon"] == "Arrow":
                self.showArrow = True
        
        self.loadPlayerAndVehicalPos()
        self.loadScene()
        
        self.showPlayer = False
        self.showPlayerName = False
        self.showVehical = False
        self.showVehicalName = False
        
        self.togglePlayer()
        self.togglePlayerName()
        self.toggleVehical()
        self.toggleVehicalName()
        self.reload()
        
        if inbound:
            self.icons["displayButton"].place([404, 1], [50, 19])
            self.icons["previousMenuButton"].raiseObj()
            self.previousIndex = kwargs["previousIndex"]
            self.defaultItems = kwargs["default"]
            
            itemIndex = None
            for x in range(len(self.savedItems)):
                if self.savedItems[x]["id"] == kwargs["itemId"]:
                    itemIndex = x
                    break
            
            self.resetFilters()
            self.locationFilter = self.savedItems[itemIndex]["storagedIn"]
            self.applyFilters()
            
            for x in range(len(self.displayItems)):
                if self.displayItems[x]["id"] == kwargs["itemId"]:
                    itemIndex = x
                    break
            
            self.camera.position = [-float(self.displayItems[itemIndex]["position"]["x"]), float(self.displayItems[itemIndex]["position"]["z"])]
            self.camera.zoomScale = 1
                    
            self.itemSelected = True
            self.noneItemSelected = False
            self.selectedItemIndex = itemIndex
            selectedItemId = self.canvasDisplayList[itemIndex][3]
            self.selectedItemDataString = ""
            for i in self.displayItems:
                if i["id"] == selectedItemId:
                    for x in i.keys():
                        if type(i[x]) == dict:
                            self.selectedItemDataString += x + " x : " + i[x]["x"] + "\n"
                            self.selectedItemDataString += x + " y : " + i[x]["y"] + "\n"
                            self.selectedItemDataString += x + " z : " + i[x]["z"] + "\n"
                        else:
                            self.selectedItemDataString += x + " : " + i[x] + "\n"
                    break
            self.updateCanvas()
        
        else:
            self.icons["displayButton"].place([404, 1], [101, 19])
            self.icons["displayButton"].raiseObj()
            self.locationFilter = self.scene
        
        self.icons["locationOptionMenu"].setSelectedOption(self.locationFilter)
            
        if self.defaultItems:
            self.icons["dsplayItemsButton"].set("load items file")
            self.loadDefaultFile()
        else:
            self.icons["dsplayItemsButton"].set("load default items file")
            self.loadFile()

    def checkLoadedFile(self):
        file = open("editor_data\\mapData.txt", "r")
        contents = file.read()
        file.close()

        if contents == "True":
            self.defaultItems = False
        else:
            self.defaultItems = True

    def loadFile(self):
        self.location = self.path + "\\items"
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

    def loadPlayerAndVehicalPos(self):
        file = open(self.path + "/position_", "r")
        positionData = file.read()[3:]
        file.close()
        
        file = open(self.path + "/vehicleposition_", "r")
        vehiclepositionData = file.read()[3:]
        file.close()
        
        file = open(self.path + "/vehiclerotation_", "r")
        vehiclerotationData = file.read()[3:]
        file.close()
        
        self.playerX = float(positionData.split("x")[1].split(",")[0][2:])
        self.playerY = float(positionData.split("x")[1].split(",")[0][2:])
        self.playerZ = float(positionData.split("z")[1].split(",")[0][2:-1])

        self.vehicalX = float(vehiclepositionData.split("x")[1].split(",")[0][2:])
        self.vehicalY = float(vehiclepositionData.split("x")[1].split(",")[0][2:])
        self.vehicalZ = float(vehiclepositionData.split("z")[1].split(",")[0][2:-1])

        self.vehicalRotationX = float(vehiclerotationData.split("x")[1].split(",")[0][2:])
        self.vehicalRotationY = float(vehiclerotationData.split("x")[1].split(",")[0][2:])
        self.vehicalRotationZ = float(vehiclerotationData.split("z")[1].split(",")[0][2:-1])

    def loadScene(self):
        file = open(self.path + "/scene_", "r")
        self.scene = file.read()[4:-1]
        file.close()
        

    def loadDefaultFile(self):
        file = open("editor_data/masterList.txt", "r")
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

    def reload(self):
        self.itemSelected = False
        self.loadPlayerAndVehicalPos()
        self.loadScene()
        self.icons["locationOptionMenu"].setSelectedOption(self.scene)
        self.locationFilter = self.scene
        if self.defaultItems:
            self.loadDefaultFile()
            self.icons["dsplayItemsButton"].set("load items file")
        else:
            self.loadFile()
            self.icons["dsplayItemsButton"].set("load default items file")
        self.getFilters()
        self.resetCanvas()
    
    def getFilters(self):
        self.itemSelected = False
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
            if self.locationFilter != "All":
                if not i["storagedIn"] == self.locationFilter:
                    continue
            criteria = 0
            for x in filtersKeys:
                if self.filters[x][1] == "includes":
                    if self.filters[x][0] in i[x].lower():
                        criteria += 1
                elif self.filters[x][1] == "doesn't include":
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
        self.updateCanvas()

    def resetFilters(self):
        self.itemSelected = False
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

    def getLocationFilter(self):
        self.itemSelected = False
        self.locationFilter = self.icons["locationOptionMenu"].get()
        self.applyFilters()
        self.resetCanvas()

    def updateCanvas(self):
        self.canvasDisplayList = []
        for i in self.displayItems:
            self.canvasDisplayList.append([i["itemAssetName"]] + self.camera.seePoint([float(i["position"]["x"]), float(i["position"]["z"])]) + [i["id"]])
        self.playerCameraPos = self.camera.seePoint([self.playerX, self.playerZ])
        self.vehicalCameraPos = self.camera.seePoint([self.vehicalX, self.vehicalZ])
        self.icons["canvas"].clear()

        self.icons["canvas"].write(2, 328, "Camera at : {0}, {1}".format(-int(self.camera.position[0]), int(self.camera.position[1])), "sw")
        
        for i in self.canvasDisplayList:
            self.icons["canvas"].dot(i[1], i[2])
            if self.displayNames:
                self.icons["canvas"].write(i[1]+2, i[2]+2, i[0], "nw")

        if self.itemSelected:
            if self.selectedItemIndex > -1:
                self.icons["canvas"].write(2, 0, self.selectedItemDataString, "nw")
                self.icons["canvas"].write(self.canvasDisplayList[self.selectedItemIndex][1]+2, self.canvasDisplayList[self.selectedItemIndex][2]+2, self.canvasDisplayList[self.selectedItemIndex][0], "nw")
                if self.showArrow:
                    self.icons["canvas"].line(622, 0, self.canvasDisplayList[self.selectedItemIndex][1], self.canvasDisplayList[self.selectedItemIndex][2], "last")
                elif self.showWojack:
                    self.icons["canvas"].image(self.canvasDisplayList[self.selectedItemIndex][1]-5, self.canvasDisplayList[self.selectedItemIndex][2]+20, self.wojack, "e")
            elif self.noneItemSelected:
                self.icons["canvas"].write(2, 0, self.selectedItemDataString, "nw")
                if self.showArrow:
                    if self.playerClosest:
                        self.icons["canvas"].line(622, 0,  self.playerCameraPos[0],  self.playerCameraPos[1], "last")
                    else:
                        self.icons["canvas"].line(622, 0,  self.vehicalCameraPos[0],  self.vehicalCameraPos[1], "last")
                elif self.showWojack:
                    if self.playerClosest:
                        self.icons["canvas"].image( self.playerCameraPos[0]-5,  self.playerCameraPos[1]+20, self.wojack, "e")
                    else:
                        self.icons["canvas"].image( self.vehicalCameraPos[0]-5,  self.vehicalCameraPos[1]+20, self.wojack, "e")
            
            
        if self.scene == self.locationFilter:
            if self.showPlayer:
                self.icons["canvas"].dot(self.playerCameraPos[0], self.playerCameraPos[1])
                if self.showPlayerName:
                    self.icons["canvas"].write(self.playerCameraPos[0]+2, self.playerCameraPos[1]+2, "Thief", "nw")
            if self.showVehical:
                self.icons["canvas"].dot(self.vehicalCameraPos[0], self.vehicalCameraPos[1])
                if self.showVehicalName:
                    self.icons["canvas"].write(self.vehicalCameraPos[0]+2, self.vehicalCameraPos[1]+2, "Thief vehical", "nw")

    def resetCanvas(self):
        self.itemSelected = False
        if len(self.displayItems) == 0:
            return None
        item = self.displayItems[0]
        self.camera.position = [-float(item["position"]["x"]), float(item["position"]["z"])]
        self.camera.zoomScale = 1
        self.updateCanvas()

    def toggleDisplayNames(self):
        self.displayNames = not self.displayNames
        self.updateCanvas()
        self.icons["displayNameButton"].set("Hide names" if self.displayNames else "Show names")

    def toggleDisplayedFile(self):
        self.itemSelected = False
        self.defaultItems = not self.defaultItems
        if self.defaultItems:
            self.loadDefaultFile()
            self.icons["dsplayItemsButton"].set("load items file")
        else:
            self.loadFile()
            self.icons["dsplayItemsButton"].set("load default items file")
        file = open("editor_data\\mapData.txt", "w")
        file.write(str(self.defaultItems))
        file.close()
        self.applyFilters()
        self.updateCanvas()

    def dragCanvasStart(self, event):
        self.oldMousePos = [event.x, event.y]

    def zoom(self, event):
        if event.delta < 0:
            self.camera.zoomScale *= 1.25
        else:
            self.camera.zoomScale /= 1.25
        self.updateCanvas()
            
    def drag(self, event):
        mousePos = [event.x, event.y]
        self.camera.translate([(self.oldMousePos[0] - mousePos[0]) * self.camera.zoomScale, (self.oldMousePos[1] - mousePos[1]) * self.camera.zoomScale])
        self.oldMousePos = mousePos.copy()
        self.updateCanvas()

    def togglePlayer(self):
        self.showPlayer = not self.showPlayer
        self.icons["displayPlayerButton"].set("Hide player" if self.showPlayer else "Show player")
        self.updateCanvas()
        
    def togglePlayerName(self):
        self.showPlayerName = not self.showPlayerName
        self.icons["displayPlayerNameButton"].set("Hide player name" if self.showPlayerName else "Show player name")
        self.updateCanvas()

    def toggleVehical(self):
        self.showVehical = not self.showVehical
        self.icons["dsplayVehicalButton"].set("Hide player vehical" if self.showVehical else "Show player vehical")
        self.updateCanvas()
        
    def toggleVehicalName(self):
        self.showVehicalName = not self.showVehicalName
        self.icons["displayVehicalNameButton"].set("Hide vehical name" if self.showVehicalName else "Show vehical name")
        self.updateCanvas()

    def selectItem(self, event, mousePos=None):
        if mousePos == None:
            mouseX = event.x
            mouseY = event.y
        else:
            mouseX = mousePos[0]
            mouseY = mousePos[1]
        closestItemIndex = -1
        closestDistance = ((mouseX - self.playerCameraPos[0]) ** 2 + (mouseY - self.playerCameraPos[1]) ** 2) ** 0.5
        distance = ((mouseX - self.vehicalCameraPos[0]) ** 2 + (mouseY - self.vehicalCameraPos[1]) ** 2) ** 0.5
        if distance < closestDistance:
            self.playerClosest = False
            closestDistance = distance
        else:
            self.playerClosest = True
        for i in range(0, len(self.canvasDisplayList)):
            distance = ((mouseX - self.canvasDisplayList[i][1]) ** 2 + (mouseY - self.canvasDisplayList[i][2]) ** 2) ** 0.5
            if distance < closestDistance:
                closestDistance = distance
                closestItemIndex = i
        
        self.itemSelected = True
        if closestItemIndex == -1:
            self.noneItemSelected = True
            self.selectedItemIndex = -1
            self.selectedItemDataString = ""
            if self.playerClosest:
                self.selectedItemDataString += "Thief\n"
                self.selectedItemDataString += "Position X : " + str(self.playerX) + "\n"
                self.selectedItemDataString += "Position Y : " + str(self.playerY) + "\n"
                self.selectedItemDataString += "Position Z : " + str(self.playerZ) + "\n"
            else:
                self.selectedItemDataString += "Thief vehical\n"
                self.selectedItemDataString += "Position X : " + str(self.vehicalX) + "\n"
                self.selectedItemDataString += "Position Y : " + str(self.vehicalY) + "\n"
                self.selectedItemDataString += "Position Z : " + str(self.vehicalZ) + "\n"
                self.selectedItemDataString += "Rotation X : " + str(self.vehicalRotationX) + "\n"
                self.selectedItemDataString += "Rotation Y : " + str(self.vehicalRotationY) + "\n"
                self.selectedItemDataString += "Rotation Z : " + str(self.vehicalRotationZ) + "\n"
        else:
            self.noneItemSelected = False
            self.selectedItemIndex = closestItemIndex
            selectedItemId = self.canvasDisplayList[closestItemIndex][3]
            self.selectedItemDataString = ""
            for i in self.displayItems:
                if i["id"] == selectedItemId:
                    for x in i.keys():
                        if type(i[x]) == dict:
                            self.selectedItemDataString += x + " x : " + i[x]["x"] + "\n"
                            self.selectedItemDataString += x + " y : " + i[x]["y"] + "\n"
                            self.selectedItemDataString += x + " z : " + i[x]["z"] + "\n"
                        else:
                            self.selectedItemDataString += x + " : " + i[x] + "\n"
                    break
        self.updateCanvas()

    def returnSelectedItemId(self):
        return self.displayItems[self.selectedItemIndex]["id"]

    def returnIfItemInMasterList(self):
        return self.defaultItems
    
    def returnPreviousIndex(self):
        return self.previousIndex






        
