// Chatbot Script - Sanchari AI Assistant
const chatInput = document.getElementById('chatInput');
const sendChatBtn = document.getElementById('sendChatBtn');
const chatMessages = document.getElementById('chatMessages');

// Get places data from dashboard (will be populated when dashboard loads)
function getPlacesData() {
    // Access the allPlacesData from dashboard.js
    if (typeof window.allPlacesData !== 'undefined' && window.allPlacesData) {
        return window.allPlacesData;
    }
    // Try accessing from dashboard.js scope
    if (typeof allPlacesData !== 'undefined' && allPlacesData) {
        return allPlacesData;
    }
    return { hotels: [], restaurants: [], attractions: [], activities: [] };
}

function getSavedPlaces() {
    try {
        return JSON.parse(localStorage.getItem('savedPlaces') || '[]');
    } catch {
        return [];
    }
}

function getBookings() {
    try {
        return JSON.parse(localStorage.getItem('bookings') || '[]');
    } catch {
        return [];
    }
}

function getUserLocation() {
    // Access userLocation from dashboard.js
    if (typeof window.userLocation !== 'undefined' && window.userLocation) {
        return window.userLocation;
    }
    if (typeof userLocation !== 'undefined' && userLocation) {
        return userLocation;
    }
    return null;
}

// Enhanced responses with real data
const sanchariResponses = {
    greetings: [
        'Hello! I\'m Sanchari, your AI travel assistant. I can help you find information about nearby places, hotels, restaurants, and attractions!',
        'Hi there! Ready to explore? Ask me about nearby places, hotels, restaurants, or attractions!',
        'Welcome! I\'m here to help you discover amazing places. What would you like to know?'
    ]
};

// Find information about specific places
function findPlaceInfo(message) {
    const msg = message.toLowerCase();
    const placesData = getPlacesData();
    const allPlaces = [
        ...placesData.hotels.map(p => ({ ...p, type: 'hotel', category: 'hotels' })),
        ...placesData.restaurants.map(p => ({ ...p, type: 'restaurant', category: 'restaurants' })),
        ...placesData.attractions.map(p => ({ ...p, type: 'attraction', category: 'attractions' })),
        ...placesData.activities.map(p => ({ ...p, type: 'activity', category: 'activities' }))
    ];

    // Search for specific place names
    for (const place of allPlaces) {
        if (msg.includes(place.name.toLowerCase())) {
            const distance = place.distance ? `${place.distance.toFixed(1)} km` : 'unknown distance';
            return `📍 **${place.name}**\n\n` +
                   `Type: ${place.type.charAt(0).toUpperCase() + place.type.slice(1)}\n` +
                   `Rating: ⭐ ${place.rating || 'N/A'}\n` +
                   `Distance: ${distance} away\n` +
                   `Would you like directions or more information about this place?`;
        }
    }

    return null;
}

// Get nearby places by type
function getNearbyPlaces(type) {
    const placesData = getPlacesData();
    let places = [];
    
    switch(type) {
        case 'hotel':
        case 'hotels':
            places = placesData.hotels.slice(0, 5);
            break;
        case 'restaurant':
        case 'restaurants':
            places = placesData.restaurants.slice(0, 5);
            break;
        case 'attraction':
        case 'attractions':
            places = placesData.attractions.slice(0, 5);
            break;
        case 'activity':
        case 'activities':
            places = placesData.activities.slice(0, 5);
            break;
    }

    if (places.length === 0) {
        return `I don't have information about nearby ${type} right now. Please enable location access and visit the Trip Planner section to load nearby places!`;
    }

    let response = `Here are some nearby ${type}:\n\n`;
    places.forEach((place, index) => {
        const distance = place.distance ? `${place.distance.toFixed(1)} km` : 'unknown distance';
        response += `${index + 1}. **${place.name}** - ⭐ ${place.rating || 'N/A'} (${distance} away)\n`;
    });
    response += `\nWould you like more details about any of these places?`;
    
    return response;
}

// Get saved places information
function getSavedPlacesInfo() {
    const saved = getSavedPlaces();
    if (saved.length === 0) {
        return 'You haven\'t saved any places yet. Visit the Trip Planner section to discover and save places!';
    }

    let response = `You have ${saved.length} saved place${saved.length > 1 ? 's' : ''}:\n\n`;
    saved.slice(0, 10).forEach((place, index) => {
        response += `${index + 1}. **${place.name}** (${place.type})\n`;
    });
    if (saved.length > 10) {
        response += `\n...and ${saved.length - 10} more!`;
    }
    
    return response;
}

// Get bookings information
function getBookingsInfo() {
    const bookings = getBookings();
    if (bookings.length === 0) {
        return 'You don\'t have any bookings yet. Visit the Hotels section to book a place!';
    }

    let response = `You have ${bookings.length} booking${bookings.length > 1 ? 's' : ''}:\n\n`;
    bookings.slice(0, 10).forEach((booking, index) => {
        response += `${index + 1}. **${booking.name}** (${booking.type}) - $${booking.price || booking.amount || 0}\n`;
    });
    if (bookings.length > 10) {
        response += `\n...and ${bookings.length - 10} more!`;
    }
    
    return response;
}

// Enhanced keyword matching function with real data
function findResponse(message) {
    const msg = message.toLowerCase();
    
    // Greetings
    if (msg.match(/hello|hi|hey|greet|good morning|good afternoon|good evening/)) {
        return sanchariResponses.greetings[Math.floor(Math.random() * sanchariResponses.greetings.length)];
    }
    
    // Check for specific place names first
    const placeInfo = findPlaceInfo(message);
    if (placeInfo) return placeInfo;
    
    // Nearby hotels
    if (msg.match(/nearby hotel|hotel near|find hotel|show hotel|list hotel|hotels around|hotel nearby/)) {
        const places = getPlacesData().hotels;
        if (places.length === 0) {
            return '📍 I don\'t have nearby hotel data yet. Please:\n\n1. Enable location access\n2. Visit the "Trip Planner" section to load nearby places\n3. Then ask me again!\n\nOr visit the "Hotels & Stays" section to see hotels near you.';
        }
        return getNearbyPlaces('hotels');
    }
    
    // Nearby restaurants
    if (msg.match(/nearby restaurant|restaurant near|find restaurant|show restaurant|list restaurant|restaurants around|where to eat|food near|dining near|restaurant nearby/)) {
        const places = getPlacesData().restaurants;
        if (places.length === 0) {
            return '🍽️ I don\'t have nearby restaurant data yet. Please:\n\n1. Enable location access\n2. Visit the "Trip Planner" section to load nearby places\n3. Then ask me again!\n\nOr visit the "Trip Planner" section to see restaurants near you.';
        }
        return getNearbyPlaces('restaurants');
    }
    
    // Nearby attractions
    if (msg.match(/nearby attraction|attraction near|find attraction|show attraction|list attraction|attractions around|places to visit|things to see|sightseeing|attraction nearby/)) {
        const places = getPlacesData().attractions;
        if (places.length === 0) {
            return '🏛️ I don\'t have nearby attraction data yet. Please:\n\n1. Enable location access\n2. Visit the "Trip Planner" section to load nearby places\n3. Then ask me again!\n\nOr visit the "Tourist Spots" section to see attractions near you.';
        }
        return getNearbyPlaces('attractions');
    }
    
    // Nearby activities
    if (msg.match(/nearby activity|activity near|find activity|show activity|list activity|activities around|things to do|what to do|activity nearby/)) {
        const places = getPlacesData().activities;
        if (places.length === 0) {
            return '🌳 I don\'t have nearby activity data yet. Please:\n\n1. Enable location access\n2. Visit the "Trip Planner" section to load nearby places\n3. Then ask me again!\n\nOr visit the "Trip Planner" section to see activities near you.';
        }
        return getNearbyPlaces('activities');
    }
    
    // Saved places
    if (msg.match(/saved place|my saved|bookmarked|favorite place|my places/)) {
        return getSavedPlacesInfo();
    }
    
    // Bookings
    if (msg.match(/my booking|my reservation|booked place|reservation|what did i book/)) {
        return getBookingsInfo();
    }
    
    // General hotel questions
    if (msg.match(/hotel|stay|accommodation|room|lodge|where to stay/)) {
        const places = getPlacesData().hotels;
        if (places.length > 0) {
            return `I found ${places.length} nearby hotels! ${getNearbyPlaces('hotels')}`;
        }
        return 'Looking for hotels? Enable location access and visit the Trip Planner section to see nearby hotels!';
    }
    
    // General restaurant questions
    if (msg.match(/restaurant|food|eat|dining|where to eat|hungry/)) {
        const places = getPlacesData().restaurants;
        if (places.length > 0) {
            return `I found ${places.length} nearby restaurants! ${getNearbyPlaces('restaurants')}`;
        }
        return 'Looking for restaurants? Enable location access and visit the Trip Planner section to see nearby dining options!';
    }
    
    // General attraction questions
    if (msg.match(/attract|sight|see|landmark|monument|tourist|visit|places to see/)) {
        const places = getPlacesData().attractions;
        if (places.length > 0) {
            return `I found ${places.length} nearby attractions! ${getNearbyPlaces('attractions')}`;
        }
        return 'Looking for attractions? Enable location access and visit the Trip Planner section to discover nearby places!';
    }
    
    // Budget questions
    if (msg.match(/budget|cheap|afford|cost|price|save|money|expensive/)) {
        const budget = localStorage.getItem('userBudget');
        const expenses = JSON.parse(localStorage.getItem('expenses') || '[]');
        const totalSpent = expenses.reduce((sum, exp) => sum + exp.amount, 0);
        const remaining = budget ? (parseFloat(budget) - totalSpent) : 0;
        
        if (budget) {
            return `💰 **Your Budget Status:**\n\n` +
                   `Total Budget: $${parseFloat(budget).toLocaleString()}\n` +
                   `Spent: $${totalSpent.toLocaleString()}\n` +
                   `Remaining: $${remaining.toLocaleString()}\n\n` +
                   `Visit the Budget Tracker section to manage your expenses!`;
        }
        return 'Set your budget in the Budget Tracker section, and I can help you plan accordingly!';
    }
    
    // Weather questions
    if (msg.match(/weather|climate|season|temperature|rain|snow|hot|cold/)) {
        return 'Check the Safety Alerts section for real-time weather conditions at your location!';
    }
    
    // Location questions
    if (msg.match(/where am i|my location|current location|where i am/)) {
        const location = getUserLocation();
        if (location) {
            return `📍 Your current location:\n\nLatitude: ${location.lat.toFixed(4)}\nLongitude: ${location.lng.toFixed(4)}\n\nI can help you find places near you!`;
        }
        return 'Enable location access to see your current location and find nearby places!';
    }
    
    // Help
    if (msg.match(/help|what can you do|what do you do|how can you help|features/)) {
        return `🤖 **I can help you with:**\n\n` +
               `• Find nearby hotels, restaurants, attractions, and activities\n` +
               `• Get information about specific places\n` +
               `• Check your saved places and bookings\n` +
               `• Budget and expense information\n` +
               `• General travel advice\n\n` +
               `Try asking: "Show me nearby restaurants" or "What hotels are nearby?"`;
    }
    
    // Thank you
    if (msg.match(/thank|thanks|thank you|appreciated|grateful/)) {
        return 'You\'re welcome! Happy to help with your travel plans. Anything else you\'d like to know?';
    }
    
    // How are you
    if (msg.match(/how are you|doing|fine|how's it going/)) {
        return 'I\'m doing great! Ready to help you discover amazing places and plan your perfect trip! 🌍';
    }
    
    // Default response
    return 'I can help you find information about nearby places! Try asking:\n\n' +
           '• "Show me nearby hotels"\n' +
           '• "Find restaurants near me"\n' +
           '• "What attractions are nearby?"\n' +
           '• "Show my saved places"\n' +
           '• "What are my bookings?"\n\n' +
           'Or ask about a specific place by name!';
}

// Send message function
function sendMessage() {
    const message = chatInput.value.trim();
    
    if (!message) return;
    
    // Add user message
    addMessage(message, 'user-message');
    
    // Clear input
    chatInput.value = '';
    
    // Simulate typing delay
    setTimeout(() => {
        const response = findResponse(message);
        addMessage(response, 'bot-message');
    }, 500);
}

// Add message to chat with formatting support
function addMessage(message, className) {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message ' + className;
    
    // Format message (support for **bold** and line breaks)
    const formattedMessage = message
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/\n/g, '<br>');
    
    const messageParagraph = document.createElement('p');
    messageParagraph.innerHTML = formattedMessage;
    
    messageDiv.appendChild(messageParagraph);
    chatMessages.appendChild(messageDiv);
    
    // Auto scroll to bottom
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Event listeners - wait for DOM to be ready
if (sendChatBtn) {
    sendChatBtn.addEventListener('click', sendMessage);
}

if (chatInput) {
    chatInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });
}

// Add quick suggestion buttons
function addQuickSuggestions() {
    const quickQuestions = [
        'Show nearby hotels',
        'Find restaurants',
        'Nearby attractions',
        'My saved places',
        'My bookings'
    ];

    // Add quick suggestion buttons to chat input area
    const chatbotInput = document.querySelector('.chatbot-input');
    if (chatbotInput && !document.getElementById('quickSuggestions')) {
        const suggestionsDiv = document.createElement('div');
        suggestionsDiv.id = 'quickSuggestions';
        suggestionsDiv.style.cssText = 'display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 10px; padding: 0 10px;';
        
        quickQuestions.forEach(question => {
            const btn = document.createElement('button');
            btn.textContent = question;
            btn.style.cssText = 'padding: 6px 12px; background: var(--light-bg); border: 1px solid var(--border-color); border-radius: 15px; font-size: 12px; cursor: pointer; color: var(--text-dark); transition: all 0.3s ease;';
            btn.addEventListener('mouseenter', () => {
                btn.style.background = 'var(--primary-color)';
                btn.style.color = 'white';
                btn.style.borderColor = 'var(--primary-color)';
            });
            btn.addEventListener('mouseleave', () => {
                btn.style.background = 'var(--light-bg)';
                btn.style.color = 'var(--text-dark)';
                btn.style.borderColor = 'var(--border-color)';
            });
            btn.addEventListener('click', () => {
                if (chatInput) {
                    chatInput.value = question;
                    sendMessage();
                }
            });
            suggestionsDiv.appendChild(btn);
        });
        
        chatbotInput.insertBefore(suggestionsDiv, chatInput);
    }
}

// Initialize chatbot when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => {
        setTimeout(addQuickSuggestions, 500);
    });
} else {
    setTimeout(addQuickSuggestions, 500);
}
