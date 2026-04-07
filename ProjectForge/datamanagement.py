def adduser(username,password):
    files = open("/data/users", "r")
    for line in files.split("\n"):
        if line.split(",")[0] == username:
            return False
    files = open("/data/users","a")
    files.write(username+","+password+",None,None,None","\n")


def checkuser(username,password):
    files = open("/data/users","r")
    for line in files.split("\n"):
        if line.split(",")[0] == username:
            if line.split(",")[1] == password:
                return True
    return False

def getUserPosts(username):
    pass

def getUserSettings(username):
    pass

def getUserProjects():
    pass

def changeUserPassword(username, old, newpassword):
    if not checkuser(username,old):
        return False

    return True
