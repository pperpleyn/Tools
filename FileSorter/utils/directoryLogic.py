from os import path, listdir
from pathlib import Path

TEMPLATE = {
    "name": "",
    "path": "",
    "type": "File"
}

datas = []

def get_data():
    return datas

def createData(data_path):
    if path.exists(Path(data_path)) == False:
        print("Skipping Empty Data...")
        return None

    myFile = TEMPLATE.copy()

    myFile["name"] = path.basename(Path(data_path))
    myFile["path"] = Path(data_path)

    if path.isfile(myFile["path"]):
        print(f"Created Data: {myFile['name']} is a file.", flush=False)
        myFile["type"] = "File"
    else:
        print(f"Created Data: {myFile['name']} is a folder.", flush=False)
        myFile["type"] = "Folder"

    return myFile

def createStack(*data):
    global datas

    for item in data:
        if item is None:
            print("Skipping Empty Data...")
        else:
            datas.insert(0, item)
    # else:
    #     print(datas)

def generateStack(*data):
    print("\n--- Generating Stack ---")
    global datas
    tempList = []

    for item in data[0]:
        tempList.append(createData(item))
    else:
        for item in tempList:
            createStack(item)

def generateFreshStack(*data):
    global datas
    datas.clear()
    generateStack(*data)
    return get_data()

def generateItemList(base_path):
    global datas

    if not base_path or not path.exists(base_path):
        datas.clear()
        return datas
    else:
        mainPath = Path(base_path)
        if path.isfile(mainPath):
            datas = [createData(mainPath)]
            return datas

        if path.isdir(mainPath):
            try:
                items = listdir(mainPath)
            except OSError as error:
                print(f"Cannot open {mainPath}: {error}")
                datas.clear()
                return datas
            sanitizeList = []

            for item in items:
                sanitizeList.append(Path(mainPath, item))
            generateFreshStack(sanitizeList)
            return datas


if __name__ == "__main__":
    for item in get_data():
        print(item["name"])
