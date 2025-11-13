/**
 * Fichier : scripts/auth.js
 * Gère l'affichage des modales d'authentification et l'envoi des requêtes API
 * pour la connexion et l'inscription.
 */

document.addEventListener('DOMContentLoaded', () => {
    // ----------------------------------------------------
    // 1. Gestion des Modales (Connexion/Inscription)
    // ----------------------------------------------------
    const loginBtn = document.getElementById('loginBtn');
    const registerBtn = document.getElementById('registerBtn');
    const authModal = document.getElementById('authModal');
    const modalContent = document.getElementById('modalContent');
    const closeModal = document.querySelector('.close-btn');

    // Afficher la modale de Connexion
    loginBtn.addEventListener('click', () => {
        modalContent.innerHTML = getLoginFormHtml();
        authModal.style.display = 'block';
        addFormListeners();
    });

    // Afficher la modale d'Inscription
    registerBtn.addEventListener('click', () => {
        modalContent.innerHTML = getRegisterFormHtml();
        authModal.style.display = 'block';
        addFormListeners();
    });

    // Fermer la modale
    closeModal.addEventListener('click', () => {
        authModal.style.display = 'none';
    });

    // Fermer si l'utilisateur clique en dehors de la modale
    window.addEventListener('click', (event) => {
        if (event.target === authModal) {
            authModal.style.display = 'none';
        }
    });

    // ----------------------------------------------------
    // 2. Fonctions de rendu HTML pour les formulaires
    // ----------------------------------------------------

    function getLoginFormHtml() {
        return `
            <h2>Connexion</h2>
            <form id="loginForm">
                <div class="form-group">
                    <label for="loginEmail">Email</label>
                    <input type="email" id="loginEmail" name="email" required>
                </div>
                <div class="form-group">
                    <label for="loginPassword">Mot de passe</label>
                    <input type="password" id="loginPassword" name="password" required>
                </div>
                <button type="submit" class="btn btn-primary">Se connecter</button>
            </form>
            <p class="switch-auth">Pas encore inscrit ? <a href="#" id="switchToRegister">Créer un compte</a></p>
        `;
    }

    function getRegisterFormHtml() {
        return `
            <h2>Inscription</h2>
            <form id="registerForm">
                <div class="form-group">
                    <label for="registerName">Nom Complet</label>
                    <input type="text" id="registerName" name="name" required>
                </div>
                <div class="form-group">
                    <label for="registerEmail">Email</label>
                    <input type="email" id="registerEmail" name="email" required>
                </div>
                <div class="form-group">
                    <label for="registerPhone">Téléphone</label>
                    <input type="tel" id="registerPhone" name="phone" required>
                </div>
                <div class="form-group">
                    <label for="registerPassword">Mot de passe</label>
                    <input type="password" id="registerPassword" name="password" required>
                </div>
                <div class="form-group">
                    <label for="registerType">Type de Compte</label>
                    <select id="registerType" name="type" required>
                        <option value="client">Client</option>
                        <option value="agent">Agent de Sécurité</option>
                    </select>
                </div>
                <div class="form-group" id="agentExperienceGroup" style="display:none;">
                    <label for="registerExperience">Années d'Expérience</label>
                    <input type="number" id="registerExperience" name="experience" min="0" max="50">
                </div>
                <button type="submit" class="btn btn-primary">S'inscrire</button>
            </form>
            <p class="switch-auth">Déjà un compte ? <a href="#" id="switchToLogin">Se connecter</a></p>
        `;
    }

    // ----------------------------------------------------
    // 3. Gestion des Soumissions de Formulaire (API)
    // ----------------------------------------------------

    function addFormListeners() {
        // Logique de bascule entre connexion et inscription
        document.getElementById('switchToLogin')?.addEventListener('click', (e) => {
            e.preventDefault();
            modalContent.innerHTML = getLoginFormHtml();
            addFormListeners(); // Réattacher les écouteurs
        });

        document.getElementById('switchToRegister')?.addEventListener('click', (e) => {
            e.preventDefault();
            modalContent.innerHTML = getRegisterFormHtml();
            addFormListeners(); // Réattacher les écouteurs
        });
        
        // Logique pour afficher/cacher le champ d'expérience pour l'agent
        const registerType = document.getElementById('registerType');
        const agentExperienceGroup = document.getElementById('agentExperienceGroup');
        if (registerType) {
            registerType.addEventListener('change', (e) => {
                if (e.target.value === 'agent') {
                    agentExperienceGroup.style.display = 'block';
                    document.getElementById('registerExperience').setAttribute('required', 'required');
                } else {
                    agentExperienceGroup.style.display = 'none';
                    document.getElementById('registerExperience').removeAttribute('required');
                }
            });
        }
        
        // Écouteur pour le formulaire de Connexion
        const loginForm = document.getElementById('loginForm');
        if (loginForm) {
            loginForm.addEventListener('submit', handleLogin);
        }

        // Écouteur pour le formulaire d'Inscription
        const registerForm = document.getElementById('registerForm');
        if (registerForm) {
            registerForm.addEventListener('submit', handleRegister);
        }
    }

    const API_BASE_URL = 'http://127.0.0.1:5000/api/auth';

    // Gestion de la Connexion
    function handleLogin(e) {
        e.preventDefault();
        const email = document.getElementById('loginEmail').value;
        const password = document.getElementById('loginPassword').value;

        fetch(`${API_BASE_URL}/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password })
        })
        .then(response => {
            if (!response.ok) {
                return response.json().then(err => Promise.reject(err));
            }
            return response.json();
        })
        .then(data => {
            // Succès de la connexion
            localStorage.setItem('userToken', data.token);
            localStorage.setItem('userData', JSON.stringify(data.user));
            alert(`Bienvenue, ${data.user.name} !`);
            authModal.style.display = 'none';
            // Mettre à jour l'interface utilisateur (peut être géré dans app.js)
            //window.location.reload(); 
        })
        .catch(error => {
            alert(`Erreur de Connexion: ${error.error || 'Vérifiez vos identifiants.'}`);
            console.error('Erreur API Login:', error);
        });
    }

    // Gestion de l'Inscription
    function handleRegister(e) {
        e.preventDefault();
        
        const form = e.target;
        const userType = form.elements['type'].value;
        const isAgent = userType === 'agent';
        
        const data = {
            name: form.elements['name'].value,
            email: form.elements['email'].value,
            phone: form.elements['phone'].value,
            password: form.elements['password'].value,
        };

        let endpoint = `${API_BASE_URL}/register/client`;

        if (isAgent) {
            endpoint = `${API_BASE_URL}/register/agent`;
            data.experience = form.elements['experience'].value;
        }

        fetch(endpoint, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        })
        .then(response => {
            if (!response.ok) {
                return response.json().then(err => Promise.reject(err));
            }
            return response.json();
        })
        .then(data => {
            // Succès de l'inscription
            localStorage.setItem('userToken', data.token);
            localStorage.setItem('userData', JSON.stringify(data.user));
            alert(`Inscription réussie. Bienvenue, ${data.user.name} !`);
            authModal.style.display = 'none';
            
            if (isAgent) {
                // Rediriger l'agent vers la page de profil pour compléter les infos (bio, etc.)
                // Enregistrement temporaire des données pour la page agent_profil.html
                localStorage.setItem('tempAgentName', data.user.name);
                localStorage.setItem('tempAgentEmail', data.user.email);
                window.location.href = 'agent_profil.html'; 
            } else {
                //window.location.reload(); 
            }
        })
        .catch(error => {
            // Affiche le message d'erreur 400 du serveur Flask
            alert(`Erreur d'Inscription: ${error.error || 'Erreur inconnue. Vérifiez la console.'}`);
            console.error('Erreur API Register:', error);
        });
    }
    
    // Initialisation : Attache les écouteurs au chargement
    addFormListeners(); 
});