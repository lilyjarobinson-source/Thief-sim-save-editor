from ThiefMenu import menu
class otherFilesMenu(menu):
    def assignIconFunctions(self):
        self.icons["loadFileButtons"].bindFunction(self.reload)
        self.icons["saveFileButtons"].bindFunction(self.saveFiles)
        self.icons["slotsList"].bindFunctionToChange(self.loadSlottedItem)
        self.icons["copyPositionButton"].bindFunction(self.main.copyItemPosition)
        self.icons["pastePositionButton"].bindFunction(self.main.pasteItemPosition)
        self.icons["nameEntry"].bindFunctionToKeypress(lambda index : self.saveItem("name"))
        self.icons["positionXEntry"].bindFunctionToKeypress(lambda index : self.saveItem("playX"))
        self.icons["positionYEntry"].bindFunctionToKeypress(lambda index : self.saveItem("playY"))
        self.icons["positionZEntry"].bindFunctionToKeypress(lambda index : self.saveItem("playZ"))
        self.icons["sceneEntry"].bindFunctionToKeypress(lambda index : self.saveItem("scene"))
        self.icons["vehicalPositionXEntry"].bindFunctionToKeypress(lambda index : self.saveItem("vehX"))
        self.icons["vehicalPositionYEntry"].bindFunctionToKeypress(lambda index : self.saveItem("vehY"))
        self.icons["vehicalPositionZEntry"].bindFunctionToKeypress(lambda index : self.saveItem("vehZ"))
        self.icons["vehicalRotationXEntry"].bindFunctionToKeypress(lambda index : self.saveItem("vehRX"))
        self.icons["vehicalRotationYEntry"].bindFunctionToKeypress(lambda index : self.saveItem("vehRY"))
        self.icons["vehicalRotationZEntry"].bindFunctionToKeypress(lambda index : self.saveItem("vehRZ"))

    def initialise(self, kwargs):
        self.reload()
        
        self.icons["slotIdLabel"].deactivate()
        self.icons["itemIdLabel"].deactivate()
        self.icons["slotIdDisplayLabel"].deactivate()
        self.icons["itemIdEntry"].deactivate()

        self.quickAccessEntryLoaded = False
        

    def reload(self):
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

        self.icons["slotsList"].clear()
        for i in range(len(self.slottedItemsData)):
            self.icons["slotsList"].insert(i, self.slottedItemsData[i]["slotId"])

        self.icons["nameEntry"].set(self.nameData)

        self.icons["positionXEntry"].set(self.playerX)
        self.icons["positionYEntry"].set(self.playerY)
        self.icons["positionZEntry"].set(self.playerZ)
        self.icons["sceneEntry"].set(self.sceneData)

        self.icons["vehicalPositionXEntry"].set(self.vehicalX)
        self.icons["vehicalPositionYEntry"].set(self.vehicalY)
        self.icons["vehicalPositionZEntry"].set(self.vehicalZ)
        self.icons["vehicalRotationXEntry"].set(self.vehicalRotationX)
        self.icons["vehicalRotationYEntry"].set(self.vehicalRotationY)
        self.icons["vehicalRotationZEntry"].set(self.vehicalRotationZ)

    def saveFiles(self):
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
    

    def loadSlottedItem(self, root):
        if not self.quickAccessEntryLoaded:
            self.icons["slotIdLabel"].activate(root, self.theme)
            self.icons["itemIdLabel"].activate(root, self.theme)
            self.icons["slotIdDisplayLabel"].activate(root, self.theme)
            self.icons["itemIdEntry"].activate(root, self.theme)
            self.icons["itemIdEntry"].bindFunctionToKeypress(lambda index : self.saveItem("slot"))
            self.quickAccessEntryLoaded = True
        self.itemIndex = self.icons["slotsList"].getIndex()
        if len(self.itemIndex) == 0:
            self.itemIndex = None
            return None
        self.itemIndex = self.itemIndex[0]
        item = self.slottedItemsData[self.itemIndex]
        self.icons["slotIdDisplayLabel"].set(item["slotId"])
        self.icons["itemIdEntry"].set(item["itemId"])

    def saveItem(self, option):
        match option:
            case "name":
                self.nameData = self.icons["nameEntry"].get()
            case "playX":
                self.playerX = self.icons["positionXEntry"].get()
            case "playY":
                self.playerY = self.icons["positionYEntry"].get()
            case "playZ":
                self.playerZ = self.icons["positionZEntry"].get()
            case "scene":
                self.sceneData = self.icons["sceneEntry"].get()
            case "vehX":
                self.vehicalX = self.icons["vehicalPositionXEntry"].get()
            case "vehY":
                self.vehicalY = self.icons["vehicalPositionYEntry"].get()
            case "vehZ":
                self.vehicalZ = self.icons["vehicalPositionZEntry"].get()
            case "vehRX":
                self.vehicalRotationX = self.icons["vehicalRotationXEntry"].get()
            case "vehRY":
                self.vehicalRotationY = self.icons["vehicalRotationXEntry"].get()
            case "vehRZ":
                self.vehicalRotationZ = self.icons["vehicalRotationZEntry"].get()
            case "slot":
                for i in range(len(self.slottedItemsData)):
                    if self.slottedItemsData[i]["slotId"] == self.icons["slotIdDisplayLabel"].get():
                        self.slottedItemsData[i]["itemId"] = self.icons["itemIdEntry"].get()
                        break

    def copyPosition(self):
        position = []
        position.append(self.icons["positionXEntry"].get())
        position.append(self.icons["positionYEntry"].get())
        position.append(self.icons["positionZEntry"].get())
        position.append(self.icons["sceneEntry"].get())
        return position

    def pastePosition(self, position):
        if position[3] in ["stolenAndSold", "", "", "carstorage12321321321321", "inventory", "hideout_scene_3942bc6a-33c3-4df0-aa1a-75c9ac25bee3"]:
            return None
        
        self.playerX = position[0]
        self.playerY = position[1]
        self.playerZ = position[2]
        self.sceneData = position[3]

        self.icons["positionXEntry"].set(self.playerX)
        self.icons["positionYEntry"].set(self.playerY)
        self.icons["positionZEntry"].set(self.playerZ)
        self.icons["sceneEntry"].set(self.sceneData)
