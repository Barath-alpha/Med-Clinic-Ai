/**
 * features.js - Logic for new MedClinic AI features
 * Handles: Multi-language, Insurance Claims, Feedback
 */

const medFeatures = {
    // 1. Multi-Language Support
    lang: {
        current: 'en',
        translations: {
            en: {
                hero_title: "Your Personal AI Health Assistant",
                hero_subtitle: "Instant diagnosis, medicine identification, and 24/7 doctor consultations.",
                nav_home: "Home",
                nav_features: "Features",
                btn_start: "Start AI Diagnosis",
                label_insurance: "Check Claim Status",
                feedback_title: "Top Rated Doctors"
            },
            hi: {
                hero_title: "आपका व्यक्तिगत एआई स्वास्थ्य सहायक",
                hero_subtitle: "त्वरित निदान, दवा की पहचान और 24/7 डॉक्टर परामर्श।",
                nav_home: "मुखपृष्ठ",
                nav_features: "विशेषताएँ",
                btn_start: "एआई निदान शुरू करें",
                label_insurance: "दावा स्थिति की जाँच करें",
                feedback_title: "शीर्ष रेटेड डॉक्टर"
            },
            es: {
                hero_title: "Tu Asistente de Salud AI Personal",
                hero_subtitle: "Diagnóstico instantáneo, identificación de medicamentos y consultas médicas 24/7.",
                nav_home: "Inicio",
                nav_features: "Funciones",
                btn_start: "Iniciar Diagnóstico IA",
                label_insurance: "Verificar Estado de Reclamo",
                feedback_title: "Doctores Mejor Calificados"
            }
        },

        switch(langCode) {
            if (!this.translations[langCode]) return;
            this.current = langCode;

            // Update all elements with data-i18n attribute
            document.querySelectorAll('[data-i18n]').forEach(el => {
                const key = el.getAttribute('data-i18n');
                if (this.translations[langCode][key]) {
                    el.textContent = this.translations[langCode][key];
                }
            });

            // Update button text
            const btn = document.getElementById('langBtn');
            if (btn) btn.textContent = langCode === 'en' ? '🇺🇸 EN' : (langCode === 'hi' ? '🇮🇳 HI' : '🇪🇸 ES');

            console.log(`Language switched to ${langCode}`);
        }
    },

    // 2. Insurance Claim Tracker
    insurance: {
        checkStatus() {
            const input = document.getElementById('claimInput');
            const result = document.getElementById('claimResult');
            const btn = document.getElementById('claimBtn');

            if (!input || !input.value) {
                alert('Please enter a Claim ID');
                return;
            }

            btn.disabled = true;
            btn.textContent = 'Checking...';
            result.style.display = 'none';

            // Simulate API call
            setTimeout(() => {
                const status = Math.random() > 0.3 ? 'Approved ✅' : 'Pending ⏳';
                const amount = Math.floor(Math.random() * 5000) + 1000;

                result.innerHTML = `
                    <div style="padding: 1rem; background: rgba(255,255,255,0.1); border-radius: 8px; margin-top: 10px; border: 1px solid var(--border-color);">
                        <strong>Status:</strong> ${status}<br>
                        <strong>Estimated Coverage:</strong> $${amount}
                    </div>
                `;
                result.style.display = 'block';
                result.className = 'fade-in';

                btn.disabled = false;
                btn.textContent = 'Check Status';
            }, 1500);
        }
    },

    // 3. Feedback / Ratings
    feedback: {
        submitRating(doctorId, stars) {
            // Visual update
            const card = document.getElementById(`doc-${doctorId}`);
            if (!card) return;

            const starContainer = card.querySelector('.stars');
            starContainer.innerHTML = '★'.repeat(stars) + '☆'.repeat(5 - stars);

            // Show toast
            this.showToast(`Thanks for rating Dr. ${doctorId} ${stars} stars!`);
        },

        showToast(message) {
            const toast = document.createElement('div');
            toast.className = 'toast-notification';
            toast.textContent = message;
            document.body.appendChild(toast);

            // Add styles dynamically if not present
            toast.style.position = 'fixed';
            toast.style.bottom = '20px';
            toast.style.right = '20px';
            toast.style.background = 'var(--primary-color)';
            toast.style.color = 'white';
            toast.style.padding = '1rem 2rem';
            toast.style.borderRadius = '50px';
            toast.style.boxShadow = '0 10px 30px rgba(0,0,0,0.2)';
            toast.style.zIndex = '9999';
            toast.style.animation = 'slideUp 0.5s ease';

            setTimeout(() => {
                toast.style.opacity = '0';
                setTimeout(() => toast.remove(), 500);
            }, 3000);
        }
    }
};

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    // Expose to window for inline onclicks
    window.medFeatures = medFeatures;
});
