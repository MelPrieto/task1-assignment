"""
CENTRALA MERO TICKETING SYSTEM
ATHE Level 4 - Unit 2 Programming and Scripting
"""

from datetime import datetime

#----------------------------
# 1. STATIONS AND ZONES
#----------------------------

stations_by_zone = {
    "Central": [
        "Bylyn",
        "Frestin",
        "Jaund",
        "Lomil",
        "Ninia",
        "Rede",
        "Soth",
        "Tallan",
        "Yaen"
    ],
    
    "Midtown": [
        "Agralle",
        "Docia",
        "Garion",
        "Obolyn",
        "Oloadus",
        "Quthiel",
        "Ralith",
        "Riclya",
        "Riladia",
        "Stonyam",
        "Sylas",
        "Wicyt"
    ],
    
    "Downtown": [
        "Adohad",
        "Brunad",
        "Ederif",
        "Elyot",
        "Erean",
        "Holmer",
        "Keivia",
        "Marend",
        "Perinad",
        "Pryn",
        "Ruril",
        "Ryall",
        "Vertwall",
        "Zord"
    ]
}

#----------------------------------------
# 2. ZONE LEVELS
#----------------------------------------

zone_levels = {
    "Central": 1,
    "Midtown": 2,
    "Downtown": 3
}


#------------------------------------------
# 3. TICKET FARES
#------------------------------------------

fares = {
    "Adult": 2105,
    "Child": 1410,
    "Senior": 1025,
    "Student": 1750 
}

#-----------------------------------------
# 4. DISPLAY STATIONS
#-----------------------------------------

def display_stations():
    
    print("\n===================")
    print("CENTRALA UNDERGROUND")
    print("=====================")
    
    for zone, station in stations_by_zone.items():
        
        print(f"\n{zone.upper()} ZONE")
        
        print("-" * 30)
        
        for station in sorted(station):
            print(station)