import random
import string
import requests
from faker import Faker

# Initialize Faker with German locale
fake = Faker('de_DE')

# Extended German names database
GERMAN_FIRST_NAMES_MALE = [
    "Alexander", "Andreas", "Bernd", "Christian", "Daniel", "David", "Dennis", "Dirk", 
    "Frank", "Hans", "Jens", "Jörg", "Klaus", "Lars", "Markus", "Martin", "Michael", 
    "Oliver", "Patrick", "Peter", "Ralf", "Sebastian", "Stefan", "Thomas", "Thorsten",
    "Uwe", "Werner", "Wolfgang", "Matthias", "Florian", "Jan", "Marco", "Tobias",
    "Benjamin", "Felix", "Lukas", "Maximilian", "Niklas", "Tim", "Jonas", "Leon"
]

GERMAN_FIRST_NAMES_FEMALE = [
    "Andrea", "Angela", "Anna", "Birgit", "Brigitte", "Claudia", "Doris", "Elisabeth",
    "Eva", "Gabi", "Heike", "Ingrid", "Julia", "Karin", "Katrin", "Manuela", "Maria",
    "Martina", "Monika", "Nicole", "Petra", "Sabine", "Sandra", "Silke", "Susanne",
    "Ute", "Ursula", "Christina", "Daniela", "Jennifer", "Jessica", "Laura", "Lisa",
    "Michelle", "Nadine", "Sarah", "Stefanie", "Vanessa", "Melanie", "Katharina"
]

GERMAN_LAST_NAMES = [
    "Müller", "Schmidt", "Schneider", "Fischer", "Weber", "Meyer", "Wagner", "Becker",
    "Schulz", "Hoffmann", "Schäfer", "Koch", "Bauer", "Richter", "Klein", "Wolf",
    "Schröder", "Neumann", "Schwarz", "Zimmermann", "Braun", "Krüger", "Hofmann",
    "Hartmann", "Lange", "Schmitt", "Werner", "Schmitz", "Krause", "Meier", "Lehmann",
    "Schmid", "Schulze", "Maier", "Köhler", "Herrmann", "König", "Walter", "Mayer",
    "Huber", "Kaiser", "Fuchs", "Peters", "Lang", "Scholz", "Möller", "Weiß", "Jung"
]

GERMAN_STREETS = [
    "Hauptstraße", "Bahnhofstraße", "Kirchstraße", "Dorfstraße", "Schulstraße",
    "Gartenstraße", "Bergstraße", "Waldstraße", "Lindenstraße", "Rosenstraße",
    "Neue Straße", "Mühlenstraße", "Friedhofstraße", "Ringstraße", "Poststraße",
    "Marktstraße", "Berliner Straße", "Hamburger Straße", "Münchener Straße",
    "Am Markt", "Am Bahnhof", "Am Park", "Mozartstraße", "Beethovenstraße",
    "Goethestraße", "Schillerstraße", "Kantstraße", "Wilhelmstraße", "Kaiserstraße",
    "Bismarckstraße", "Hindenburgstraße", "Friedrichstraße", "Alexanderplatz",
    "Unter den Linden", "Kurfürstendamm", "Potsdamer Straße", "Leipziger Straße"
]

GERMAN_CITIES = [
    "Berlin", "Hamburg", "München", "Köln", "Frankfurt am Main", "Stuttgart",
    "Düsseldorf", "Dortmund", "Essen", "Leipzig", "Bremen", "Dresden", "Hannover",
    "Nürnberg", "Duisburg", "Bochum", "Wuppertal", "Bielefeld", "Bonn", "Münster",
    "Karlsruhe", "Mannheim", "Augsburg", "Wiesbaden", "Gelsenkirchen", "Mönchengladbach",
    "Braunschweig", "Chemnitz", "Kiel", "Aachen", "Halle", "Magdeburg", "Freiburg",
    "Krefeld", "Lübeck", "Oberhausen", "Erfurt", "Mainz", "Rostock", "Kassel"
]

GERMAN_BUSINESS_NAMES = [
    "Bäckerei Schmidt", "Café Müller", "Restaurant Zur Post", "Gasthaus Adler",
    "Hotel Deutscher Hof", "Apotheke am Markt", "Buchhandlung Weber", "Friseur Schneider",
    "Autowerkstatt Fischer", "Blumen Wagner", "Metzgerei Becker", "Supermarkt König",
    "Pizzeria Roma", "China Restaurant Peking", "Döner Imbiss", "Eiscafe Venezia",
    "Tankstelle Aral", "Sparkasse", "Volksbank", "Deutsche Post", "Telekom Shop",
    "Media Markt", "Saturn", "Rewe", "Edeka", "Aldi", "Lidl", "Penny", "Netto"
]

def generate_german_name():
    """Generate a realistic German name"""
    gender = random.choice(['male', 'female'])
    if gender == 'male':
        first_name = random.choice(GERMAN_FIRST_NAMES_MALE)
    else:
        first_name = random.choice(GERMAN_FIRST_NAMES_FEMALE)
    
    last_name = random.choice(GERMAN_LAST_NAMES)
    return f"{first_name} {last_name}"

def generate_strong_password(name):
    """Generate strong password based on name with only @ as special character"""
    # Extract first name and capitalize first letter
    first_name = name.split()[0].lower().capitalize()
    
    # Generate random numbers (2-3 digits)
    numbers = ''.join(random.choices(string.digits, k=random.randint(2, 3)))
    
    # Use only @ as special character
    special_char = '@'
    
    # Add uppercase letter
    uppercase_char = random.choice(string.ascii_uppercase)
    
    # Combine elements to create strong password
    return f"{first_name}{numbers}{special_char}{uppercase_char}"

def fetch_german_iban():
    """Fetch German IBAN from randomiban.com API"""
    try:
        response = requests.get("https://randomiban.com/germany?format=json", timeout=5)
        if response.status_code == 200:
            iban = response.json().get('iban', '')
            if iban:
                return iban
    except Exception:
        pass
    
    # Fallback: Generate realistic German IBAN format
    bank_code = ''.join(random.choices(string.digits, k=8))
    account_number = ''.join(random.choices(string.digits, k=10))
    return f"DE{random.randint(10, 99)} {bank_code[:4]} {bank_code[4:]} {account_number[:4]} {account_number[4:8]} {account_number[8:]}"

def generate_german_address():
    """Generate fake German address in specific format: Street Number, City, Business Name, City, Postcode, Phone"""
    street = random.choice(GERMAN_STREETS)
    house_number = random.randint(1, 150)
    city = random.choice(GERMAN_CITIES)
    business = random.choice(GERMAN_BUSINESS_NAMES)
    postcode = random.randint(10000, 99999)
    
    # Generate German phone number format
    area_codes = ['030', '040', '089', '0221', '069', '0711', '0211', '0231', '0201', '0341']
    area_code = random.choice(area_codes)
    phone_number = f"+49 {area_code} {random.randint(100000, 9999999)}"
    
    return f"{street} {house_number}, {city}, {business}, {city}, {postcode:05d}, {phone_number}"

def generate_german_phone():
    """Generate German phone number"""
    area_codes = ['030', '040', '089', '0221', '069', '0711', '0211', '0231', '0201', '0341']
    area_code = random.choice(area_codes)
    number = random.randint(1000000, 99999999)
    return f"+49 {area_code} {number}"

# Test the generators
if __name__ == "__main__":
    name = generate_german_name()
    print(f"Name: {name}")
    print(f"Password: {generate_strong_password(name)}")
    print(f"IBAN: {fetch_german_iban()}")
    print(f"Address: {generate_german_address()}")
