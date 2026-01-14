// CROSS Multi-Authorités - Scripts JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Initialisation des tooltips Bootstrap
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
});

// Chargement de la liste des autorités
async function loadAuthorities() {
    try {
        const response = await fetch('/api/users');
        const users = await response.json();
        
        const authoritiesList = document.getElementById('authorities-list');
        authoritiesList.innerHTML = '';
        
        users.forEach(user => {
            const roleIcon = getRoleIcon(user.role);
            const userElement = document.createElement('div');
            userElement.className = 'd-flex justify-content-between align-items-center mb-2 p-2 border rounded';
            userElement.innerHTML = `
                <div>
                    <strong>${roleIcon} ${user.role}</strong><br>
                    <small class="text-muted">${user.username}</small>
                </div>
                <span class="badge bg-light text-dark">${user.user_id}</span>
            `;
            authoritiesList.appendChild(userElement);
        });
        
    } catch (error) {
        console.error('Erreur lors du chargement des autorités:', error);
        document.getElementById('authorities-list').innerHTML = 
            '<p class="text-danger">Erreur de chargement</p>';
    }
}

// Chargement des statistiques
async function loadStats() {
    try {
        const response = await fetch('/api/users');
        const users = await response.json();
        
        const statsContent = document.getElementById('stats-content');
        const totalUsers = users.length;
        
        // Compter les rôles
        const roleCount = {};
        users.forEach(user => {
            roleCount[user.role] = (roleCount[user.role] || 0) + 1;
        });
        
        let statsHTML = `
            <div class="text-center mb-3">
                <h4>${totalUsers}</h4>
                <small>Autorités enregistrées</small>
            </div>
        `;
        
        for (const [role, count] of Object.entries(roleCount)) {
            const percentage = ((count / totalUsers) * 100).toFixed(1);
            statsHTML += `
                <div class="d-flex justify-content-between align-items-center mb-1">
                    <span>${getRoleIcon(role)} ${role}</span>
                    <span>
                        <strong>${count}</strong>
                        <small class="text-muted"> (${percentage}%)</small>
                    </span>
                </div>
            `;
        }
        
        statsContent.innerHTML = statsHTML;
        
    } catch (error) {
        console.error('Erreur lors du chargement des statistiques:', error);
        document.getElementById('stats-content').innerHTML = 
            '<p class="text-danger">Erreur de chargement</p>';
    }
}

// Icônes pour les rôles
function getRoleIcon(role) {
    const icons = {
        'GOUVERNEUR': '👑',
        'DOCTEUR': '⚕️',
        'POLICE': '👮',
        'ADMINISTRATEUR': '⚙️',
        'NOTAIRE': '📜'
    };
    return icons[role] || '👤';
}

// Validation des formulaires
function validateFileInput(input) {
    const file = input.files[0];
    if (file) {
        const fileSize = file.size / 1024 / 1024; // MB
        const fileName = file.name;
        const fileExtension = fileName.split('.').pop().toLowerCase();
        
        if (fileExtension !== 'pdf') {
            alert('Veuillez sélectionner un fichier PDF.');
            input.value = '';
            return false;
        }
        
        if (fileSize > 10) {
            alert('Le fichier est trop volumineux. Taille maximum: 10MB');
            input.value = '';
            return false;
        }
        
        return true;
    }
    return false;
}

// Gestion des messages flash
function hideFlashMessages() {
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });
}

// Auto-hide des messages après 5 secondes
setTimeout(hideFlashMessages, 5000);

// Export des fonctions pour usage global
window.loadAuthorities = loadAuthorities;
window.loadStats = loadStats;
window.validateFileInput = validateFileInput;