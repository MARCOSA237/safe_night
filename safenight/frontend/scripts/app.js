// Application principale
class SafeNightApp {
    constructor() {
        this.currentUser = null;
        this.agents = [];
        this.map = null;
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.loadAgents();
        this.initMap();
        this.checkAuth();
    }

    setupEventListeners() {
        // Navigation
        document.getElementById('loginBtn').addEventListener('click', () => this.showAuthModal());
        document.getElementById('registerBtn').addEventListener('click', () => this.showAuthModal());
        document.getElementById('getStartedBtn').addEventListener('click', () => this.showAuthModal());

        // Auth modal
        document.querySelector('.close-modal').addEventListener('click', () => this.hideAuthModal());
        document.getElementById('authModal').addEventListener('click', (e) => {
            if (e.target === e.currentTarget) this.hideAuthModal();
        });

        // Auth tabs
        document.querySelectorAll('.tab-btn').forEach(btn => {
            btn.addEventListener('click', (e) => this.switchAuthTab(e.target));
        });

        // Forms
        document.getElementById('clientForm').addEventListener('submit', (e) => this.handleClientRegister(e));
        document.getElementById('agentForm').addEventListener('submit', (e) => this.handleAgentRegister(e));

        // Map controls
        document.getElementById('locateBtn').addEventListener('click', () => this.locateUser());
        document.getElementById('findAgentsBtn').addEventListener('click', () => this.findNearbyAgents());

        // Pricing calculator
        document.getElementById('distance').addEventListener('input', (e) => this.updatePrice(e.target.value));
    }

    showAuthModal() {
        document.getElementById('authModal').style.display = 'flex';
    }

    hideAuthModal() {
        document.getElementById('authModal').style.display = 'none';
    }

    switchAuthTab(button) {
        document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
        document.querySelectorAll('.tab-content').forEach(content => content.classList.remove('active'));
        
        button.classList.add('active');
        const tabId = `${button.dataset.tab}-register`;
        document.getElementById(tabId).classList.add('active');
    }

    async handleClientRegister(e) {
        e.preventDefault();
        const formData = new FormData(e.target);
        const data = Object.fromEntries(formData);
        
        try {
            const response = await fetch('/api/auth/register/client', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });
            
            if (response.ok) {
                const user = await response.json();
                this.handleSuccessfulAuth(user);
            } else {
                throw new Error('Erreur lors de l\'inscription');
            }
        } catch (error) {
            this.showError(error.message);
        }
    }

    async handleAgentRegister(e) {
        e.preventDefault();
        const formData = new FormData(e.target);
        const data = Object.fromEntries(formData);
        
        try {
            const response = await fetch('/api/auth/register/agent', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });
            
            if (response.ok) {
                const user = await response.json();
                this.handleSuccessfulAuth(user);
            } else {
                throw new Error('Erreur lors de l\'inscription');
            }
        } catch (error) {
            this.showError(error.message);
        }
    }

    handleSuccessfulAuth(user) {
        this.currentUser = user;
        localStorage.setItem('currentUser', JSON.stringify(user));
        this.hideAuthModal();
        this.updateUI();
        this.showSuccess('Inscription réussie!');
    }

    checkAuth() {
        const userData = localStorage.getItem('currentUser');
        if (userData) {
            this.currentUser = JSON.parse(userData);
            this.updateUI();
        }
    }

    updateUI() {
        if (this.currentUser) {
            document.querySelector('.nav-auth').innerHTML = `
                <span>Bonjour, ${this.currentUser.name}</span>
                <button class="btn btn-outline" id="logoutBtn">Déconnexion</button>
            `;
            document.getElementById('logoutBtn').addEventListener('click', () => this.logout());
        }
    }

    logout() {
        this.currentUser = null;
        localStorage.removeItem('currentUser');
        this.updateUI();
        this.showSuccess('Déconnexion réussie');
    }

    initMap() {
        // Centre sur Douala
        this.map = L.map('liveMap').setView([4.0511, 9.7679], 13);
        
        L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
            attribution: '© OpenStreetMap contributors'
        }).addTo(this.map);
    }

    locateUser() {
        if (navigator.geolocation) {
            navigator.geolocation.getCurrentPosition(
                (position) => {
                    const { latitude, longitude } = position.coords;
                    this.map.setView([latitude, longitude], 15);
                    
                    L.marker([latitude, longitude])
                        .addTo(this.map)
                        .bindPopup('Votre position')
                        .openPopup();
                },
                (error) => {
                    this.showError('Impossible de récupérer votre position');
                }
            );
        }
    }

    async findNearbyAgents() {
        try {
            const response = await fetch('/api/agents/nearby');
            this.agents = await response.json();
            this.displayAgents();
        } catch (error) {
            this.showError('Erreur lors du chargement des agents');
        }
    }

    displayAgents() {
        const grid = document.getElementById('agentsGrid');
        grid.innerHTML = this.agents.map(agent => `
            <div class="agent-card">
                <div class="agent-image" style="background-image: url('${agent.photo || '/images/default-agent.jpg'}')"></div>
                <div class="agent-info">
                    <h3>${agent.name}</h3>
                    <div class="agent-rating">
                        ${this.generateStars(agent.rating)}
                        <span>${agent.rating} (${agent.reviews} avis)</span>
                    </div>
                    <p>${agent.bio}</p>
                    <p><strong>Expérience:</strong> ${agent.experience} ans</p>
                    <p><strong>Distance:</strong> ${agent.distance} km</p>
                    <button class="btn btn-primary" onclick="app.selectAgent(${agent.id})">
                        Sélectionner (${agent.price} FCFA)
                    </button>
                </div>
            </div>
        `).join('');
    }

    generateStars(rating) {
        const stars = [];
        for (let i = 1; i <= 5; i++) {
            stars.push(`<i class="fas fa-star${i <= rating ? '' : '-half-alt'}"></i>`);
        }
        return stars.join('');
    }

    updatePrice(distance) {
        const basePrice = 500;
        const pricePerKm = 150;
        const totalPrice = basePrice + (distance * pricePerKm);
        
        document.getElementById('distanceValue').textContent = `${distance} km`;
        document.getElementById('totalPrice').textContent = `${totalPrice.toLocaleString()} FCFA`;
    }

    showError(message) {
        this.showNotification(message, 'error');
    }

    showSuccess(message) {
        this.showNotification(message, 'success');
    }

    showNotification(message, type) {
        const notification = document.createElement('div');
        notification.className = `notification ${type}`;
        notification.textContent = message;
        
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.remove();
        }, 3000);
    }
}

// Initialisation de l'application
const app = new SafeNightApp();