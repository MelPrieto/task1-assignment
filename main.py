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
            
#----------------------------------------------
# 5. SELECT A ZONE
#----------------------------------------------

def select_zone(message):
    
    zones = list(zone_levels.keys())
    
    while True:
        
        print(f"\n{message}")
        
        for number, zone in enumerate(zones, start=1):
            print(f"{number}. {zone}")
            
        choice = input("Selec a zone (1-3): ").strip()
            
        if choice.isdigit() and 1 <= int(choice) <= len(zones):
                
                selected_zone = zones[int(choice) - 1]
                
                return selected_zone
            
        else:
            print("Invalid selection. Please choose 1, 2, or 3")
            
            
#-------------------------------------------------------------
# 6. CALCULATE ZONES TRAVELLED
#-------------------------------------------------------------

def calculate_zone(start_zone, destination_zone):
    
    start_level = zone_levels[start_zone]
    destination_level = zone_levels[destination_zone]
    
    zones_travelled = abs(destination_level - start_level) + 1
    
    return zones_travelled
            
# TEMPORARY TEST 
#print(calculate_zone("Central", "Downtown"))
#print(calculate_zone("Downtown", "Central"))
#print(calculate_zone("Midtown", "Midtown"))
            

#----------------------------------------------------------------------------
# 7. REGISTER PASSENGER
#----------------------------------------------------------------------------

def get_passengers():
    
    passengers = {}
    
    for category in fares:
        while True:
            try:
                quantity = int(input(f"Enter the number of {category} passengers: "))
            
            
                if quantity >= 0:
                    passengers[category] = quantity
                    break
            
                else:
                    print("Please enter a positive number or zero")
                
            except ValueError:
                print("Invelid input. Please enter a whole number.")
            
    return passengers

#-----------------------------------------------------------------------------
# 8. CALCULATE FARES
#-----------------------------------------------------------------------------

def calculate_fares(passengers, zones_travelled):
    
    category_totals = {}
    total_cost = 0
    
    for category, quantity in passengers.item():
        
        fare = fares[category]
        
        category_cost = fare * zones_travelled * quantity
        
        category_totals[category] = category_cost
        
        total_cost += category_cost
    
    return category_totals, total_cost


#----------------------------------------------------------------
# 9. PROCESS PAYMENT
#----------------------------------------------------------------

def process_payment(total_cost):
    
    while True:
        try: 
            amount_reveiced = int(input("Enter the amomunt received (in cents): "))
            
            if amount_reveiced <= 0:
                print("Please enter an amount greater than zero.")
                
            elif amount_reveiced >= total_cost:
                change = amount_reveiced - total_cost
                return amount_reveiced, change      
            
            else:
                print("Insufficient payment. Please enter a higher amount.")
        
        except ValueError:
            print("Invalid input. Please enter a who number.")
            

#------------------------------------------------------------------------------------------
# 10. PRINT RECEIPT
#------------------------------------------------------------------------------------------

def print_receipt(start_zone, destination_zone, zones_travelled, passengers, category_totals, total_cost, amount_received, change):
    
    current_time = datetime.now()
    
    print("\n==========================================================================================")
    print("                    CENTRALA UNDERGROUND")
    print("============================================================================================")
    
    
    print(f"Date: {current_time.strftime('%Y-%m-%d')}")
    print(f"Time: {current_time.strftime('%H:%M:%S')}")
    
    print("-------------------------------------------")
    print(f"Origin: {start_zone}")
    print(f"Destination: {destination_zone}")
    print(f"Zones travelled: {zones_travelled}")
    print("-------------------------------------------")
    
    print("\nPASSENGER DETAILS")
    print("----------------------------------")
    
    for category, quantity in passengers.items():
        
        category_cost = category_totals[category]
        
        print(f"{category}: {quantity}")
        print(f"Fare total: {category_cost} cents")