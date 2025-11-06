import re

from pydantic import BaseModel
from backend.src.auto_ria.types.api import AutoData


TEST_AUTO_DATA = [AutoData.model_validate({
        "fuelNameEng": "dizel",
        "isSold": False,
        "withVideo": False,
        "driveName": "Повний",
        "generationName": "I покоління (FL)",
        "categoryNameEng": "legkovie",
        "categoryId": 1,
        "fuelName": "Дизель, 3 л.",
        "year": 2013,
        "modificationId": 233066,
        "custom": 0,
        "gearboxName": "Автомат",
        "subCategoryNameEng": "vnedorozhnik-krossover",
        "version": "",
        "fromArchive": False,
        "gearBoxId": 2,
        "raceInt": 237,
        "statusId": 0,
        "vat": False,
        "modificationName": "3.0D AT (256 к.с.)",
        "race": "237 тис. км",
        "equipmentId": 255243,
        "generationId": 1298,
        "bodyId": 5,
        "active": True,
        "description": "Продам Сімейний автомобіль LAND ROVER RANGE ROVER SPORT 2013 рік випуску. \nАвто використовувалось як машина вихідного дня, зберігалась в теплі, в добрі на підземному паркінгу весь срок експлуатації. Пневмопідвіска. Куплена першим власником у дилера в Києві. Фактично два власника. Обслуговування тільки у офіціалів. 237 тис.км. рідного пробігу. 2 комплекта резини, 2 комплекта ключів . Жодних нарікань по технічній частині, автомобіль працює як годинник. ",
        "driveId": 1,
        "equipmentName": "Autobiography",
        "mainCurrency": "USD",
        "withVideoMessages": False,
        "autoId": 39117831,
        "fuelId": 2,
        "onModeration": False
    }), AutoData.model_validate({
                          "fuelNameEng": "dizel",
                          "isSold": False,
                          "withVideo": False,
                          "driveName": "Повний",
                          "generationName": "F16",
                          "categoryNameEng": "legkovie",
                          "categoryId": 1,
                          "fuelName": "Дизель, 2.99 л.",
                          "year": 2014,
                          "modificationId": 122430,
                          "custom": 0,
                          "gearboxName": "Автомат",
                          "subCategoryNameEng": "vnedorozhnik-krossover",
                          "version": "",
                          "fromArchive": False,
                          "gearBoxId": 2,
                          "raceInt": 253,
                          "statusId": 0,
                          "vat": False,
                          "modificationName": "30d Steptronic (258 к.с.) xDrive",
                          "race": "253 тис. км",
                          "equipmentId": 204674,
                          "generationId": 433,
                          "bodyId": 5,
                          "active": True,
                          "description": "Ціну 22-27 не пропонувати !! Взагалі\n",
                          "driveId": 1,
                          "equipmentName": "M Package",
                          "mainCurrency": "USD",
                          "withVideoMessages": False,
                          "autoId": 39101870,
                          "fuelId": 2,
                          "onModeration": False
                      }),
                        AutoData.model_validate({
                          "active": True,
                          "autoId": 39126990,
                          "bodyId": 5,
                          "categoryId": 1,
                          "categoryNameEng": "legkovie",
                          "custom": 0,
                          "description": "Авто приїхало з Німеччини!!! Оригінальний пробіг, присутні всі відмітки в сервісній! Дуже збережений стан! Багата комплектація що включає в себе: підігрів керма та сидінь, мультикермо, безключовиц доступ, клімат контроль, паркроніки, дистронік, камера заднього огляду, тримання в полосі, датчики тиску в шинах і багато іншого… ! Максимальна потужність 64 кВт. ",
                          "driveId": 2,
                          "driveName": "Передній",
                          "equipmentId": 239098,
                          "equipmentName": "Premium",
                          "fromArchive": False,
                          "fuelId": 6,
                          "fuelName": "Електро",
                          "fuelNameEng": "elektro",
                          "gearboxName": "Не вказано",
                          "generationId": 9182,
                          "generationName": "I покоління (FL)",
                          "isSold": False,
                          "mainCurrency": "USD",
                          "modificationId": 152716,
                          "modificationName": "64 kW (204 к.с.)",
                          "onModeration": False,
                          "race": "49 тис. км",
                          "raceInt": 49,
                          "statusId": 0,
                          "subCategoryNameEng": "vnedorozhnik-krossover",
                          "vat": False,
                          "version": "",
                          "withVideo": False,
                          "withVideoMessages": False,
                          "year": 2021
                      }),
    AutoData.model_validate({
        "active": True,
        "autoId": 38175271,
        "bodyId": 5,
        "categoryId": 1,
        "categoryNameEng": "legkovie",
        "custom": 0,
        "description": "Автомобіль з Італії, цілий, обслужений. Є карбоно-кераміка, музика Bang Olufsen 3D, камери 360, панорама, стеля алькантара/зоряне небо, проекція, масаж/вентиляція сидінь, підрулююча задня вісь, дотяжки, задні монітори. Передня частина в бронеплівці, нанесена нанокерамика, доопрацьовано вихлоп, шумо та віброізоляція дверей, охоронна система з контролем з додатку.\n",
        "driveId": 1,
        "driveName": "Повний",
        "equipmentId": None,
        "fromArchive": False,
        "fuelId": 1,
        "fuelName": "Бензин, 4 л.",
        "fuelNameEng": "benzin",
        "gearBoxId": 2,
        "gearboxName": "Автомат",
        "generationId": None,
        "isSold": False,
        "mainCurrency": "USD",
        "modificationId": None,
        "onModeration": False,
        "race": "56 тис. км",
        "raceInt": 56,
        "statusId": 0,
        "subCategoryNameEng": "vnedorozhnik-krossover",
        "vat": False,
        "version": "",
        "withVideo": False,
        "withVideoMessages": False,
        "year": 2019
    })
            ]

class EngineCarInfo(BaseModel):
    hp: int
    fuel: str
    capacity: str = None


def parse_modification_data() -> EngineCarInfo:
    for rec in TEST_AUTO_DATA:
        engine_type = re.match(r"^(\w+)", rec.fuelName)
        horse_power = re.match(r"(\d+) л", rec.fuelName)
        print("ENGINE TYPE: ", engine_type)
        print("Horse power: ", horse_power)

if __name__ == "__main__":
    parse_modification_data()
