from typing import TypedDict, NotRequired

class House(TypedDict):
    floor: int
    year: NotRequired[int]
    author: NotRequired[str]
    apartments: int
    entrances: int
    city: str
    region: str
    MC: NotRequired[str]

hata: House = {
    "floor": 3,
    "year": 2014,
    "apartments": 350,
    "entrances": 10,
    "region": "Rostovskaya Obl.",
    "city": "Tagangrog",

}

print(hata)