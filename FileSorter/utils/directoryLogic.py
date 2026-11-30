from pathlib import Path

TEMPLATE = {
    "name": "",
    "dir_path": "",
    "isFolder": False 
}

class DIR_Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class DIR_LinkedList:
    def __init__(self):
        self.head = None

    def isHeadEmpty(self):
        if self.head:
            return False
        return True

    def length(self):
        x = 1
        if self.head.next is None:
            return x
        else:
            curr_node = self.head.next
            while curr_node != None:
                x += 1
                if curr_node.next is None:
                    return x
                curr_node = curr_node.next

    def append(self, data):
        new_node = DIR_Node(data)
        if self.isHeadEmpty():
            self.head = new_node
            return

        if self.head.next is None:
            self.head.next = new_node
        else:
            curr_node = self.head.next
            while curr_node != None:
                if curr_node.next is None:
                    curr_node.next = new_node
                    break
                curr_node = curr_node.next

        # print("Next is empty, inserting:", data)
                
    def showList(self):
        curr_node = self.head
        x = 1
        while curr_node != None:
            print(f"[ {x}. {curr_node.data} ]", end=" -> ")
            if curr_node.next is None:
                print("[ None ]")
                break
            # else:
            #     print(curr_node.next.data)
            curr_node = curr_node.next
            x += 1 

if __name__ == '__main__':
    sampleDIR = DIR_LinkedList()
    item1 = TEMPLATE.copy()
    item1["name"], item1["dir_path"], item1["isFolder"] = "Apple", "/", "True"
    sampleDIR.append(item1)
    sampleDIR.append("Orange")
    sampleDIR.append("Banana")
    sampleDIR.append("Apple")
    sampleDIR.showList()
    print(sampleDIR.length())