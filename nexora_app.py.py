import os

def show_branding():
    print("\n" + "=" * 50)
    print("      _   _  _______  _____  ____    _       ")
    print("     | \ | || ____\ \/ / _ \|  _ \  / \      ")
    print("     |  \| ||  _|  \  / | | | |_) |/ _ \     ")
    print("     | |\  || |___ /  \| |_| |  _ < / ___ \   ")
    print("     |_| \_||_____/_/\_\\___/|_| \_/_/   \_\  ")
    print("\n         MAKING TODAY READY FOR TOMORROW    ")
    print("=" * 50)

def save_visit(name, crop):
    with open("village_log.txt", "a") as file:
        file.write(f"Name: {name}, Crop: {crop}\n")

def start_advisor():
    while True:
        show_branding()
        print("\n [SYSTEM] NEXORA VILLAGE GATEWAY ACTIVE")
        
        name = input(" >> Enter Farmer Name (or 'exit'): ").strip()
        if name.lower() == 'exit': break
        
        crop = input(" >> Crop (Cotton/Chilli/Rice): ").strip().lower()
        problem = input(" >> Issue (Pest/Water/Soil): ").strip().lower()

        print("\n" + "•"*50)
        print(f" NEXORA INTELLIGENCE REPORT FOR: {name.upper()}")
        print("•"*50)

        # THE LOGIC ENGINE
        if crop == "rice" or crop == "paddy":
            if problem.startswith("pest"):
                print(" [ACTION] Use light traps for Stem Borer.")
            else:
                print(" [ACTION] Keep water at 2-5cm.")
        
        elif "chilli" in crop:
            if problem.startswith("pest"):
                print(" [ACTION] Spray Neem Oil for Leaf Curl.")
            else:
                print(" [ACTION] Clear ridges for drainage.")

        elif crop == "cotton":
            if problem.startswith("pest"):
                print(" [ACTION] Install Pheromone traps for Bollworm.")
            else:
                print(" [ACTION] Deep soil cultivation recommended.")

        # SAVE THE VISIT
        save_visit(name, crop)
        
        print("\n" + "=" * 50)
        input("\n [PRESS ENTER FOR NEXT VISITOR]")
        os.system('cls' if os.name == 'nt' else 'clear') # Clears the screen for a fresh look!

start_advisor()