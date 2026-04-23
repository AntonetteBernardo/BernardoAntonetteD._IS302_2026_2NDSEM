class Person_adb:
    def __init__(self_adb, name_adb, age_adb):
        self_adb.name_adb = name_adb
        self_adb.age_adb = age_adb
    
    def display_info_adb(self_adb):
        print("Name:", self_adb.name_adb)
        print("Age:", self_adb.age_adb)

p1_adb = Person_adb("Juan", 20)
p1_adb.display_info_adb()
