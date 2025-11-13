<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SafeNight - Sécurité Nocturne</title>
    <link rel="stylesheet" href="styles/main.css">
    <link rel="stylesheet" href="styles/responsive.css">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" rel="stylesheet">
    <link href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" rel="stylesheet">
</head>
<body>
    <nav class="navbar">
        <div class="nav-container">
            <div class="nav-logo">
                <i class="fas fa-shield-alt"></i>
                <span>SafeNight</span>
            </div>
            <ul class="nav-menu">
                <li><a href="#home" class="nav-link">Accueil</a></li>
                <li><a href="#how-it-works" class="nav-link">Fonctionnement</a></li>
                <li><a href="#agents" class="nav-link">Agents</a></li>
                <li><a href="#pricing" class="nav-link">Tarifs</a></li>
                <li class="nav-auth">
                    <button class="btn btn-outline" id="loginBtn">Connexion</button>
                    <button class="btn btn-primary" id="registerBtn">Inscription</button>
                </li>
            </ul>
            <div class="hamburger">
                <span></span>
                <span></span>
                <span></span>
            </div>
        </div>
    </nav>

    <section id="home" class="hero">
        <div class="hero-content">
            <h1>Rentrez en sécurité après vos soirées</h1>
            <p>SafeNight vous connecte avec des agents de sécurité qualifiés pour vous raccompagner chez vous en toute sécurité à Douala.</p>
            <div class="hero-buttons">
                <button class="btn btn-primary btn-large" id="getStartedBtn">Commencer</button>
                <button class="btn btn-outline btn-large">
                    <i class="fab fa-google-play"></i>
                    Télécharger
                </button>
            </div>
        </div>
        <div class="hero-image">
            <div class="phone-mockup">
                <div class="phone-screen">
                    <div id="mapPreview"></div>
                </div>
            </div>
        </div>
    </section>

    <div id="authModal" class="modal">
        <div class="modal-content">
            <span class="close-modal">&times;</span>
            <div class="auth-tabs">
                <button class="tab-btn active" data-tab="client">Client</button>
                <button class="tab-btn" data-tab="agent">Agent Sécurité</button>
            </div>

            <div id="client-register" class="tab-content active">
                <h3>Inscription Client</h3>
                <form id="clientForm" class="auth-form">
                    <div class="form-group">
                        <input type="text" id="clientName" placeholder="Nom complet" required>
                    </div>
                    <div class="form-group">
                        <input type="email" id="clientEmail" placeholder="Email" required>
                    </div>
                    <div class="form-group">
                        <input type="tel" id="clientPhone" placeholder="Téléphone" required>
                    </div>
                    <div class="form-group">
                        <input type="password" id="clientPassword" placeholder="Mot de passe" required>
                    </div>
                    <button type="submit" class="btn btn-primary btn-full">S'inscrire</button>
                </form>
            </div>

            <div id="agent-register" class="tab-content">
                <h3>Inscription Agent</h3>
                <form id="agentForm" class="auth-form">
                    <div class="form-group">
                        <input type="text" id="agentName" placeholder="Nom complet" required>
                    </div>
                    <div class="form-group">
                        <input type="email" id="agentEmail" placeholder="Email" required>
                    </div>
                    <div class="form-group">
                        <input type="tel" id="agentPhone" placeholder="Téléphone" required>
                    </div>
                    <div class="form-group">
                        <input type="number" id="agentExperience" placeholder="Années d'expérience" required>
                    </div>
                    <div class="form-group">
                        <textarea id="agentBio" placeholder="Description de vos compétences"></textarea>
                    </div>
                    <div class="form-group">
                        <input type="password" id="agentPassword" placeholder="Mot de passe" required>
                    </div>
                    <button type="submit" class="btn btn-primary btn-full">S'inscrire</button>
                </form>
            </div>
        </div>
    </div>

    <section id="how-it-works" class="section">
        <div class="container">
            <h2 class="section-title">Comment ça marche</h2>
            <div class="steps">
                <div class="step">
                    <div class="step-icon">1</div>
                    <h3>Inscrivez-vous</h3>
                    <p>Créez votre compte en 2 minutes</p>
                </div>
                <div class="step">
                    <div class="step-icon">2</div>
                    <h3>Choisissez un agent</h3>
                    <p>Sélectionnez un agent disponible près de vous</p>
                </div>
                <div class="step">
                    <div class="step-icon">3</div>
                    <h3>Confirmez le trajet</h3>
                    <p>Voyez le prix et confirmez la course</p>
                </div>
                <div class="step">
                    <div class="step-icon">4</div>
                    <h3>Rentrez en sécurité</h3>
                    <p>Suivez votre trajet en temps réel</p>
                </div>
            </div>
        </div>
    </section>

    <section class="map-section">
        <div class="container">
            <h2 class="section-title">Géolocalisation en Temps Réel</h2>
            <div class="map-container">
                <div id="liveMap"></div>
                <div class="map-controls">
                    <button class="btn btn-primary" id="locateBtn">
                        <i class="fas fa-location-arrow"></i>
                        Me localiser
                    </button>
                    <button class="btn btn-outline" id="findAgentsBtn">
                        <i class="fas fa-search"></i>
                        Agents proches
                    </button>
                </div>
            </div>
        </div>
    </section>

    <section id="agents" class="section">
        <div class="container">
            <h2 class="section-title">Agents Disponibles</h2>
            <div class="agents-grid" id="agentsGrid">
                <div class="agent-card">
                    <img src="images (1).jpg" alt="Photo de l'agent Paul" class="agent-image">
                    <h3>Paul</h3>
                    <p>Expert en **Karaté** et **Self-Défense Urbaine**.</p>
                    <button class="btn btn-outline btn-small">Voir profil</button>
                </div>
                
                <div class="agent-card">
                    <img src="images (2).jpg" alt="Photo de l'agent Stefan" class="agent-image">
                    <h3>Stefan</h3>
                    <p>Spécialiste en **Kick Boxing** et entraînement physique.</p>
                    <button class="btn btn-outline btn-small">Voir profil</button>
                </div>
                
                <div class="agent-card">
                    <img src="images (3).jpg" alt="Photo de l'agent Rambo" class="agent-image">
                    <h3>Rambo</h3>
                    <p>Maîtrise du **Taekwondo** et de la protection rapprochée.</p>
                    <button class="btn btn-outline btn-small">Voir profil</button>
                </div>
                
                <div class="agent-card">
                    <img src="images (4).jpg" alt="Photo de l'agent Undertaker" class="agent-image">
                    <h3>Undertaker</h3>
                    <p>Professionnel du **Jiu-Jitsu** (fujitsu) et techniques de soumission.</p>
                    <button class="btn btn-outline btn-small">Voir profil</button>
                </div>
                
                <div class="agent-card">
                    <img src="images (5).jpg" alt="Photo de l'agent Lieschester" class="agent-image">
                    <h3>Lieschester</h3>
                    <p>Formé en **Boxe Anglaise** et tactiques de désarmement.</p>
                    <button class="btn btn-outline btn-small">Voir profil</button>
                </div>
                
                <div class="agent-card">
                    <img src="images (6).jpg" alt="Photo de l'agent Toche" class="agent-image">
                    <h3>Toche</h3>
                    <p>Expérience en **Lutte** et contrôle physique.</p>
                    <button class="btn btn-outline btn-small">Voir profil</button>
                </div>
                
                <div class="agent-card">
                    <img src="images (7).jpg" alt="Photo de l'agent Kevin" class="agent-image">
                    <h3>Kevin</h3>
                    <p>Double ceinture noire en **Judo** et gestion de crise.</p>
                    <button class="btn btn-outline btn-small">Voir profil</button>
                </div>
                
                <div class="agent-card">
                    <img src="images.jpg" alt="Photo de l'agent Terminator" class="agent-image">
                    <h3>Terminator</h3>
                    <p>Ancien militaire, expert en **Systèmes de Défense Personnelle**.</p>
                    <button class="btn btn-outline btn-small">Voir profil</button>
                </div>
            </div>
        </div>
    </section>

    <section id="pricing" class="section">
        <div class="container">
            <h2 class="section-title">Calculateur de Prix</h2>
            <div class="pricing-calculator">
                <div class="calculator-form">
                    <div class="form-group">
                        <label for="startAddress">Adresse de départ</label>
                        <input type="text" id="startAddress" placeholder="Votre position actuelle">
                    </div>
                    <div class="form-group">
                        <label for="endAddress">Adresse d'arrivée</label>
                        <input type="text" id="endAddress" placeholder="Votre destination">
                    </div>
                    <div class="form-group">
                        <label for="distance">Distance: <span id="distanceValue">0 km</span></label>
                        <input type="range" id="distance" min="1" max="50" value="5">
                    </div>
                </div>
                <div class="price-result">
                    <div class="price-breakdown">
                        <div class="price-item">
                            <span>Frais de base</span>
                            <span>500 FCFA</span>
                        </div>
                        <div class="price-item">
                            <span>Distance (5km × 150 FCFA)</span>
                            <span>750 FCFA</span>
                        </div>
                        <div class="price-total">
                            <span>Total</span>
                            <span id="totalPrice">1,250 FCFA</span>
                        </div>
                    </div>
                    <button class="btn btn-primary btn-large">Réserver maintenant</button>
                </div>
            </div>
        </div>
    </section>

    <footer class="footer">
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <h3>SafeNight</h3>
                    <p>Votre sécurité est notre priorité absolue.</p>
                </div>
                <div class="footer-section">
                    <h4>Contact</h4>
                    <p>+237 650420929</p>
                    <p>contact@safenight.cm</p>
                </div>
                <div class="footer-section">
                    <h4>Liens rapides</h4>
                    <a href="#home">Accueil</a>
                    <a href="#how-it-works">Fonctionnement</a>
                    <a href="#agents">Agents</a>
                </div>
            </div>
        </div>
    </footer>

    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <script src="scripts/auth.js"></script>
    <script src="scripts/map.js"></script>
    <script src="scripts/booking.js"></script>
    <script src="scripts/app.js"></script>
</body>
</html>