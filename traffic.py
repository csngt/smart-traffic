def get_traffic_instruction(current_signal, is_emergency_vehicle_approaching):
    signal = current_signal.upper()

    # 1. (Highest Priority)
    if is_emergency_vehicle_approaching:
        return "IMMEDIATE GREEN"

    # 2. Standard Traffic Logic
    if signal == "RED":
        return "STOP"
    elif signal == "YELLOW":
        return "PREPARE TO STOP"
    elif signal == "GREEN":
        return "GO"
    else:
        # 3. Safety fallback for unexpected inputs
        return "INVALID SIGNAL"

# --- Testing the Logic ---
print(f"Test 1 (Normal Red): {get_traffic_instruction('RED', False)}")
print(f"Test 2 (Emergency!): {get_traffic_instruction('RED', True)}")
print(f"Test 3 (Invalid):    {get_traffic_instruction('PURPLE', False)}")