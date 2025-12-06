// ==================== INDIA TRAVEL APP - REAL-TIME BOOKING SYSTEM ====================

const API_BASE = 'http://127.0.0.1:5000/api';
let currentUser = null;
let authToken = localStorage.getItem('authToken');

// ==================== AUTHENTICATION ====================

async function login(email, password) {
    try {
        const response = await fetch(`${API_BASE}/auth/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password })
        });
        
        const data = await response.json();
        if (data.success) {
            currentUser = data.user;
            authToken = data.token;
            localStorage.setItem('authToken', authToken);
            localStorage.setItem('user', JSON.stringify(currentUser));
            showNotification('Login successful!', 'success');
            return true;
        } else {
            showNotification(data.message, 'error');
            return false;
        }
    } catch (error) {
        showNotification('Login failed: ' + error.message, 'error');
        return false;
    }
}

async function register(email, password, name, phone, state, city) {
    try {
        const response = await fetch(`${API_BASE}/auth/register`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password, name, phone, state, city })
        });
        
        const data = await response.json();
        if (data.success) {
            showNotification('Registration successful! Please login.', 'success');
            return true;
        } else {
            showNotification(data.message, 'error');
            return false;
        }
    } catch (error) {
        showNotification('Registration failed: ' + error.message, 'error');
        return false;
    }
}

function logout() {
    currentUser = null;
    authToken = null;
    localStorage.removeItem('authToken');
    localStorage.removeItem('user');
    showNotification('Logged out successfully', 'success');
    window.location.href = '/';
}

// ==================== SEARCH & DISCOVERY ====================

async function searchHotels(city) {
    try {
        const response = await fetch(`${API_BASE}/hotels/${city}`);
        const data = await response.json();
        return data.hotels || [];
    } catch (error) {
        console.error('Error searching hotels:', error);
        return [];
    }
}

async function searchAttractions(city) {
    try {
        const response = await fetch(`${API_BASE}/attractions/${city}`);
        const data = await response.json();
        return data.attractions || [];
    } catch (error) {
        console.error('Error searching attractions:', error);
        return [];
    }
}

async function searchRestaurants(city) {
    try {
        const response = await fetch(`${API_BASE}/restaurants/${city}`);
        const data = await response.json();
        return data.restaurants || [];
    } catch (error) {
        console.error('Error searching restaurants:', error);
        return [];
    }
}

async function universalSearch(query, city, type = 'all') {
    try {
        const response = await fetch(`${API_BASE}/search?q=${query}&city=${city}&type=${type}`);
        const data = await response.json();
        return data.results || {};
    } catch (error) {
        console.error('Error searching:', error);
        return {};
    }
}

// ==================== HOTEL BOOKING ====================

async function bookHotel(hotelId, checkinDate, checkoutDate, roomsCount, guestsCount, paymentMethod = 'credit_card') {
    if (!authToken) {
        showNotification('Please login to book a hotel', 'warning');
        return false;
    }
    
    try {
        const response = await fetch(`${API_BASE}/bookings/hotel`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${authToken}`
            },
            body: JSON.stringify({
                hotel_id: hotelId,
                checkin_date: checkinDate,
                checkout_date: checkoutDate,
                rooms_count: roomsCount,
                guests_count: guestsCount,
                payment_method: paymentMethod
            })
        });
        
        const data = await response.json();
        if (data.success) {
            showNotification(`Hotel booked! Booking ID: ${data.booking_id}`, 'success');
            showBookingConfirmation('Hotel', data);
            return data;
        } else {
            showNotification(data.message, 'error');
            return null;
        }
    } catch (error) {
        showNotification('Booking failed: ' + error.message, 'error');
        return null;
    }
}

// ==================== RESTAURANT BOOKING ====================

async function bookRestaurant(restaurantId, reservationDate, reservationTime, guestsCount, tableType = 'standard') {
    if (!authToken) {
        showNotification('Please login to make a reservation', 'warning');
        return false;
    }
    
    try {
        const response = await fetch(`${API_BASE}/bookings/restaurant`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${authToken}`
            },
            body: JSON.stringify({
                restaurant_id: restaurantId,
                reservation_date: reservationDate,
                reservation_time: reservationTime,
                guests_count: guestsCount,
                table_type: tableType
            })
        });
        
        const data = await response.json();
        if (data.success) {
            showNotification(`Reservation confirmed! ID: ${data.reservation_id}`, 'success');
            showBookingConfirmation('Restaurant', data);
            return data;
        } else {
            showNotification(data.message, 'error');
            return null;
        }
    } catch (error) {
        showNotification('Reservation failed: ' + error.message, 'error');
        return null;
    }
}

// ==================== ATTRACTION BOOKING ====================

async function bookAttractionTicket(attractionId, visitDate, ticketCount, ticketType = 'standard') {
    if (!authToken) {
        showNotification('Please login to book tickets', 'warning');
        return false;
    }
    
    try {
        const response = await fetch(`${API_BASE}/bookings/attraction`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${authToken}`
            },
            body: JSON.stringify({
                attraction_id: attractionId,
                visit_date: visitDate,
                ticket_count: ticketCount,
                ticket_type: ticketType
            })
        });
        
        const data = await response.json();
        if (data.success) {
            showNotification(`Ticket booked! ID: ${data.ticket_id}`, 'success');
            showBookingConfirmation('Attraction Ticket', data);
            return data;
        } else {
            showNotification(data.message, 'error');
            return null;
        }
    } catch (error) {
        showNotification('Ticket booking failed: ' + error.message, 'error');
        return null;
    }
}

// ==================== METADATA FETCHING ====================

async function getCities() {
    try {
        const response = await fetch(`${API_BASE}/cities`);
        const data = await response.json();
        return data.cities || [];
    } catch (error) {
        console.error('Error fetching cities:', error);
        return [];
    }
}

async function getStates() {
    try {
        const response = await fetch(`${API_BASE}/states`);
        const data = await response.json();
        return data.states || [];
    } catch (error) {
        console.error('Error fetching states:', error);
        return [];
    }
}

// ==================== REAL-TIME DATA ====================

async function getTodaysDeals() {
    try {
        const response = await fetch(`${API_BASE}/deals/today`);
        const data = await response.json();
        return data.deals || [];
    } catch (error) {
        console.error('Error fetching deals:', error);
        return [];
    }
}

async function getTrendingDestinations() {
    try {
        const response = await fetch(`${API_BASE}/trending`);
        const data = await response.json();
        return data.trending || {};
    } catch (error) {
        console.error('Error fetching trending:', error);
        return {};
    }
}

async function getWeather(city) {
    try {
        const response = await fetch(`${API_BASE}/weather/${city}`);
        const data = await response.json();
        return data.weather || {};
    } catch (error) {
        console.error('Error fetching weather:', error);
        return {};
    }
}

// ==================== UI HELPERS ====================

function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 20px;
        background: ${type === 'success' ? '#4caf50' : type === 'error' ? '#f44336' : type === 'warning' ? '#ff9800' : '#2196F3'};
        color: white;
        border-radius: 5px;
        z-index: 10000;
        animation: slideIn 0.3s ease;
    `;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

function showBookingConfirmation(type, data) {
    const modal = document.createElement('div');
    modal.style.cssText = `
        position: fixed;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        background: white;
        padding: 30px;
        border-radius: 10px;
        box-shadow: 0 10px 40px rgba(0,0,0,0.2);
        z-index: 10001;
        min-width: 400px;
    `;
    
    modal.innerHTML = `
        <h2 style="color: #4caf50; margin-top: 0;">✓ ${type} Booking Confirmed!</h2>
        <p><strong>Confirmation ID:</strong> ${data.booking_id || data.reservation_id || data.ticket_id}</p>
        <p><strong>Total Price:</strong> ₹${data.total_price}</p>
        <p style="color: #666; font-size: 12px;">Check your email for booking details.</p>
        <button onclick="this.parentElement.parentElement.remove()" style="
            background: #667eea;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 5px;
            cursor: pointer;
            font-size: 14px;
        ">Close</button>
    `;
    
    const overlay = document.createElement('div');
    overlay.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: rgba(0,0,0,0.5);
        z-index: 10000;
    `;
    overlay.onclick = () => {
        modal.parentElement.remove();
        overlay.remove();
    };
    
    const container = document.createElement('div');
    container.appendChild(overlay);
    container.appendChild(modal);
    document.body.appendChild(container);
}

function renderHotelCards(hotels, containerId) {
    const container = document.getElementById(containerId);
    if (!container) return;
    
    container.innerHTML = hotels.map(hotel => `
        <div class="hotel-card">
            <img src="${hotel.image_url}" alt="${hotel.name}" class="hotel-image">
            <div class="hotel-details">
                <h3>${hotel.name}</h3>
                <p class="location">${hotel.city}, ${hotel.state}</p>
                <div class="rating">
                    <span class="stars">${'★'.repeat(Math.floor(hotel.rating))}${'☆'.repeat(5-Math.floor(hotel.rating))}</span>
                    <span class="rating-num">${hotel.rating} (${hotel.reviews_count} reviews)</span>
                </div>
                <p class="description">${hotel.description}</p>
                <div class="amenities">${hotel.amenities.split(',').slice(0,3).map(a => `<span class="amenity">${a.trim()}</span>`).join('')}</div>
                <div class="price-section">
                    <span class="price">₹${hotel.price_per_night.toLocaleString()} /night</span>
                    <button class="book-btn" onclick="openHotelBooking(${hotel.id})">Book Now</button>
                </div>
            </div>
        </div>
    `).join('');
}

function renderAttractionCards(attractions, containerId) {
    const container = document.getElementById(containerId);
    if (!container) return;
    
    container.innerHTML = attractions.map(attr => `
        <div class="attraction-card">
            <img src="${attr.image_url}" alt="${attr.name}" class="attraction-image">
            <div class="attraction-details">
                <h3>${attr.name}</h3>
                <p class="location">${attr.city}, ${attr.state}</p>
                <p class="category">Category: ${attr.category}</p>
                <div class="rating">
                    <span class="stars">${'★'.repeat(Math.floor(attr.rating))}${'☆'.repeat(5-Math.floor(attr.rating))}</span>
                    <span class="rating-num">${attr.rating}</span>
                </div>
                <p class="description">${attr.description}</p>
                <p class="hours">Hours: ${attr.opening_hours}</p>
                <p class="fee">Entry Fee: ₹${attr.entry_fee}</p>
                <button class="book-btn" onclick="openAttractionBooking(${attr.id})">Buy Ticket</button>
            </div>
        </div>
    `).join('');
}

function renderRestaurantCards(restaurants, containerId) {
    const container = document.getElementById(containerId);
    if (!container) return;
    
    container.innerHTML = restaurants.map(res => `
        <div class="restaurant-card">
            <div class="restaurant-header">
                <h3>${res.name}</h3>
                <span class="cuisine">${res.cuisine_type}</span>
            </div>
            <p class="location">${res.city}, ${res.state}</p>
            <div class="rating">
                <span class="stars">${'★'.repeat(Math.floor(res.rating))}${'☆'.repeat(5-Math.floor(res.rating))}</span>
                <span class="rating-num">${res.rating} (${res.reviews_count})</span>
            </div>
            <p class="cost">Avg Cost: ₹${res.average_cost} per person</p>
            <p class="hours">Hours: ${res.opening_hours}</p>
            <button class="book-btn" onclick="openRestaurantBooking(${res.id})">Reserve Table</button>
        </div>
    `).join('');
}

// ==================== MODAL FUNCTIONS ====================

function openHotelBooking(hotelId) {
    if (!authToken) {
        showNotification('Please login to book a hotel', 'warning');
        return;
    }
    
    const modal = document.createElement('div');
    modal.innerHTML = `
        <div class="modal">
            <div class="modal-content">
                <span class="close" onclick="this.parentElement.parentElement.remove();">&times;</span>
                <h2>Book Hotel</h2>
                <form onsubmit="handleHotelBooking(event, ${hotelId})">
                    <label>Check-in Date:
                        <input type="date" id="checkin" required>
                    </label>
                    <label>Check-out Date:
                        <input type="date" id="checkout" required>
                    </label>
                    <label>Number of Rooms:
                        <input type="number" id="rooms" value="1" min="1" required>
                    </label>
                    <label>Number of Guests:
                        <input type="number" id="guests" value="2" min="1" required>
                    </label>
                    <label>Payment Method:
                        <select id="payment">
                            <option value="credit_card">Credit Card</option>
                            <option value="debit_card">Debit Card</option>
                            <option value="upi">UPI</option>
                            <option value="wallet">E-Wallet</option>
                        </select>
                    </label>
                    <button type="submit" class="submit-btn">Confirm Booking</button>
                </form>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
}

function openRestaurantBooking(restaurantId) {
    if (!authToken) {
        showNotification('Please login to make a reservation', 'warning');
        return;
    }
    
    const modal = document.createElement('div');
    modal.innerHTML = `
        <div class="modal">
            <div class="modal-content">
                <span class="close" onclick="this.parentElement.parentElement.remove();">&times;</span>
                <h2>Reserve Table</h2>
                <form onsubmit="handleRestaurantBooking(event, ${restaurantId})">
                    <label>Reservation Date:
                        <input type="date" id="res-date" required>
                    </label>
                    <label>Reservation Time:
                        <input type="time" id="res-time" required>
                    </label>
                    <label>Number of Guests:
                        <input type="number" id="res-guests" value="2" min="1" required>
                    </label>
                    <label>Table Type:
                        <select id="table-type">
                            <option value="standard">Standard</option>
                            <option value="premium">Premium</option>
                            <option value="private">Private</option>
                        </select>
                    </label>
                    <button type="submit" class="submit-btn">Confirm Reservation</button>
                </form>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
}

function openAttractionBooking(attractionId) {
    if (!authToken) {
        showNotification('Please login to book tickets', 'warning');
        return;
    }
    
    const modal = document.createElement('div');
    modal.innerHTML = `
        <div class="modal">
            <div class="modal-content">
                <span class="close" onclick="this.parentElement.parentElement.remove();">&times;</span>
                <h2>Buy Attraction Tickets</h2>
                <form onsubmit="handleAttractionBooking(event, ${attractionId})">
                    <label>Visit Date:
                        <input type="date" id="visit-date" required>
                    </label>
                    <label>Number of Tickets:
                        <input type="number" id="ticket-count" value="1" min="1" required>
                    </label>
                    <label>Ticket Type:
                        <select id="ticket-type">
                            <option value="standard">Standard</option>
                            <option value="student">Student</option>
                            <option value="senior">Senior Citizen</option>
                        </select>
                    </label>
                    <button type="submit" class="submit-btn">Buy Tickets</button>
                </form>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
}

// ==================== BOOKING HANDLERS ====================

async function handleHotelBooking(event, hotelId) {
    event.preventDefault();
    
    const result = await bookHotel(
        hotelId,
        document.getElementById('checkin').value,
        document.getElementById('checkout').value,
        parseInt(document.getElementById('rooms').value),
        parseInt(document.getElementById('guests').value),
        document.getElementById('payment').value
    );
    
    if (result) {
        event.target.parentElement.parentElement.remove();
    }
}

async function handleRestaurantBooking(event, restaurantId) {
    event.preventDefault();
    
    const result = await bookRestaurant(
        restaurantId,
        document.getElementById('res-date').value,
        document.getElementById('res-time').value,
        parseInt(document.getElementById('res-guests').value),
        document.getElementById('table-type').value
    );
    
    if (result) {
        event.target.parentElement.parentElement.remove();
    }
}

async function handleAttractionBooking(event, attractionId) {
    event.preventDefault();
    
    const result = await bookAttractionTicket(
        attractionId,
        document.getElementById('visit-date').value,
        parseInt(document.getElementById('ticket-count').value),
        document.getElementById('ticket-type').value
    );
    
    if (result) {
        event.target.parentElement.parentElement.remove();
    }
}

// ==================== INITIALIZATION ====================

function initializeApp() {
    // Check if user is logged in
    const savedUser = localStorage.getItem('user');
    if (savedUser) {
        currentUser = JSON.parse(savedUser);
        authToken = localStorage.getItem('authToken');
    }
    
    // Update UI based on auth status
    updateAuthUI();
}

function updateAuthUI() {
    const authSection = document.getElementById('auth-section');
    if (authSection) {
        if (currentUser) {
            authSection.innerHTML = `
                <span>Welcome, ${currentUser.name}!</span>
                <button onclick="logout()">Logout</button>
            `;
        } else {
            authSection.innerHTML = `
                <button onclick="showLoginModal()">Login</button>
                <button onclick="showRegisterModal()">Register</button>
            `;
        }
    }
}

function showLoginModal() {
    const modal = document.createElement('div');
    modal.innerHTML = `
        <div class="modal">
            <div class="modal-content" style="max-width: 400px;">
                <span class="close" onclick="this.parentElement.parentElement.remove();">&times;</span>
                <h2>Login</h2>
                <form onsubmit="handleLogin(event)">
                    <label>Email:
                        <input type="email" id="login-email" required>
                    </label>
                    <label>Password:
                        <input type="password" id="login-password" required>
                    </label>
                    <button type="submit" class="submit-btn">Login</button>
                </form>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
}

function showRegisterModal() {
    const modal = document.createElement('div');
    modal.innerHTML = `
        <div class="modal">
            <div class="modal-content" style="max-width: 450px;">
                <span class="close" onclick="this.parentElement.parentElement.remove();">&times;</span>
                <h2>Register</h2>
                <form onsubmit="handleRegister(event)">
                    <label>Email:
                        <input type="email" id="register-email" required>
                    </label>
                    <label>Password:
                        <input type="password" id="register-password" required>
                    </label>
                    <label>Full Name:
                        <input type="text" id="register-name" required>
                    </label>
                    <label>Phone:
                        <input type="tel" id="register-phone">
                    </label>
                    <label>State:
                        <input type="text" id="register-state">
                    </label>
                    <label>City:
                        <input type="text" id="register-city">
                    </label>
                    <button type="submit" class="submit-btn">Register</button>
                </form>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
}

async function handleLogin(event) {
    event.preventDefault();
    const success = await login(
        document.getElementById('login-email').value,
        document.getElementById('login-password').value
    );
    
    if (success) {
        event.target.parentElement.parentElement.remove();
        updateAuthUI();
    }
}

async function handleRegister(event) {
    event.preventDefault();
    const success = await register(
        document.getElementById('register-email').value,
        document.getElementById('register-password').value,
        document.getElementById('register-name').value,
        document.getElementById('register-phone').value,
        document.getElementById('register-state').value,
        document.getElementById('register-city').value
    );
    
    if (success) {
        event.target.parentElement.parentElement.remove();
    }
}

// Initialize on page load
window.addEventListener('DOMContentLoaded', initializeApp);
