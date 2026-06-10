// ===== AOS INIT =====
AOS.init({
  duration: 700,
  easing: 'ease-out-quart',
  once: true,
  offset: 60
});

// ===== NAVBAR SCROLL EFFECT =====
const navbar = document.getElementById('navbar');
window.addEventListener('scroll', () => {
  if (window.scrollY > 50) {
    navbar.style.background = 'rgba(10, 15, 30, 0.95)';
    navbar.style.boxShadow = '0 4px 30px rgba(124,58,237,0.1)';
  } else {
    navbar.style.background = 'rgba(15, 23, 42, 0.85)';
    navbar.style.boxShadow = 'none';
  }
});

// ===== MOBILE MENU =====
const mobileBtn = document.getElementById('mobile-menu-btn');
const mobileMenu = document.getElementById('mobile-menu');

if (mobileBtn && mobileMenu) {
  mobileBtn.addEventListener('click', () => {
    mobileMenu.classList.toggle('hidden');
    const icon = mobileBtn.querySelector('i');
    icon.classList.toggle('fa-bars');
    icon.classList.toggle('fa-times');
  });
}

// ===== PARTICLES =====
const particlesBg = document.getElementById('particles-bg');
if (particlesBg) {
  const count = 40;
  for (let i = 0; i < count; i++) {
    const dot = document.createElement('div');
    const size = Math.random() * 3 + 1;
    const x = Math.random() * 100;
    const y = Math.random() * 100;
    const delay = Math.random() * 8;
    const duration = 6 + Math.random() * 8;
    const opacity = 0.1 + Math.random() * 0.3;

    dot.style.cssText = `
      position: absolute;
      width: ${size}px;
      height: ${size}px;
      border-radius: 50%;
      left: ${x}%;
      top: ${y}%;
      background: rgba(168, 85, 247, ${opacity});
      box-shadow: 0 0 ${size * 3}px rgba(168, 85, 247, ${opacity * 0.5});
      animation: floatParticle ${duration}s ${delay}s ease-in-out infinite alternate;
    `;
    particlesBg.appendChild(dot);
  }
}

const styleSheet = document.createElement('style');
styleSheet.textContent = `
  @keyframes floatParticle {
    0% { transform: translate(0, 0) scale(1); opacity: 0.2; }
    50% { transform: translate(${Math.random() > 0.5 ? '' : '-'}${Math.floor(Math.random()*20)+5}px, ${Math.random() > 0.5 ? '' : '-'}${Math.floor(Math.random()*20)+5}px) scale(1.2); opacity: 0.5; }
    100% { transform: translate(0, 0) scale(0.8); opacity: 0.1; }
  }
`;
document.head.appendChild(styleSheet);

// ===== SMOOTH SCROLL =====
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
  anchor.addEventListener('click', function (e) {
    e.preventDefault();
    const target = document.querySelector(this.getAttribute('href'));
    if (target) {
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });
});
