class itemsDataManager:
    def __init__(self, main):
        self.main = main

    def newItem(self):
        return {
            "itemAssetName":"",
            "id":"",
            "position":{
                "x":0.0,
                "y":0.0,
                "z":0.0,
            },
            "rotation":{
                "x":0.0,
                "y":0.0,
                "z":0.0,
            },
            "parentName":"",
            "stealableCarName":"",
            "isPicked":"",
            "durability":0.0,
            "storagedIn":""
        }

    def loadItems(self, targetFile="items"):
        return self.parseItems(self.main.readFile(targetFile))

    def parseItems(self, contents):
        contents = contents[3:].split("[")
        contents[1] = contents[1].split("]")[0]
        items = contents[1].split("itemAssetName")
        resultItems = []
        for i in items[1:]:
            item = i.split(",")
            itemToSave = self.newItem()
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
            resultItems.append(itemToSave)
        return resultItems

    def saveItems(self, itemsList, targetFile="items"):
        self.main.writeFile(targetFile, self.formatData(itemsList))

    def formatData(self, itemsList):
        contents = '{"savedItems":['
        for i in itemsList:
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
        contents = contents[:-1] + '],"savedStolenItems":[]}'
        return contents
