player_level = 4
armor_bonus = None

# Don't touch below this line


def calculate_health(modifier):
    stain =  player_level * modifier
    return stain


def calculate_primary_stats(armor_bonus, modifier):
    return armor_bonus + modifier + player_level

def test(modifier):
    print(f"Character has {calculate_health(modifier)} max health.")
    
def jim(armor_bonus, modifier):   
    print(f"Character has {calculate_primary_stats(armor_bonus, modifier)} primary stats.")

def main():
    test(10)
    jim(3,8)

main()