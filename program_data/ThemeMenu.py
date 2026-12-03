import os
from ThiefMenu import menu
hexDigits = "0123456789abcdef"

class themeMenu(menu):
    def __init__(self):
        super().__init__()
        self.themes = []
        self.loadedTheme = {
            "name" : "",
            "bg" : "",
            "buttonBg" : "",
            "buttonTx" : "",
            "labelBg" : "",
            "labelTx" : "",
            "entryBg" : "",
            "entryTx" : "",
            "optionBoxBg" : "",
            "optionBoxTx" : "",
            "listBoxBg" : "",
            "listBoxTx" : "",
            "canvasBg" : "",
            "canvasTx" : "",
        }
        self.defaultThemeNames = ["Default", "Dark", "Plain", "Fish", "Command Line"]
        self.isAffectedBySaveChange = False
    
    def assignIconFunctions(self):
        self.icons["backButton"].bindFunction(lambda : self.main.changeMenu("mainMenu"))
        self.icons["applyThemeButton"].bindFunction(self.useTheme)
        self.icons["saveThemeButton"].bindFunction(self.saveTheme)
        self.icons["loadThemeButton"].bindFunction(self.loadTheme)
        self.icons["deleteThemeButton"].bindFunction(self.deleteTheme)
        
        self.icons["themeNameEntry"].bindFunctionToKeypress(self.getData)
        self.icons["bgColourEntry"].bindFunctionToKeypress(self.updateBgColour)
        self.icons["buttonBgColourEntry"].bindFunctionToKeypress(lambda : self.updateIconBgColour("button", "buttonBgColourEntry"))
        self.icons["buttonTxColourEntry"].bindFunctionToKeypress(lambda : self.updateIconTxColour("button", "buttonTxColourEntry"))
        self.icons["labelBgColourEntry"].bindFunctionToKeypress(lambda : self.updateIconBgColour("label", "labelBgColourEntry"))
        self.icons["labelTxColourEntry"].bindFunctionToKeypress(lambda : self.updateIconTxColour("label", "labelTxColourEntry"))
        self.icons["entryBgColourEntry"].bindFunctionToKeypress(lambda : self.updateIconBgColour("entry", "entryBgColourEntry"))
        self.icons["entryTxColourEntry"].bindFunctionToKeypress(lambda : self.updateIconTxColour("entry", "entryTxColourEntry"))
        self.icons["optionBoxBgColourEntry"].bindFunctionToKeypress(lambda : self.updateIconBgColour("optionBox", "optionBoxBgColourEntry"))
        self.icons["optionBoxTxColourEntry"].bindFunctionToKeypress(lambda : self.updateIconTxColour("optionBox", "optionBoxTxColourEntry"))
        self.icons["listBoxBgColourEntry"].bindFunctionToKeypress(lambda : self.updateIconBgColour("listBox", "listBoxBgColourEntry"))
        self.icons["listBoxTxColourEntry"].bindFunctionToKeypress(lambda : self.updateIconTxColour("listBox", "listBoxTxColourEntry"))
        self.icons["canvasBgColourEntry"].bindFunctionToKeypress(lambda : self.updateIconBgColour("canvas", "canvasBgColourEntry"))
        self.icons["canvasTxColourEntry"].bindFunctionToKeypress(lambda : self.updateIconTxColour("canvas", "canvasTxColourEntry"))
    
    def initialise(self, kwargs):
        try:
            file = open("editor_data/themes/theme.txt", "r")
            theme = file.read()
            file.close()
            
            file = open("editor_data/themes/" + theme + ".txt", "r")
            content = file.read()
            file.close()
            
            content = content.split("\n")
            keys = list(self.theme.keys())
            for i in range(len(content)):
                self.loadedTheme[keys[i]] = content[i]
        except:
            self.loadedTheme = {
                "name" : "default",
                "bg" : "SystemButtonFace",
                "buttonBg" : "#e0e0e0",
                "buttonTx" : "#000000",
                "labelBg" : "SystemButtonFace",
                "labelTx" : "#000000",
                "entryBg" : "#ffffff",
                "entryTx" : "#000000",
                "optionBoxBg" : "SystemButtonFace",
                "optionBoxTx" : "#000000",
                "listBoxBg" : "#ffffff",
                "listBoxTx" : "#000000",
                "canvasBg" : "#ffffff",
                "canvasTx" : "#000000",
            }

        self.icons["bgColourEntry"].set(self.loadedTheme["bg"])
        for i in ("button", "label", "entry", "optionBox", "listBox", "canvas"):
            self.icons[i + "BgColourEntry"].set(self.loadedTheme[f"{i}Bg"])
            self.icons[i + "TxColourEntry"].set(self.loadedTheme[f"{i}Tx"])
            
        self.loadThemes()
        

    def loadThemes(self):
        themeFiles = []
        for root, dirs, files in os.walk("editor_data/themes"):
            for file in files:
                themeFiles.append(file)
        if "theme.txt" in themeFiles:
            themeFiles.remove("theme.txt")
        self.themes = []
        for i in themeFiles:
            file = open("editor_data/themes/" + i, "r")
            content = file.read()
            file.close()
            
            theme = {
                "name" : "",
                "bg" : "",
                "buttonBg" : "",
                "buttonTx" : "",
                "labelBg" : "",
                "labelTx" : "",
                "entryBg" : "",
                "entryTx" : "",
                "optionBoxBg" : "",
                "optionBoxTx" : "",
                "listBoxBg" : "",
                "listBoxTx" : "",
                "canvasBg" : "",
                "canvasTx" : "",
            }
            
            content = content.split("\n")
            keys = list(theme.keys())
            for i in range(len(content)):
                theme[keys[i]] = content[i]
            self.themes.append(theme)

        self.icons["themesListbox"].clear()
        for i in self.themes:
            self.icons["themesListbox"].append(i["name"])

    def updateIconBgColour(self, icon, icon2):
        colour = self.icons[icon2].get()
        notHex = False
        for i in colour:
            if i.lower() not in hexDigits:
                notHex = True
                break
        if not notHex:
            colour = "#" + colour
        try:
            self.icons[icon].updateBgColour(colour)
        except:
            pass
        self.getData()
    
    def updateIconTxColour(self, icon, icon2):
        colour = self.icons[icon2].get()
        notHex = False
        for i in colour:
            if i.lower() not in hexDigits:
                notHex = True
                break
        if not notHex:
            colour = "#" + colour
        try:
            self.icons[icon].updateTxColour(colour)
        except:
            pass
        self.getData()

    def updateBgColour(self):
        colour = self.icons["bgColourEntry"].get()
        notHex = False
        for i in colour:
            if i.lower() not in hexDigits:
                notHex = True
                break
        if not notHex:
            colour = "#" + colour
        try:
            self.main.changeBgColour(colour)
        except:
            pass

    def saveTheme(self):
        self.getData()
        if self.loadedTheme["name"] == "":
            return None
        contents = ""
        for i in list(self.loadedTheme.keys()):
            contents += self.loadedTheme[i] + "\n"
        file = open("editor_data/themes/" + self.loadedTheme["name"] + ".txt", "w")
        file.write(contents[:-1])
        file.close()
        self.loadThemes()

    def loadTheme(self):
        themeIndex = self.icons["themesListbox"].getIndex()
        if len(themeIndex) == 0:
            return
        themeIndex = themeIndex[0]
        self.loadedTheme = self.themes[themeIndex]
        self.icons["themeNameEntry"].set(self.loadedTheme["name"])
        keys = list(self.loadedTheme.keys())[1:]
        for i in keys:
            self.icons[i + "ColourEntry"].set(self.loadedTheme[i])

        self.applyTheme()

    def applyTheme(self):
        self.updateBgColour()
        for i in ("button", "label", "entry", "optionBox", "listBox", "canvas"):
            self.updateIconBgColour(i, i + "BgColourEntry")
            self.updateIconTxColour(i, i + "TxColourEntry")
    
    def getData(self):
        self.loadedTheme["name"] = self.icons["themeNameEntry"].get()
        keys = list(self.loadedTheme.keys())[1:]
        for i in keys:
            self.loadedTheme[i] = self.icons[i + "ColourEntry"].get()

    def useTheme(self):
        themeIndex = self.icons["themesListbox"].getIndex()
        if len(themeIndex) == 0:
            return
        themeIndex = themeIndex[0]
        theme = self.themes[themeIndex]
        file = open("editor_data/themes/theme.txt", "w")
        file.write(theme["name"])
        file.close()

    def deleteTheme(self):
        themeIndex = self.icons["themesListbox"].getIndex()
        if len(themeIndex) == 0:
            return
        themeIndex = themeIndex[0]
        theme = self.themes[themeIndex]
        if theme["name"] not in self.defaultThemeNames:
            os.remove(f"editor_data/themes/{theme['name']}.txt")
            file = open("editor_data/themes/theme.txt", "r")
            currentTheme = file.read()
            file.close()
            if theme["name"] == currentTheme:
                file = open("editor_data/themes/theme.txt", "w")
                file.write("default")
                file.close()
            self.themes.remove(theme)
            self.loadThemes()
                
                
        

        
            
