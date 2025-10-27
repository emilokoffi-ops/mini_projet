// Fonctions utilitaires JavaScript
document.addEventListener('DOMContentLoaded', function() {
    // Gestion des messages flash
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 300);
        }, 5000);
    });

    // Confirmation pour les actions importantes
    const dangerousButtons = document.querySelectorAll('.btn-danger, .delete-btn');
    dangerousButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            if (!confirm('Êtes-vous sûr de vouloir effectuer cette action ?')) {
                e.preventDefault();
            }
        });
    });

    // Animation des cartes statistiques
    const statCards = document.querySelectorAll('.stat-card');
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.animation = 'fadeInUp 0.6s ease-out';
            }
        });
    });

    statCards.forEach(card => {
        observer.observe(card);
    });
});

// Template filter pour récupérer les champs du formulaire
function getItem(form, etudiantId) {
    return form[`etudiant_${etudiantId}`];
}
const style = document.createElement('style');
style.textContent = `
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .stat-card {
        animation: fadeInUp 0.6s ease-out;
    }
    
    .checkbox-container {
        display: flex;
        align-items: center;
        gap: 1rem;
        cursor: pointer;
    }
    
    .checkmark {
        width: 20px;
        height: 20px;
        border: 2px solid #3498db;
        border-radius: 3px;
        display: inline-block;
        position: relative;
    }
    
    input[type="checkbox"]:checked + .checkmark::after {
        content: "✓";
        position: absolute;
        top: -2px;
        left: 3px;
        color: #3498db;
        font-weight: bold;
    }
    
    input[type="checkbox"] {
        display: none;
    }
`;
document.head.appendChild(style);