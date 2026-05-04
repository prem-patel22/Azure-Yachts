// LOADER
window.addEventListener('load', () => {
  setTimeout(() => document.querySelector('.loader').classList.add('hide'), 1800);
  if (typeof AOS !== 'undefined') {
    AOS.init({ duration: 1000, once: true, offset: 100 });
  }
});

// FALLBACK FOR BROKEN IMAGES
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('img').forEach(img => {
    img.addEventListener('error', function() {
      this.onerror = null;
      this.src = 'https://via.placeholder.com/800x500/141927/c9a961?text=Azure+Yachts';
    });
  });
});

// CUSTOM CURSOR
const cursor = document.querySelector('.cursor');
const follower = document.querySelector('.cursor-follow');
if (cursor && follower) {
  document.addEventListener('mousemove', e => {
    cursor.style.left = e.clientX + 'px';
    cursor.style.top = e.clientY + 'px';
    setTimeout(() => {
      follower.style.left = e.clientX + 'px';
      follower.style.top = e.clientY + 'px';
    }, 80);
  });
  document.querySelectorAll('a, button, .yacht-card, .fleet-card, .luxury-card, .gallery-item, .opt-btn, .color, .filter, input, textarea, select').forEach(el => {
    el.addEventListener('mouseenter', () => {
      cursor.style.transform = 'translate(-50%,-50%) scale(2)';
      follower.style.transform = 'translate(-50%,-50%) scale(1.8)';
      follower.style.background = 'rgba(201,169,97,0.1)';
    });
    el.addEventListener('mouseleave', () => {
      cursor.style.transform = 'translate(-50%,-50%) scale(1)';
      follower.style.transform = 'translate(-50%,-50%) scale(1)';
      follower.style.background = 'transparent';
    });
  });
}

// NAV SCROLL
window.addEventListener('scroll', () => {
  const nav = document.querySelector('.navbar');
  if (nav) nav.classList.toggle('scrolled', window.scrollY > 80);
});

// MOBILE MENU
const hamburger = document.getElementById('hamburger');
const mobileMenu = document.getElementById('mobileMenu');
if (hamburger && mobileMenu) {
  hamburger.addEventListener('click', () => {
    mobileMenu.classList.toggle('active');
  });
}

// STATS COUNTER
const counters = document.querySelectorAll('[data-count]');
if (counters.length) {
  const counterObserver = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        const el = e.target;
        const target = +el.dataset.count;
        let n = 0;
        const inc = target / 60;
        const t = setInterval(() => {
          n += inc;
          if (n >= target) { el.textContent = target + '+'; clearInterval(t); }
          else el.textContent = Math.ceil(n);
        }, 30);
        counterObserver.unobserve(el);
      }
    });
  });
  counters.forEach(c => counterObserver.observe(c));
}

// TESTIMONIAL SLIDER
const testimonials = document.querySelectorAll('.testimonial');
let tIdx = 0;
if (testimonials.length) {
  setInterval(() => {
    testimonials[tIdx].classList.remove('active');
    tIdx = (tIdx + 1) % testimonials.length;
    testimonials[tIdx].classList.add('active');
  }, 5000);
}

// FLEET FILTERS
document.querySelectorAll('.filter').forEach(f => {
  f.addEventListener('click', () => {
    document.querySelectorAll('.filter').forEach(x => x.classList.remove('active'));
    f.classList.add('active');
  });
});

// MODAL
function openInquiry(type, name) {
  const modal = document.getElementById('inquiryModal');
  const title = document.getElementById('modalTitle');
  if (!modal) return;
  const labels = { buy: 'Purchase', rent: 'Charter', add: 'Inquire About' };
  title.textContent = (labels[type] || 'Inquiry') + ' — ' + name;
  modal.classList.add('active');
}
function closeInquiry() {
  document.getElementById('inquiryModal')?.classList.remove('active');
}
document.getElementById('inquiryForm')?.addEventListener('submit', async e => {
  e.preventDefault();
  try {
    const res = await fetch('/api/inquiry', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({ form: 'inquiry', time: Date.now() })
    });
    const data = await res.json();
    alert(data.message);
  } catch (err) {
    alert('Inquiry received. Our concierge will contact you soon.');
  }
  closeInquiry();
});

// BUILDER
const lengthSlider = document.getElementById('lengthSlider');
const lengthVal = document.getElementById('lengthVal');
const priceDisplay = document.getElementById('priceDisplay');
const buildTime = document.getElementById('buildTime');
const yachtNameDisplay = document.getElementById('yachtNameDisplay');

let buildState = { length: 80, hull: 'Steel', color: 'White', features: [], style: 'Modern Minimalist' };

function updatePrice() {
  let base = 30_000_000;
  base += (buildState.length - 40) * 800_000;
  base += buildState.features.length * 8_500_000;
  if (buildState.hull === 'Composite') base += 12_000_000;
  if (buildState.hull === 'Aluminum') base += 6_000_000;
  if (priceDisplay) priceDisplay.textContent = '$' + base.toLocaleString();
  if (buildTime) buildTime.textContent = Math.floor(24 + buildState.length / 4) + ' months';
  if (yachtNameDisplay) yachtNameDisplay.textContent = `${buildState.color} Custom Yacht`;
}

if (lengthSlider) {
  lengthSlider.addEventListener('input', e => {
    buildState.length = +e.target.value;
    if (lengthVal) lengthVal.textContent = e.target.value;
    updatePrice();
  });
}
document.querySelectorAll('.opt-btn').forEach(b => {
  b.addEventListener('click', () => {
    document.querySelectorAll(`.opt-btn[data-opt="${b.dataset.opt}"]`).forEach(x => x.classList.remove('active'));
    b.classList.add('active');
    buildState[b.dataset.opt] = b.dataset.val;
    updatePrice();
  });
});
document.querySelectorAll('.color').forEach(c => {
  c.addEventListener('click', () => {
    document.querySelectorAll('.color').forEach(x => x.classList.remove('active'));
    c.classList.add('active');
    buildState.color = c.dataset.color;
    updatePrice();
  });
});
document.querySelectorAll('[data-feature]').forEach(cb => {
  cb.addEventListener('change', e => {
    if (e.target.checked) buildState.features.push(e.target.dataset.feature);
    else buildState.features = buildState.features.filter(f => f !== e.target.dataset.feature);
    updatePrice();
  });
});

async function submitBuild() {
  try {
    const res = await fetch('/api/build-yacht', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({ options: buildState })
    });
    const data = await res.json();
    alert(`✓ ${data.message}\n\nEstimated Price: ${data.estimated_price}\n\nOur design team will contact you within 24 hours.`);
  } catch (err) {
    alert('Build configuration saved! Our team will contact you.');
  }
}

// init builder display
updatePrice();