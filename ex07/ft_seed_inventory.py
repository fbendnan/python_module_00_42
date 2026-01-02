def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:    
    if unit == "packets":
        suffix = "packets available"
    elif unit == "grams":
        suffix = " grams total"
    elif unit == "area":
        suffix = "square meters"
    else :
        suffix = "Unknown unit type"

    print(seed_type.capitalize() , " seeds: " , quantity , suffix)

ft_seed_inventory("tomato", 15, "packets")
ft_seed_inventory("carrot", 8, "grams")
ft_seed_inventory("lettuce", 12, "kg")