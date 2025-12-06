/**
 * India Travel Platform - JavaScript SDK
 * Complete API integration for hotel, restaurant, and attraction bookings
 */

class IndiaTravelSDK {
    constructor(baseUrl = 'http://127.0.0.1:5000/api') {
        this.baseUrl = baseUrl;
        this.token = localStorage.getItem('auth_token') || null;
        this.user = JSON.parse(localStorage.getItem('user') || '{}');
    }
    
    // ==================== AUTHENTICATION ====================
    
    async register(name, email, password) {
        try {
            const response = await fetch(`${this.baseUrl}/auth/register`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ name, email, password })
            });
            return await response.json();
        } catch (error) {
            return { success: false, error: error.message };
        }
    }
    
    async login(email, password) {
        try {
            const response = await fetch(`${this.baseUrl}/auth/login`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ email, password })
            });
            const data = await response.json();
            
            if (data.success) {
                this.token = data.token;
                this.user = data.user;
                localStorage.setItem('auth_token', this.token);
                localStorage.setItem('user', JSON.stringify(this.user));
            }
            
            return data;
        } catch (error) {
            return { success: false, error: error.message };
        }
    }
    
    logout() {
        this.token = null;
        this.user = null;
        localStorage.removeItem('auth_token');
        localStorage.removeItem('user');
    }
    
    isAuthenticated() {
        return this.token !== null;
    }
    
    // ==================== HOTEL METHODS ====================
    
    async searchHotels(city, filters = {}) {
        try {
            let url = `${this.baseUrl}/hotels/${city}`;
            const params = new URLSearchParams();
            
            if (filters.minPrice) params.append('min_price', filters.minPrice);
            if (filters.maxPrice) params.append('max_price', filters.maxPrice);
            if (filters.rating) params.append('rating', filters.rating);
            
            if (params.toString()) url += `?${params.toString()}`;
            
            const response = await fetch(url);
            return await response.json();
        } catch (error) {
            return { success: false, error: error.message, hotels: [] };
        }
    }
    
    async getHotelDetails(hotelId) {
        try {
            const response = await fetch(`${this.baseUrl}/hotels/${hotelId}`);
            return await response.json();
        } catch (error) {
            return { success: false, error: error.message };
        }
    }
    
    async bookHotel(hotelId, checkInDate, checkOutDate, numGuests, totalPrice = 0) {
        if (!this.token) return { success: false, message: 'Please login first' };
        
        try {
            const response = await fetch(`${this.baseUrl}/bookings/hotel`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${this.token}`
                },
                body: JSON.stringify({
                    hotel_id: hotelId,
                    check_in_date: checkInDate,
                    check_out_date: checkOutDate,
                    num_guests: numGuests,
                    total_price: totalPrice
                })
            });
            return await response.json();
        } catch (error) {
            return { success: false, error: error.message };
        }
    }
    
    // ==================== RESTAURANT METHODS ====================
    
    async searchRestaurants(city, filters = {}) {
        try {
            let url = `${this.baseUrl}/restaurants/${city}`;
            const params = new URLSearchParams();
            
            if (filters.cuisine) params.append('cuisine', filters.cuisine);
            if (filters.minRating) params.append('min_rating', filters.minRating);
            
            if (params.toString()) url += `?${params.toString()}`;
            
            const response = await fetch(url);
            return await response.json();
        } catch (error) {
            return { success: false, error: error.message, restaurants: [] };
        }
    }
    
    async getRestaurantDetails(restaurantId) {
        try {
            const response = await fetch(`${this.baseUrl}/restaurants/${restaurantId}`);
            return await response.json();
        } catch (error) {
            return { success: false, error: error.message };
        }
    }
    
    async bookRestaurant(restaurantId, bookingDate, bookingTime, numGuests, totalPrice = 0) {
        if (!this.token) return { success: false, message: 'Please login first' };
        
        try {
            const response = await fetch(`${this.baseUrl}/bookings/restaurant`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${this.token}`
                },
                body: JSON.stringify({
                    restaurant_id: restaurantId,
                    booking_date: bookingDate,
                    booking_time: bookingTime,
                    num_guests: numGuests,
                    total_price: totalPrice
                })
            });
            return await response.json();
        } catch (error) {
            return { success: false, error: error.message };
        }
    }
    
    // ==================== ATTRACTION METHODS ====================
    
    async searchAttractions(city, category = null) {
        try {
            let url = `${this.baseUrl}/attractions/${city}`;
            
            if (category) url += `?category=${category}`;
            
            const response = await fetch(url);
            return await response.json();
        } catch (error) {
            return { success: false, error: error.message, attractions: [] };
        }
    }
    
    async getAttractionDetails(attractionId) {
        try {
            const response = await fetch(`${this.baseUrl}/attractions/${attractionId}`);
            return await response.json();
        } catch (error) {
            return { success: false, error: error.message };
        }
    }
    
    async bookAttractionTickets(attractionId, visitDate, numAdults, numChildren = 0, numSeniors = 0) {
        if (!this.token) return { success: false, message: 'Please login first' };
        
        try {
            const response = await fetch(`${this.baseUrl}/bookings/attraction`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${this.token}`
                },
                body: JSON.stringify({
                    attraction_id: attractionId,
                    visit_date: visitDate,
                    num_adults: numAdults,
                    num_children: numChildren,
                    num_seniors: numSeniors,
                    total_price: 0
                })
            });
            return await response.json();
        } catch (error) {
            return { success: false, error: error.message };
        }
    }
    
    // ==================== SEARCH & DISCOVERY ====================
    
    async universalSearch(query, city = null, type = 'all') {
        try {
            let url = `${this.baseUrl}/search?q=${query}`;
            
            if (city) url += `&city=${city}`;
            if (type !== 'all') url += `&type=${type}`;
            
            const response = await fetch(url);
            return await response.json();
        } catch (error) {
            return { success: false, error: error.message, results: {} };
        }
    }
    
    // ==================== METADATA METHODS ====================
    
    async getCities() {
        try {
            const response = await fetch(`${this.baseUrl}/cities`);
            return await response.json();
        } catch (error) {
            return { success: false, error: error.message, cities: [] };
        }
    }
    
    async getStates() {
        try {
            const response = await fetch(`${this.baseUrl}/states`);
            return await response.json();
        } catch (error) {
            return { success: false, error: error.message, states: [] };
        }
    }
    
    // ==================== REAL-TIME FEATURES ====================
    
    async getTodaysDeals() {
        try {
            const response = await fetch(`${this.baseUrl}/deals/today`);
            return await response.json();
        } catch (error) {
            return { success: false, error: error.message, deals: [] };
        }
    }
    
    async getTrendingDestinations() {
        try {
            const response = await fetch(`${this.baseUrl}/trending`);
            return await response.json();
        } catch (error) {
            return { success: false, error: error.message, trending: {} };
        }
    }
    
    async getWeather(city) {
        try {
            const response = await fetch(`${this.baseUrl}/weather/${city}`);
            return await response.json();
        } catch (error) {
            return { success: false, error: error.message, weather: {} };
        }
    }
    
    // ==================== UI UTILITIES ====================
    
    showNotification(message, type = 'info', duration = 3000) {
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.textContent = message;
        notification.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            padding: 15px 20px;
            background-color: ${this.getNotificationColor(type)};
            color: white;
            border-radius: 5px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.2);
            z-index: 10000;
            animation: slideIn 0.3s ease-in;
        `;
        
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.style.animation = 'slideOut 0.3s ease-out';
            setTimeout(() => notification.remove(), 300);
        }, duration);
    }
    
    getNotificationColor(type) {
        const colors = {
            'success': '#4CAF50',
            'error': '#f44336',
            'warning': '#ff9800',
            'info': '#2196F3'
        };
        return colors[type] || colors['info'];
    }
    
    formatPrice(price, currency = 'INR') {
        return `₹${price.toLocaleString('en-IN')}`;
    }
    
    formatDate(date) {
        return new Date(date).toLocaleDateString('en-IN');
    }
    
    calculateNights(checkIn, checkOut) {
        const start = new Date(checkIn);
        const end = new Date(checkOut);
        return Math.ceil((end - start) / (1000 * 60 * 60 * 24));
    }
}

// Initialize global SDK instance
const travelSDK = new IndiaTravelSDK();

// Add CSS animations
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(400px);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(400px);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);
