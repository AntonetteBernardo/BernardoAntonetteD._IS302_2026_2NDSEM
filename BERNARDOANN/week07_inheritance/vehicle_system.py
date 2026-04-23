class Vehicle_adb:
    def __init__(self_adb, brand_adb, model_adb):
        self_adb.brand_adb = brand_adb
        self_adb.model_adb = model_adb


class Car_adb(Vehicle_adb):
    def __init__(self_adb, brand_adb, model_adb, year_adb):
        super().__init__(brand_adb, model_adb)
        self_adb.year_adb = year_adb

    def display_car_adb(self_adb):
        print(self_adb.brand_adb, self_adb.model_adb, self_adb.year_adb)


car1_adb = Car_adb("Toyota", "Corolla", 2022)
car1_adb.display_car_adb()