"""
Part 3: Dynamic Queries with User Input
=======================================
Difficulty: Intermediate

Learn:
- Using input() to make dynamic API requests
- Building URLs with f-strings
- Query parameters in URLs
"""

import requests

def get_user_info():
    """Fetch user info based on user input."""
    print("=== User Information Lookup ===\n")

    user_id = input("Enter user ID (1-10): ")

    # Validate numeric input
    if not user_id.isdigit():
        print("Invalid input! Please enter a number only.")
        return

    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        print(f"\n--- User #{user_id} Info ---")
        print(f"Name: {data['name']}")
        print(f"Email: {data['email']}")
        print(f"Phone: {data['phone']}")
        print(f"Website: {data['website']}")
    else:
        print(f"\nUser with ID {user_id} not found!")


def search_comments():
    """Search posts by user ID."""
    print("\n=== comment Search ===\n")

    post_id = input("Enter post ID to see their comments : ")

    # Using query parameters
    url = "https://jsonplaceholder.typicode.com/comments"
    params = {"userId": user_id}

    response = requests.get(url, params=params)
    posts = response.json()

    if posts:
        print(f"\n--- Posts by User #{user_id} ---")
        for i, post in enumerate(posts, 1):
            print(f"{i}. {post['title']}")
    else:
        print("No posts found for this user.")

def search_posts() :
    """Search posts by user ID."""
    print("\n=== Post Search ===\n")


    user_id = input("Enter user ID to see their posts (1-10): ")

    # Using query parameters
    url = "https://jsonplaceholder.typicode.com/posts"
    params = {"userId": user_id}

    response = requests.get(url, params=params)
    posts = response.json()

    if posts:
        print(f"\n--- Posts by User #{user_id} ---")
        for i, post in enumerate(posts, 1):
            print(f"{i}. {post['title']}")
    else:
        print("No posts found for this user.")

def get_city_data():
    """ Fetch lan and log of given city """
    print("\n===Given City Longitude and Lat")

    city = input("Enter city name : ")
     # Using query parameters
    city_url = "https://api.open-meteo.com"
    params = {"city": city}

    response = requests.get(city_url, params=params)
    posts = response.json()


def get_crypto_price():
    """Fetch cryptocurrency price based on user input."""
    print("\n=== Cryptocurrency Price Checker ===\n")

    print("Available coins: btc-bitcoin, eth-ethereum, doge-dogecoin")
    coin_id = input("Enter coin ID (e.g., btc-bitcoin): ").lower().strip()

    url = f"https://api.coinpaprika.com/v1/tickers/{coin_id}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        price_usd = data['quotes']['USD']['price']
        change_24h = data['quotes']['USD']['percent_change_24h']

        print(f"\n--- {data['name']} ({data['symbol']}) ---")
        print(f"Price: ${price_usd:,.2f}")
        print(f"24h Change: {change_24h:+.2f}%")
    else:
        print(f"\nCoin '{coin_id}' not found!")
        print("Try: btc-bitcoin, eth-ethereum, doge-dogecoin")

def get_city_weather():
    print("\n=== Weather Finder ===")

    city = input("Enter city name: ")

    # Step 1: Get Latitude & Longitude
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {"name": city}

    response = requests.get(geo_url, params=params)

    if response.status_code != 200:
        print("Failed to fetch city data")
        return

    data = response.json()

    if "results" not in data or len(data["results"]) == 0:
        print("City not found! Try another name.")
        return

    lat = data["results"][0]["latitude"]
    lon = data["results"][0]["longitude"]
    city_name = data["results"][0]["name"]

    print(f"\nCity Found: {city_name}")
    print(f"Latitude: {lat}, Longitude: {lon}")

    # Step 2: Fetch Weather
    weather_url = "https://api.open-meteo.com/v1/forecast"
    weather_params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": True
    }

    import requests

def search_todos_by_status():
    print("\n=== Search Todos by Completion Status ===")

    status_input = input("Enter status (true / false): ").lower().strip()

    # Validate user input
    if status_input not in ["true", "false"]:
        print("Invalid input! Please enter 'true' or 'false'")
        return

    url = "https://jsonplaceholder.typicode.com/todos"
    params = {"completed": status_input}

    response = requests.get(url, params=params)

    todos = response.json()
 
    if not todos:
        print("No todos found!")
        return

    print(f"\nFound {len(todos)} todos:\n")
    for todo in todos[:10]:   # showing first 10 to keep output readable
        print(f"ID: {todo['id']}  |  Title: {todo['title']}  |  Completed: {todo['completed']}")









def main():
    """Main menu for the program."""
    print("=" * 40)
    print("  Dynamic API Query Demo")
    print("=" * 40)

    while True:
        print("\nChoose an option:")
        print("1. Look up user info")
        print("2. Search posts by user")
        print("3. Check crypto price")
        print("4. Check lat & log")
        print("5. search status by todos ")
        print("6. Exit")

        choice = input("\nEnter choice (1-4): ")

        if choice == "1":
            get_user_info()
        elif choice == "2":
            search_posts()
        elif choice == "3":
            get_crypto_price()
        elif choice == "4":
            get_city_weather()
        elif choice == "5":
            search_todos_by_status()
        elif choice == "6":
            print("\nGoodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()


# --- EXERCISES ---
#
# Exercise 1: Add a function to fetch weather for a city
#             Use Open-Meteo API (no key required):
#             https://api.open-meteo.com/v1/forecast?latitude=28.61&longitude=77.23&current_weather=true
#             Challenge: Let user input city name (you'll need to find lat/long)
#
# Exercise 2: Add a function to search todos by completion status
#             URL: https://jsonplaceholder.typicode.com/todos
#             Params: completed=true or completed=false
#
# Exercise 3: Add input validation (check if user_id is a number)
