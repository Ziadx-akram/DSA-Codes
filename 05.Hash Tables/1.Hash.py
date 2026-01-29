class HashTable:
    def __init__(self,size = 7):
        self.data_map = [None]*7
    def __hash(self,key):
        myHash = 0
        for letter in key:
            myHash = (myHash + ord(letter)*23) % 7
        return myHash
    def print_table(self):
        for i , val in enumerate(self.data_map):
            print(f"{i} : {val}")
    def set_item(self,key,value):
        index = self.__hash(key)
        if self.data_map[index] == None:
            self.data_map[index] = []
        self.data_map[index].append([key,value])
    def get_item(self,key):
        index = self.__hash(key)
        if self.data_map[index] is not None:
            for i in range(len(self.data_map[index])):
                if self.data_map[index][i][0] == key: #Check key
                    return self.data_map[index][i][1] #Return Value
        return None
    def keys(self):
        all_keys = []
        for i in range(len(self.data_map)):
            if self.data_map[i] is not None:
                for j in range(len(self.data_map[i])):
                    all_keys.append(self.data_map[i][j][0])
        return all_keys
            
myHashTable = HashTable()
myHashTable.set_item('bolts',1400)
myHashTable.set_item('washers',50)
myHashTable.set_item('lumber',70)
myHashTable.print_table()
print('================================')
print(myHashTable.get_item('bolts'))
print(myHashTable.get_item('washers'))
print(myHashTable.get_item('lumber'))
print(myHashTable.get_item('ziad'))
print(myHashTable.keys())