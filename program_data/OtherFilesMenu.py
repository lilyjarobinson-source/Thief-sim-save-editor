from ThiefMenu import menu
class otherFilesMenu(menu):
    def assignIconFunctions(self):
        self.icons["loadButton"].bindFunction(self.reload)
        self.icons["saveButton"].bindFunction(self.saveFiles)
        self.icons["slotsList"].bindFunctionToChange(self.loadSlottedItem)
        self.icons["copyPositionButton"].bindFunction(self.main.copyItemPosition)
        self.icons["pastePositionButton"].bindFunction(self.main.pasteItemPosition)
        self.icons["nameEntry"].bindFunctionToKeypress(lambda : self.saveItem("name"))
        self.icons["positionXEntry"].bindFunctionToKeypress(lambda : self.saveItem("playX"))
        self.icons["positionYEntry"].bindFunctionToKeypress(lambda : self.saveItem("playY"))
        self.icons["positionZEntry"].bindFunctionToKeypress(lambda : self.saveItem("playZ"))
        self.icons["sceneEntry"].bindFunctionToKeypress(lambda : self.saveItem("scene"))
        self.icons["vehicalPositionXEntry"].bindFunctionToKeypress(lambda : self.saveItem("vehX"))
        self.icons["vehicalPositionYEntry"].bindFunctionToKeypress(lambda : self.saveItem("vehY"))
        self.icons["vehicalPositionZEntry"].bindFunctionToKeypress(lambda : self.saveItem("vehZ"))
        self.icons["vehicalRotationXEntry"].bindFunctionToKeypress(lambda : self.saveItem("vehRX"))
        self.icons["vehicalRotationYEntry"].bindFunctionToKeypress(lambda : self.saveItem("vehRY"))
        self.icons["vehicalRotationZEntry"].bindFunctionToKeypress(lambda : self.saveItem("vehRZ"))
        self.icons["backButton"].bindFunction(lambda : self.main.changeMenu("mainMenu"))

    def initialise(self, kwargs):
        self.reload()
        
        self.icons["slotIdLabel"].deactivate()
        self.icons["itemIdLabel"].deactivate()
        self.icons["slotIdDisplayLabel"].deactivate()
        self.icons["itemIdEntry"].deactivate()

        self.quickAccessEntryLoaded = False
        

    def reload(self):
        self.nameData = self.main.readFile("name_")[4:-1]
        positionData = self.main.readFile("position_")[3:]
        self.sceneData = self.main.readFile("scene_")[4:-1]
        slottedItemsData = self.main.readFile("slottedItems")[3:]
        vehiclePositionData = self.main.readFile("vehicleposition_")[3:]
        vehicleRotationData = self.main.readFile("vehiclerotation_")[3:]

        self.playerX = positionData.split("x")[1].split(",")[0][2:]
        self.playerY = positionData.split("y")[1].split(",")[0][2:]
        self.playerZ = positionData.split("z")[1].split(",")[0][2:-1]

        self.vehicalX = vehiclePositionData.split("x")[1].split(",")[0][2:]
        self.vehicalY = vehiclePositionData.split("y")[1].split(",")[0][2:]
        self.vehicalZ = vehiclePositionData.split("z")[1].split(",")[0][2:-1]

        self.vehicalRotationX = vehicleRotationData.split("x")[1].split(",")[0][2:]
        self.vehicalRotationY = vehicleRotationData.split("y")[1].split(",")[0][2:]
        self.vehicalRotationZ = vehicleRotationData.split("z")[1].split(",")[0][2:-1]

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
        self.main.writeFileStealth("name_", f"\"{self.nameData}\"")
        self.main.writeFileStealth("position_", "{" + f"\"x\":{self.playerX},\"y\":{self.playerY},\"z\":{self.playerZ}" + "}")
        self.main.writeFileStealth("scene_", f"\"{self.sceneData}\"")
        
        content = "{\"savedItems\":["
        for i in self.slottedItemsData:
            content += "{" + f"\"slotId\":{i['slotId']},\"itemId\":\"{i['itemId']}\"" + "},"
        self.main.writeFileStealth("slottedItems", f"{content[:-1]}]" + "}")
        self.main.writeFileStealth("vehicleposition_", "{" + f"\"x\":{self.vehicalX},\"y\":{self.vehicalY},\"z\":{self.vehicalZ}" + "}")
        self.main.writeFile("vehiclerotation_", "{" + f"\"x\":{self.vehicalRotationX},\"y\":{self.vehicalRotationY},\"z\":{self.vehicalRotationZ}" + "}")

    def loadSlottedItem(self):
        if not self.quickAccessEntryLoaded:
            self.icons["slotIdLabel"].activate(self.main.root, self.theme)
            self.icons["itemIdLabel"].activate(self.main.root, self.theme)
            self.icons["slotIdDisplayLabel"].activate(self.main.root, self.theme)
            self.icons["itemIdEntry"].activate(self.main.root, self.theme)
            self.icons["itemIdEntry"].bindFunctionToKeypress(lambda : self.saveItem("slot"))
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
