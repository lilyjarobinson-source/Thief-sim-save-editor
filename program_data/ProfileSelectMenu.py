from os import walk
from ThiefMenu import menu
class profileSelectMenu(menu):
    def __init__(self):
        super().__init__()
        self.isAffectedBySaveChange = False
        self.names = [" ", " ", " ", " "]
    
    def assignIconFunctions(self):
        self.icons["profile_0Button"].bindFunction(lambda : self.main.loadProfile("Profile_0"))
        self.icons["profile_1Button"].bindFunction(lambda : self.main.loadProfile("Profile_1"))
        self.icons["profile_2Button"].bindFunction(lambda : self.main.loadProfile("Profile_2"))
        self.icons["profile_3Button"].bindFunction(lambda : self.main.loadProfile("Profile_3"))
    
    def initialise(self, kwargs):
        self.names = [" ", " ", " ", " "]
        self.loadFiles()

        self.icons["profile_0Button"].set(self.names[0])
        self.icons["profile_1Button"].set(self.names[1])
        self.icons["profile_2Button"].set(self.names[2])
        self.icons["profile_3Button"].set(self.names[3])

    def loadFiles(self):
        profiles = []
        for root, dirs, files in walk(self.main.path):
            for i in dirs:
                if i.startswith("Profile_") and len(i) == 9:
                    profiles.append(i)

        self.names = [" ", " ", " ", " "]
        for i in range(len(profiles)):
            self.names[i] = self.loadFile(profiles[i])

    def loadFile(self, profile):
        try:
            file = open(self.main.path + "/" + profile + "/name_", "r")
            nameData = file.read()
            file.close()
            return nameData[4:-1]
        except:
            return " "
