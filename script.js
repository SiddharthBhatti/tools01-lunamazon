// German names database
const GERMAN_FIRST_NAMES_MALE = [
    "Alexander", "Andreas", "Bernd", "Christian", "Daniel", "David", "Dennis", "Dirk", 
    "Frank", "Hans", "Jens", "Jörg", "Klaus", "Lars", "Markus", "Martin", "Michael", 
    "Oliver", "Patrick", "Peter", "Ralf", "Sebastian", "Stefan", "Thomas", "Thorsten",
    "Uwe", "Werner", "Wolfgang", "Matthias", "Florian", "Jan", "Marco", "Tobias",
    "Benjamin", "Felix", "Lukas", "Maximilian", "Niklas", "Tim", "Jonas", "Leon"
];

const GERMAN_FIRST_NAMES_FEMALE = [
    "Andrea", "Angela", "Anna", "Birgit", "Brigitte", "Claudia", "Doris", "Elisabeth",
    "Eva", "Gabi", "Heike", "Ingrid", "Julia", "Karin", "Katrin", "Manuela", "Maria",
    "Martina", "Monika", "Nicole", "Petra", "Sabine", "Sandra", "Silke", "Susanne",
    "Ute", "Ursula", "Christina", "Daniela", "Jennifer", "Jessica", "Laura", "Lisa",
    "Michelle", "Nadine", "Sarah", "Stefanie", "Vanessa", "Melanie", "Katharina"
];

const GERMAN_LAST_NAMES = [
    "Müller", "Schmidt", "Schneider", "Fischer", "Weber", "Meyer", "Wagner", "Becker",
    "Schulz", "Hoffmann", "Schäfer", "Koch", "Bauer", "Richter", "Klein", "Wolf",
    "Schröder", "Neumann", "Schwarz", "Zimmermann", "Braun", "Krüger", "Hofmann",
    "Hartmann", "Lange", "Schmitt", "Werner", "Schmitz", "Krause", "Meier", "Lehmann",
    "Schmid", "Schulze", "Maier", "Köhler", "Herrmann", "König", "Walter", "Mayer",
    "Huber", "Kaiser", "Fuchs", "Peters", "Lang", "Scholz", "Möller", "Weiß", "Jung"
];

const GERMAN_STREETS = [
    "Hauptstraße", "Bahnhofstraße", "Kirchstraße", "Dorfstraße", "Schulstraße",
    "Gartenstraße", "Bergstraße", "Waldstraße", "Lindenstraße", "Rosenstraße",
    "Neue Straße", "Mühlenstraße", "Friedhofstraße", "Ringstraße", "Poststraße",
    "Marktstraße", "Berliner Straße", "Hamburger Straße", "Münchener Straße",
    "Am Markt", "Am Bahnhof", "Am Park", "Mozartstraße", "Beethovenstraße",
    "Goethestraße", "Schillerstraße", "Kantstraße", "Wilhelmstraße", "Kaiserstraße",
    "Bismarckstraße", "Hindenburgstraße", "Friedrichstraße", "Alexanderplatz",
    "Unter den Linden", "Kurfürstendamm", "Potsdamer Straße", "Leipziger Straße"
];

const GERMAN_CITIES = [
    "Berlin", "Hamburg", "München", "Köln", "Frankfurt am Main", "Stuttgart",
    "Düsseldorf", "Dortmund", "Essen", "Leipzig", "Bremen", "Dresden", "Hannover",
    "Nürnberg", "Duisburg", "Bochum", "Wuppertal", "Bielefeld", "Bonn", "Münster",
    "Karlsruhe", "Mannheim", "Augsburg", "Wiesbaden", "Gelsenkirchen", "Mönchengladbach",
    "Braunschweig", "Chemnitz", "Kiel", "Aachen", "Halle", "Magdeburg", "Freiburg",
    "Krefeld", "Lübeck", "Oberhausen", "Erfurt", "Mainz", "Rostock", "Kassel"
];

const GERMAN_BUSINESS_NAMES = [
    "Bäckerei Schmidt", "Café Müller", "Restaurant Zur Post", "Gasthaus Adler",
    "Hotel Deutscher Hof", "Apotheke am Markt", "Buchhandlung Weber", "Friseur Schneider",
    "Autowerkstatt Fischer", "Blumen Wagner", "Metzgerei Becker", "Supermarkt König",
    "Pizzeria Roma", "China Restaurant Peking", "Döner Imbiss", "Eiscafe Venezia",
    "Tankstelle Aral", "Sparkasse", "Volksbank", "Deutsche Post", "Telekom Shop",
    "Media Markt", "Saturn", "Rewe", "Edeka", "Aldi", "Lidl", "Penny", "Netto"
];

// Utility functions
function getRandomElement(array) {
    return array[Math.floor(Math.random() * array.length)];
}

function getRandomNumber(min, max) {
    return Math.floor(Math.random() * (max - min + 1)) + min;
}

function generateGermanName() {
    const gender = Math.random() > 0.5 ? 'male' : 'female';
    const firstName = gender === 'male' 
        ? getRandomElement(GERMAN_FIRST_NAMES_MALE)
        : getRandomElement(GERMAN_FIRST_NAMES_FEMALE);
    const lastName = getRandomElement(GERMAN_LAST_NAMES);
    return `${firstName} ${lastName}`;
}

function generateStrongPassword(name) {
    const firstName = name.split(' ')[0];
    const numbers = getRandomNumber(10, 999).toString();
    const uppercaseLetter = String.fromCharCode(65 + Math.floor(Math.random() * 26));
    return `${firstName}${numbers}@${uppercaseLetter}`;
}

function generateGermanIBAN() {
    // Generate realistic German IBAN format
    const bankCode = Array.from({length: 8}, () => getRandomNumber(0, 9)).join('');
    const accountNumber = Array.from({length: 10}, () => getRandomNumber(0, 9)).join('');
    const checkDigits = getRandomNumber(10, 99);
    
    return `DE${checkDigits} ${bankCode.slice(0,4)} ${bankCode.slice(4)} ${accountNumber.slice(0,4)} ${accountNumber.slice(4,8)} ${accountNumber.slice(8)}`;
}

function generateGermanAddress() {
    const street = getRandomElement(GERMAN_STREETS);
    const houseNumber = getRandomNumber(1, 150);
    const city = getRandomElement(GERMAN_CITIES);
    const business = getRandomElement(GERMAN_BUSINESS_NAMES);
    const postcode = getRandomNumber(10000, 99999).toString().padStart(5, '0');
    
    // Generate German phone number
    const areaCodes = ['030', '040', '089', '0221', '069', '0711', '0211', '0231', '0201', '0341'];
    const areaCode = getRandomElement(areaCodes);
    const phoneNumber = `+49 ${areaCode} ${getRandomNumber(1000000, 99999999)}`;
    
    return `${street} ${houseNumber}, ${city}, ${business}, ${city}, ${postcode}, ${phoneNumber}`;
}

async function fetchGermanIBAN() {
    try {
        // Set a timeout for the API call
        const controller = new AbortController();
        const timeoutId = setTimeout(() => controller.abort(), 3000);
        
        const response = await fetch('https://randomiban.com/germany?format=json', {
            signal: controller.signal
        });
        
        clearTimeout(timeoutId);
        
        if (response.ok) {
            const data = await response.json();
            if (data.iban) {
                return data.iban;
            }
        }
    } catch (error) {
        console.log('API fallback to generated IBAN:', error.message);
    }
    
    // Fallback to generated IBAN
    return generateGermanIBAN();
}

async function generatePerson() {
    const btn = document.getElementById('generateBtn');
    const card = document.getElementById('personCard');
    
    // Add loading state
    btn.textContent = '🔄 Generating...';
    btn.disabled = true;
    card.classList.add('loading');
    
    try {
        // Generate all details
        const name = generateGermanName();
        const password = generateStrongPassword(name);
        const address = generateGermanAddress();
        
        // Update UI immediately with generated data
        document.getElementById('name').textContent = name;
        document.getElementById('password').textContent = password;
        document.getElementById('address').textContent = address;
        
        // Fetch IBAN separately to avoid blocking
        fetchGermanIBAN().then(iban => {
            document.getElementById('iban').textContent = iban;
        });
        
        // Set a fallback IBAN immediately
        document.getElementById('iban').textContent = generateGermanIBAN();
        
        // Reset button state after a short delay
        setTimeout(() => {
            btn.textContent = '🎲 Generate New Person';
            btn.disabled = false;
            card.classList.remove('loading');
        }, 300);
        
    } catch (error) {
        console.error('Error generating person:', error);
        
        // Fallback generation
        document.getElementById('name').textContent = generateGermanName();
        document.getElementById('password').textContent = 'Error generating password';
        document.getElementById('iban').textContent = generateGermanIBAN();
        document.getElementById('address').textContent = generateGermanAddress();
        
        btn.textContent = '🎲 Generate New Person';
        btn.disabled = false;
        card.classList.remove('loading');
    }
}

// Telegram Web App Integration
let tg = null;
let isInTelegram = false;

// Initialize Telegram Web App if available
if (window.Telegram && window.Telegram.WebApp) {
    tg = window.Telegram.WebApp;
    isInTelegram = true;
    
    // Initialize Telegram Web App
    tg.ready();
    tg.expand();
    
    // Apply Telegram theme
    applyTelegramTheme();
    
    // Set up main button
    tg.MainButton.text = "🎲 Generate New Person";
    tg.MainButton.color = "#667eea";
    tg.MainButton.textColor = "#ffffff";
    tg.MainButton.show();
    
    // Handle main button click
    tg.MainButton.onClick(() => {
        generatePerson();
        tg.HapticFeedback.impactOccurred('medium');
    });
    
    // Handle back button
    tg.BackButton.onClick(() => {
        tg.close();
    });
    
    // Show back button if needed
    if (tg.initDataUnsafe.start_param) {
        tg.BackButton.show();
    }
}

function applyTelegramTheme() {
    if (!tg || !tg.themeParams) return;
    
    const root = document.documentElement;
    const body = document.body;
    const container = document.querySelector('.container');
    
    // Apply Telegram theme colors
    if (tg.themeParams.bg_color) {
        body.style.background = tg.themeParams.bg_color;
    }
    
    if (tg.themeParams.secondary_bg_color && container) {
        container.style.background = tg.themeParams.secondary_bg_color;
        container.style.color = tg.themeParams.text_color || '#333';
    }
    
    // Update text colors
    const labels = document.querySelectorAll('.label');
    labels.forEach(label => {
        if (tg.themeParams.text_color) {
            label.style.color = tg.themeParams.text_color;
        }
    });
    
    // Update subtitle color
    const subtitle = document.querySelector('.subtitle');
    if (subtitle && tg.themeParams.hint_color) {
        subtitle.style.color = tg.themeParams.hint_color;
    }
}

function sendDataToTelegram(personData) {
    if (!isInTelegram || !tg) return;
    
    // Format data for sending back to bot
    const dataToSend = {
        name: personData.name,
        password: personData.password,
        iban: personData.iban,
        address: personData.address,
        timestamp: new Date().toISOString()
    };
    
    // Send data back to bot
    tg.sendData(JSON.stringify(dataToSend));
}

// Generate initial person on page load
window.addEventListener('load', () => {
    generatePerson();
    
    // Show welcome message for Telegram users
    if (isInTelegram && tg.initDataUnsafe.user) {
        const user = tg.initDataUnsafe.user;
        const subtitle = document.querySelector('.subtitle');
        if (subtitle) {
            subtitle.textContent = `Welcome ${user.first_name}! Generate authentic German person details`;
        }
    }
});

// Add keyboard shortcut (Space bar to generate) - only for non-Telegram
document.addEventListener('keydown', function(event) {
    if (!isInTelegram && event.code === 'Space' && !event.target.matches('input, textarea')) {
        event.preventDefault();
        generatePerson();
    }
});

// Add copy functionality for Telegram
function copyToClipboard(text, elementId) {
    if (isInTelegram) {
        // Use Telegram's haptic feedback
        tg.HapticFeedback.notificationOccurred('success');
        
        // Show popup
        tg.showPopup({
            title: 'Copied!',
            message: 'Data copied to clipboard',
            buttons: [{type: 'ok'}]
        });
    }
    
    // Standard clipboard API
    if (navigator.clipboard) {
        navigator.clipboard.writeText(text);
    } else {
        // Fallback for older browsers
        const textArea = document.createElement('textarea');
        textArea.value = text;
        document.body.appendChild(textArea);
        textArea.select();
        document.execCommand('copy');
        document.body.removeChild(textArea);
    }
}

// Add click-to-copy functionality to values
document.addEventListener('DOMContentLoaded', () => {
    const values = document.querySelectorAll('.value');
    values.forEach(value => {
        value.style.cursor = 'pointer';
        value.title = 'Click to copy';
        value.addEventListener('click', () => {
            if (value.textContent && value.textContent !== '-' && !value.textContent.includes('Click generate')) {
                copyToClipboard(value.textContent, value.id);
            }
        });
    });
});
