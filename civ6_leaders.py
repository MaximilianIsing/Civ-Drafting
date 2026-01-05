"""
Civilization 6 Leaders List
Complete list of all 75 leaders available in Civilization VI
"""

import json
import random
import os

# Load leaders from JSON file
def load_leaders():
    """Load leaders from the JSON file"""
    json_path = os.path.join(os.path.dirname(__file__), 'leaders.json')
    with open(json_path, 'r', encoding='utf-8') as f:
        return json.load(f)

# List of all 75 Civilization 6 leaders with their civilizations
civ6_leaders = load_leaders()

# Function to display all leaders
def display_all_leaders():
    """Print all Civilization 6 leaders"""
    print("All 75 Civilization 6 Leaders:")
    print("=" * 40)
    for i, leader in enumerate(civ6_leaders, 1):
        print(f"{i:2d}. {leader}")

# Function to get leader count
def get_leader_count():
    """Return the total number of leaders"""
    return len(civ6_leaders)

# Function to search for leaders by civilization
def find_leaders_by_civilization(civilization):
    """Find all leaders for a specific civilization"""
    matching_leaders = [leader for leader in civ6_leaders if civilization.lower() in leader.lower()]
    return matching_leaders

def pick_random_leaders_for_players(num_players=2, leaders_per_player=8):
    """Randomly pick leaders for n players
    
    Args:
        num_players (int): Number of players (default: 2)
        leaders_per_player (int): Number of leaders per player (default: 8)
    
    Returns:
        list: List of lists, each containing leaders for one player
    """
    # Create a copy of the leaders list to avoid modifying the original
    available_leaders = civ6_leaders.copy()
    
    # Shuffle the list randomly
    random.shuffle(available_leaders)
    
    # Calculate total leaders needed
    total_leaders_needed = num_players * leaders_per_player
    
    # Check if we have enough leaders
    if total_leaders_needed > len(available_leaders):
        raise ValueError(f"Not enough leaders! Need {total_leaders_needed} but only have {len(available_leaders)}")
    
    # Distribute leaders among players
    players_leaders = []
    for i in range(num_players):
        start_idx = i * leaders_per_player
        end_idx = start_idx + leaders_per_player
        players_leaders.append(available_leaders[start_idx:end_idx])
    
    return players_leaders

def display_player_leaders(num_players=2, leaders_per_player=12):
    """Display randomly selected leaders for n players
    
    Args:
        num_players (int): Number of players (default: 2)
        leaders_per_player (int): Number of leaders per player (default: 8)
    
    Returns:
        list: List of lists, each containing leaders for one player
    """
    players_leaders = pick_random_leaders_for_players(num_players, leaders_per_player)
    
    print(f"Randomly Selected Leaders ({num_players} players, {leaders_per_player} leaders each):")
    print("=" * 60)
    
    for player_num, player_leaders in enumerate(players_leaders, 1):
        print(f"\nPlayer {player_num} Leaders:")
        for i, leader in enumerate(player_leaders, 1):
            print(f"  {i}. {leader}")
    
    return players_leaders

def get_leaders_for_game(num_players, leaders_per_player=8):
    """Simple function to get leaders for a game
    
    Args:
        num_players (int): Number of players
        leaders_per_player (int): Number of leaders per player (default: 8)
    
    Returns:
        dict: Dictionary with player numbers as keys and leader lists as values
    """
    players_leaders = pick_random_leaders_for_players(num_players, leaders_per_player)
    return {f"Player {i+1}": leaders for i, leaders in enumerate(players_leaders)}

# Example usage
if __name__ == "__main__":
    print(f"Total number of Civilization 6 leaders: {get_leader_count()}")
    players_leaders = display_player_leaders(num_players=2)
    