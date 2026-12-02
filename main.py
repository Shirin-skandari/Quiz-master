def show_menu():
    print("\n" + "=" * 35) 
    print("1. Strat Quiz")
    print("2. Exit")
    print("=" * 35)
    
def start_quiz():
    player_name = input("\nEnter your name: ").strip()
    
    if not player_name:
        print("Name cannot be empty!")
        return
    
    print(f"\n Welcome, {player_name}!")
    print("Get ready for the quiz!")
    
def main():
    print("Welcome to Quiz Master!")
    
    while True:
        show_menu()
        
        choice = input("Choose an option (1-2): ").strip()
        
        if choice == "1":
            start_quiz()
        elif choice == "2":
            print("\nThanks for playing Quiz Master!")
            print("Goodbye!")
            break
        else:
            print("\nInvaild choice! Please enter 1 or 2.")
            
if __name__ == "__main__":
    main()
    