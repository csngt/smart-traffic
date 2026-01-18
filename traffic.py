def get_traffic_instruction(current_signal, is_emergency):
    # Normalize the input so "red" or "RED" both work
    signal = current_signal.upper()

    if is_emergency:
        return "IMMEDIATE GREEN"

    if signal == "RED":
        return "STOP"
    elif signal == "YELLOW":
        return "PREPARE TO STOP"
    elif signal == "GREEN":
        return "GO"
    else:
        return "INVALID SIGNAL"


if __name__ == "__main__":
    print("--- Smart Traffic Light Controller ---")
    
    # 1. Get the light color from the user
    user_signal = input("Enter current signal (RED, YELLOW, GREEN): ")
    
    # 2. Get the emergency status
    emergency_input = input("Is an emergency vehicle approaching? (yes/no): ").lower()
    user_is_emergency = emergency_input in ['yes', 'y', 'true']

    # 3. Process the logic
    result = get_traffic_instruction(user_signal, user_is_emergency)

    # 4. Show the output
    print("-" * 30)
    print(f"CONTROL SYSTEM OUTPUT: {result}")
    print("-" * 30)