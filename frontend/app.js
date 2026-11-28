/**
 * AirInsight — Customer Companion & Tropospheric Blue Breeze Engine
 * Features:
 * 1. Flowing Blue Breeze Ribbons & Atmospheric Particle Currents
 * 2. Customer-First Time-of-Day Greetings & Actionable Lifestyle Advice
 * 3. Scroll Progress Indicator & Condensed Header with Mini-Ticker
 * 4. IntersectionObserver Staggered Scroll-Triggered Reveals
 * 5. 3D Parallax Tilt with Specular Glare
 * 6. Smooth Metric Count-Up Interpolation
 * 7. Interactive Pollutant Medical & WHO Guide Modal Drawer
 * 8. Quick Jump Scrollspy Navigation Dock
 * 9. Dual-Mode Controller (Citizen Companion + Academic Viva Lab)
 * 10. Chart.js & Plotly.js Visualizations
 */

const API_BASE = "";

// Global Application State
let currentCities = [];
let activeCityId = null;
let currentAppMode = "consumer";
let currentChartInstances = {};
let latestOverviewData = [];
let activeAqiColor = "#10b981";
let activeAqiValue = 0;

// Pollutant Reference Knowledge Base for Interactive Modal
const POLLUTANT_SPECIES_GUIDE = {
  pm25: {
    title: "Fine Combustion Soot (PM2.5)",
    subtitle: "Microscopic particles smaller than 2.5 microns (1/30th diameter of human hair)",
    impact: "These ultra-fine particles pass right through nose and throat filters, entering deep into lung air sacs and your bloodstream. Over time, high levels can cause asthma flares, fatigue, and chest tightness.",
    sources: "Car & truck exhaust, diesel engines, wood stoves, leaf burning, and power plant emissions.",
    guideline: "15 µg/m³ (WHO recommended 24-hour limit)",
    action: "On days with high PM2.5, wear an N95 mask outside, keep windows shut, and switch your home air purifier to HEPA mode.",
    icon: "alert-triangle",
    color: "#0ea5e9"
  },
  pm10: {
    title: "Coarse Dust & Pollen (PM10)",
    subtitle: "Inhalable particles between 2.5 and 10 microns",
    impact: "Causes throat scratching, eye watering, sneezing, and coughing. Can trigger seasonal allergies and aggravate sinus sensitivity.",
    sources: "Unpaved dirt roads, construction demolition, agricultural plowing, and gusty winds kicking up ground soil.",
    guideline: "45 µg/m³ (WHO recommended 24-hour limit)",
    action: "Close windows during windy afternoons. A quick wet-mop indoors helps keep settling street dust from circulating.",
    icon: "wind",
    color: "#10b981"
  },
  no2: {
    title: "Traffic Exhaust Gas (NO₂)",
    subtitle: "Pungent gas produced by high-temperature combustion",
    impact: "Irritates the airways and lungs, making you more prone to respiratory colds. A major trigger for asthma symptoms in children.",
    sources: "City car traffic, heavy buses, delivery trucks, and gas kitchen stoves without ventilation.",
    guideline: "25 µg/m³ (WHO recommended 24-hour limit)",
    action: "Plan jogging routes away from busy multilane highways, and always turn on your kitchen range hood when cooking with gas.",
    icon: "flame",
    color: "#f59e0b"
  },
  so2: {
    title: "Industrial Smoke (SO₂)",
    subtitle: "Heavy acidic sulfur gas with a sharp, biting smell",
    impact: "Causes acute throat stinging, chest tightness, and rapid wheezing in people with sensitive lungs or asthma.",
    sources: "Coal power stations, oil refineries, and industrial smelting furnaces.",
    guideline: "40 µg/m³ (WHO recommended 24-hour limit)",
    action: "Stay indoors during industrial smog advisories, and use an indoor air purifier equipped with an activated carbon filter layer.",
    icon: "factory",
    color: "#8b5cf6"
  },
  co: {
    title: "Carbon Monoxide (CO)",
    subtitle: "Invisible, odorless gas produced by incomplete combustion",
    impact: "Reduces oxygen transport in the blood, leading to headaches, dizziness, sleepiness, and confusion at elevated levels.",
    sources: "Idling vehicles inside garages, faulty gas water heaters, and charcoal grills.",
    guideline: "4,000 µg/m³ (WHO recommended safe limit)",
    action: "Never run vehicle engines or portable fuel generators in closed garages, and test your home CO alarms periodically.",
    icon: "alert-octagon",
    color: "#ef4444"
  },
  o3: {
    title: "Sunlight Smog (Ground-Level Ozone)",
    subtitle: "Secondary gas formed when traffic fumes react with strong sunlight",
    impact: "Acts like a sunburn inside your lungs. Causes throat burn, dry cough, and reduced lung capacity during hot sunny afternoons.",
    sources: "Forms on bright sunny days when vehicle exhaust and chemical fumes bake under ultraviolet heat.",
    guideline: "100 µg/m³ (WHO recommended 8-hour limit)",
    action: "Schedule outdoor runs or sports in the early morning or evening hours before the peak midday sun bakes the atmosphere.",
    icon: "sun",
    color: "#06b6d4"
  }
};

// -------------------------------------------------------------
// INITIALIZATION
// -------------------------------------------------------------
document.addEventListener("DOMContentLoaded", () => {
  initApp();
  initAtmosphereBreezeEngine();
  initInteractiveScrollEngine();
  init3DTiltEffects();
  initKeyboardShortcuts();
});

async function initApp() {
  await loadCities();
  await loadStats();
  await loadOverview();
  renderConsumerTrajectory();
  renderConsumerAnalytics();
  onConsumerSimulatorChange();
}

// -------------------------------------------------------------
// 1. FLOWING BLUE BREEZE & PARTICLE CANVAS ENGINE
// -------------------------------------------------------------
let breezeEngine = {
  canvas: null,
  ctx: null,
  breezeRibbons: [],
  particles: [],
  mouse: { x: -1000, y: -1000, radius: 140 },
  scrollVelocity: 0,
  lastScrollTop: 0,
  time: 0
};

function initAtmosphereBreezeEngine() {
  const canvas = document.getElementById("atmosphere-canvas");
  if (!canvas) return;
  breezeEngine.canvas = canvas;
  breezeEngine.ctx = canvas.getContext("2d");

  const resize = () => {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
    initBreezeElements();
  };
  window.addEventListener("resize", resize);
  resize();

  // Mouse interaction
  window.addEventListener("mousemove", (e) => {
    breezeEngine.mouse.x = e.clientX;
    breezeEngine.mouse.y = e.clientY;
  });

  window.addEventListener("mouseleave", () => {
    breezeEngine.mouse.x = -1000;
    breezeEngine.mouse.y = -1000;
  });

  // Scroll velocity acceleration
  window.addEventListener("scroll", () => {
    const st = window.pageYOffset || document.documentElement.scrollTop;
    const diff = st - breezeEngine.lastScrollTop;
    breezeEngine.scrollVelocity = Math.min(Math.max(diff * 0.2, -15), 15);
    breezeEngine.lastScrollTop = st <= 0 ? 0 : st;
  }, { passive: true });

  requestAnimationFrame(renderBreezeAnimation);
}

function initBreezeElements() {
  const w = breezeEngine.canvas.width;
  const h = breezeEngine.canvas.height;

  // 1. Flowing Wind Breeze Ribbons
  breezeEngine.breezeRibbons = [];
  const ribbonCount = 7;
  for (let i = 0; i < ribbonCount; i++) {
    breezeEngine.breezeRibbons.push({
      baseY: (h / (ribbonCount + 1)) * (i + 1) + (Math.random() - 0.5) * 60,
      amplitude: 25 + Math.random() * 35,
      wavelength: 280 + Math.random() * 240,
      speed: 0.008 + Math.random() * 0.012,
      thickness: 1.5 + Math.random() * 2.2,
      phase: Math.random() * Math.PI * 2,
      opacity: 0.25 + Math.random() * 0.25
    });
  }

  // 2. Breeze Spores & Floating Clean Air Droplets
  breezeEngine.particles = [];
  const count = 45;
  for (let i = 0; i < count; i++) {
    breezeEngine.particles.push(createBreezeParticle(w, h));
  }
}

function createBreezeParticle(w, h) {
  return {
    x: Math.random() * w,
    y: Math.random() * h,
    radius: Math.random() * 2.6 + 1.2,
    vx: Math.random() * 0.8 + 0.3, // drifts naturally with horizontal blue breeze
    vy: (Math.random() - 0.5) * 0.4,
    alpha: Math.random() * 0.5 + 0.25,
    pulseSpeed: Math.random() * 0.03 + 0.01,
    angle: Math.random() * Math.PI * 2
  };
}

function hexToRgbTuple(hex) {
  const clean = (hex || "#38bdf8").replace("#", "");
  if (clean.length !== 6) return "56, 189, 248";
  const r = parseInt(clean.slice(0, 2), 16);
  const g = parseInt(clean.slice(2, 4), 16);
  const b = parseInt(clean.slice(4, 6), 16);
  return `${r}, ${g}, ${b}`;
}

function updateParticleDynamicsForAqi(aqi, colorHex) {
  activeAqiColor = colorHex || "#0284c7";
  activeAqiValue = aqi || 30;

  // Adjust theme glow tokens
  document.documentElement.style.setProperty("--theme-accent", activeAqiColor);
  document.documentElement.style.setProperty("--theme-glow", `${activeAqiColor}30`);
  document.documentElement.style.setProperty("--theme-border-glow", `${activeAqiColor}50`);
}

function renderBreezeAnimation() {
  const { ctx, canvas, breezeRibbons, particles, mouse } = breezeEngine;
  if (!ctx || !canvas) return;

  const rgb = hexToRgbTuple(activeAqiColor);

  ctx.clearRect(0, 0, canvas.width, canvas.height);
  breezeEngine.time += 0.016;

  // Damping scroll velocity
  breezeEngine.scrollVelocity *= 0.94;
  const currentSpeedMult = 1 + Math.abs(breezeEngine.scrollVelocity) * 0.15;

  // --- RENDER FLOWING BLUE BREEZE RIBBONS ---
  for (let r = 0; r < breezeRibbons.length; r++) {
    const ribbon = breezeRibbons[r];
    ctx.beginPath();

    const points = 35;
    const step = (canvas.width + 120) / points;

    for (let i = 0; i <= points; i++) {
      const x = -60 + i * step;
      const wavePhase = ribbon.phase + (breezeEngine.time * ribbon.speed * currentSpeedMult) * 50;
      let y = ribbon.baseY + Math.sin(x / ribbon.wavelength + wavePhase) * ribbon.amplitude;

      // Mouse deflection (wind curving around cursor)
      const dx = x - mouse.x;
      const dy = y - mouse.y;
      const dist = Math.sqrt(dx * dx + dy * dy);
      if (dist < mouse.radius) {
        const force = (1 - dist / mouse.radius) * 35;
        y += (dy > 0 ? force : -force);
      }

      // Vertical drift from scroll
      y -= breezeEngine.scrollVelocity * 0.8;

      if (i === 0) {
        ctx.moveTo(x, y);
      } else {
        ctx.lineTo(x, y);
      }
    }

    // Breeze Ribbon Gradient
    const ribbonGrad = ctx.createLinearGradient(0, 0, canvas.width, 0);
    ribbonGrad.addColorStop(0, `rgba(${rgb}, 0)`);
    ribbonGrad.addColorStop(0.2, `rgba(${rgb}, ${ribbon.opacity * 0.7})`);
    ribbonGrad.addColorStop(0.5, `rgba(${rgb}, ${ribbon.opacity})`);
    ribbonGrad.addColorStop(0.8, `rgba(${rgb}, ${ribbon.opacity * 0.7})`);
    ribbonGrad.addColorStop(1, `rgba(${rgb}, 0)`);

    ctx.strokeStyle = ribbonGrad;
    ctx.lineWidth = ribbon.thickness;
    ctx.stroke();
  }

  // --- RENDER BREEZE PARTICLES (Clean Air Droplets) ---
  for (let i = 0; i < particles.length; i++) {
    const p = particles[i];

    // Drifts horizontally with the breeze
    p.x += (p.vx + Math.abs(breezeEngine.scrollVelocity) * 0.4);
    p.y += p.vy - breezeEngine.scrollVelocity * 0.3 + Math.sin(breezeEngine.time * 2 + p.x * 0.01) * 0.4;
    p.angle += p.pulseSpeed;

    // Mouse repulsion
    const dx = p.x - mouse.x;
    const dy = p.y - mouse.y;
    const dist = Math.sqrt(dx * dx + dy * dy);
    if (dist < mouse.radius) {
      const force = (1 - dist / mouse.radius) * 2.5;
      p.x += (dx / dist) * force;
      p.y += (dy / dist) * force;
    }

    // Wrap around screen
    if (p.x > canvas.width + 20) p.x = -20;
    if (p.y < -20) p.y = canvas.height + 20;
    if (p.y > canvas.height + 20) p.y = -20;

    // Glowing particle
    const currentAlpha = p.alpha * (0.65 + 0.35 * Math.sin(p.angle));
    ctx.beginPath();
    ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
    ctx.fillStyle = `rgba(${rgb}, ${currentAlpha})`;
    ctx.shadowColor = `rgba(${rgb}, 0.4)`;
    ctx.shadowBlur = 6;
    ctx.fill();
    ctx.shadowBlur = 0;
  }

  requestAnimationFrame(renderBreezeAnimation);
}

// -------------------------------------------------------------
// 2. SCROLL ENGINE & SCROLLSPY
// -------------------------------------------------------------
function initInteractiveScrollEngine() {
  const progressBar = document.getElementById("scroll-progress-bar");
  const header = document.getElementById("main-header");
  const ticker = document.getElementById("header-mini-ticker");
  const heroCard = document.getElementById("hero-main-card");
  const dock = document.getElementById("quick-dock");

  window.addEventListener("scroll", () => {
    const scrollTop = window.pageYOffset || document.documentElement.scrollTop;
    const docHeight = document.documentElement.scrollHeight - document.documentElement.clientHeight;
    const scrollPercent = docHeight > 0 ? (scrollTop / docHeight) * 100 : 0;

    if (progressBar) progressBar.style.width = `${scrollPercent}%`;

    if (header) {
      if (scrollTop > 40) header.classList.add("header-scrolled");
      else header.classList.remove("header-scrolled");
    }

    if (heroCard && ticker) {
      const heroBottom = heroCard.offsetTop + heroCard.offsetHeight - 80;
      if (scrollTop > heroBottom) {
        ticker.style.opacity = "1";
        ticker.style.pointerEvents = "auto";
      } else {
        ticker.style.opacity = "0";
        ticker.style.pointerEvents = "none";
      }
    }

    if (dock) {
      const scrollPos = window.innerHeight + scrollTop;
      if (scrollPos >= document.body.offsetHeight - 120) {
        dock.classList.add("dock-hidden");
      } else {
        dock.classList.remove("dock-hidden");
      }
    }
  }, { passive: true });

  // IntersectionObserver for Reveal Animations
  const revealElements = document.querySelectorAll(".reveal-on-scroll");
  if ("IntersectionObserver" in window) {
    const revealObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) entry.target.classList.add("in-view");
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });

    revealElements.forEach(el => revealObserver.observe(el));
  } else {
    revealElements.forEach(el => el.classList.add("in-view"));
  }

  // ScrollSpy for Quick Jump Dock
  const sections = [
    { id: "hero-main-card", link: document.querySelector('a[href="#hero-main-card"]') },
    { id: "pollutants-section", link: document.querySelector('a[href="#pollutants-section"]') },
    { id: "trajectory-section", link: document.querySelector('a[href="#trajectory-section"]') },
    { id: "simulator-section", link: document.querySelector('a[href="#simulator-section"]') },
    { id: "analytics-section", link: document.querySelector('a[href="#analytics-section"]') }
  ];

  window.addEventListener("scroll", () => {
    let currentId = "";
    sections.forEach(sec => {
      const el = document.getElementById(sec.id);
      if (el) {
        const rect = el.getBoundingClientRect();
        if (rect.top <= 250 && rect.bottom >= 100) currentId = sec.id;
      }
    });

    if (currentId) {
      sections.forEach(sec => {
        if (sec.link) {
          if (sec.id === currentId) sec.link.classList.add("active");
          else sec.link.classList.remove("active");
        }
      });
    }
  }, { passive: true });
}

// -------------------------------------------------------------
// 3. 3D PARALLAX TILT EFFECTS
// -------------------------------------------------------------
function init3DTiltEffects() {
  const cards = document.querySelectorAll(".tilt-card");
  cards.forEach(card => {
    card.addEventListener("mousemove", (e) => {
      const rect = card.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      
      const centerX = rect.width / 2;
      const centerY = rect.height / 2;
      
      const rotateX = ((y - centerY) / centerY) * -3.5;
      const rotateY = ((x - centerX) / centerX) * 3.5;

      card.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) scale3d(1.008, 1.008, 1.008)`;
      card.style.setProperty("--mouse-x", `${(x / rect.width) * 100}%`);
      card.style.setProperty("--mouse-y", `${(y / rect.height) * 100}%`);
    });

    card.addEventListener("mouseleave", () => {
      card.style.transform = "perspective(1000px) rotateX(0deg) rotateY(0deg) scale3d(1, 1, 1)";
    });
  });
}

// -------------------------------------------------------------
// 4. KEYBOARD SHORTCUTS & MODAL CONTROLLER
// -------------------------------------------------------------
function initKeyboardShortcuts() {
  window.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
      e.preventDefault();
      const search = document.getElementById("quick-city-search");
      if (search) search.focus();
    } else if (e.key === "/" && document.activeElement.tagName !== "INPUT" && document.activeElement.tagName !== "TEXTAREA") {
      e.preventDefault();
      const search = document.getElementById("quick-city-search");
      if (search) search.focus();
    } else if (e.key === "Escape") {
      closePollutantModal();
    }
  });
}

function openPollutantModal(speciesKey) {
  const info = POLLUTANT_SPECIES_GUIDE[speciesKey];
  if (!info) return;

  const modal = document.getElementById("pollutant-modal");
  document.getElementById("modal-title").innerText = info.title;
  document.getElementById("modal-subtitle").innerText = info.subtitle;
  document.getElementById("modal-impact").innerText = info.impact;
  document.getElementById("modal-sources").innerText = info.sources;
  document.getElementById("modal-guideline").innerText = info.guideline;
  document.getElementById("modal-action").innerText = info.action;

  const iconBox = document.getElementById("modal-icon-box");
  iconBox.style.backgroundColor = `${info.color}20`;
  iconBox.style.color = info.color;

  modal.classList.add("modal-open");
  if (window.lucide) lucide.createIcons();
}

function closePollutantModal() {
  const modal = document.getElementById("pollutant-modal");
  if (modal) modal.classList.remove("modal-open");
}

// -------------------------------------------------------------
// 5. SMOOTH COUNT-UP ANIMATION FOR METRICS
// -------------------------------------------------------------
function animateCountUp(elementId, targetVal, duration = 800) {
  const el = document.getElementById(elementId);
  if (!el) return;

  const startVal = parseFloat(el.innerText) || 0;
  const startTime = performance.now();

  function updateCount(currentTime) {
    const elapsed = currentTime - startTime;
    const progress = Math.min(elapsed / duration, 1);
    const easeProgress = 1 - Math.pow(1 - progress, 3);
    const currentNumber = Math.round(startVal + (targetVal - startVal) * easeProgress);

    el.innerText = isNaN(currentNumber) ? targetVal : currentNumber;

    if (progress < 1) requestAnimationFrame(updateCount);
    else el.innerText = targetVal;
  }

  requestAnimationFrame(updateCount);
}

// -------------------------------------------------------------
// 6. TOAST NOTIFICATION UTILITY
// -------------------------------------------------------------
function showToast(message, type = "info") {
  const container = document.getElementById("toast-container");
  if (!container) return;

  const toast = document.createElement("div");
  const bgClass = type === "success" ? "bg-emerald-600" : type === "error" ? "bg-rose-600" : "bg-sky-700";
  toast.className = `${bgClass} text-white px-4 py-3 rounded-2xl shadow-xl text-xs font-semibold flex items-center space-x-2.5 transition-all duration-300 transform translate-y-4 opacity-0 pointer-events-auto border border-white/10`;
  toast.innerHTML = `
    <i data-lucide="${type === 'success' ? 'check-circle-2' : type === 'error' ? 'alert-triangle' : 'info'}" class="w-4 h-4 shrink-0"></i>
    <span>${message}</span>
  `;
  container.appendChild(toast);
  if (window.lucide) lucide.createIcons();

  setTimeout(() => toast.classList.remove("translate-y-4", "opacity-0"), 20);
  setTimeout(() => {
    toast.classList.add("translate-y-4", "opacity-0");
    setTimeout(() => toast.remove(), 300);
  }, 3500);
}

// -------------------------------------------------------------
// 7. APP MODE SWITCHER (CONSUMER VIEW vs DEV / VIVA MODE)
// -------------------------------------------------------------
function setAppMode(mode) {
  currentAppMode = mode;
  const consumerContainer = document.getElementById("mode-consumer-container");
  const devContainer = document.getElementById("mode-dev-container");
  const btnConsumer = document.getElementById("btn-mode-consumer");
  const btnDev = document.getElementById("btn-mode-dev");
  const dock = document.getElementById("quick-dock");

  if (mode === "consumer") {
    consumerContainer.classList.remove("hidden");
    devContainer.classList.add("hidden");
    if (dock) dock.classList.remove("hidden");

    btnConsumer.classList.add("bg-white", "text-slate-900", "shadow-2xs");
    btnConsumer.classList.remove("text-slate-600");
    btnDev.classList.remove("bg-white", "text-slate-900", "shadow-2xs");
    btnDev.classList.add("text-slate-600");
  } else {
    consumerContainer.classList.add("hidden");
    devContainer.classList.remove("hidden");
    if (dock) dock.classList.add("hidden");

    btnDev.classList.add("bg-white", "text-slate-900", "shadow-2xs");
    btnDev.classList.remove("text-slate-600");
    btnConsumer.classList.remove("bg-white", "text-slate-900", "shadow-2xs");
    btnConsumer.classList.add("text-slate-600");

    switchDevTab("dev-overview");
  }

  if (window.lucide) lucide.createIcons();
}

// -------------------------------------------------------------
// 8. CITIES & SATELLITE TELEMETRY INGESTION
// -------------------------------------------------------------
async function loadCities() {
  try {
    const res = await fetch(`${API_BASE}/api/cities`);
    const cities = await res.json();
    currentCities = cities;

    const selector = document.getElementById("city-selector");
    selector.innerHTML = "";
    cities.forEach(c => {
      const opt = document.createElement("option");
      opt.value = c.id;
      opt.innerText = c.city_name;
      selector.appendChild(opt);
    });

    if (cities.length > 0 && !activeCityId) {
      activeCityId = cities[0].id;
      selector.value = activeCityId;
    }
  } catch (err) {
    console.error("Failed to load cities:", err);
  }
}

async function loadStats() {
  try {
    const res = await fetch(`${API_BASE}/api/stats`);
    const stats = await res.json();
    
    const cEl = document.getElementById("dev-cities-count");
    if (cEl) {
      document.getElementById("dev-cities-count").innerText = stats.cities_count;
      document.getElementById("dev-total-records").innerText = stats.total_records.toLocaleString();
      document.getElementById("dev-obs-records").innerText = stats.observed_records.toLocaleString();
      document.getElementById("dev-fc-records").innerText = stats.forecast_records.toLocaleString();
    }
  } catch (err) {
    console.error("Failed to load stats:", err);
  }
}

function onCityChange() {
  const selector = document.getElementById("city-selector");
  activeCityId = parseInt(selector.value);
  loadOverview();
  renderConsumerTrajectory();
  renderConsumerAnalytics();
}

function selectQuickCity(cityName) {
  const match = currentCities.find(c => c.city_name.toLowerCase() === cityName.toLowerCase());
  if (match) {
    activeCityId = match.id;
    document.getElementById("city-selector").value = match.id;
    onCityChange();
    showToast(`Switched to ${match.city_name}`, "info");
  } else {
    document.getElementById("quick-city-search").value = cityName;
    handleSearchEnter();
  }
}

async function handleSearchEnter() {
  const input = document.getElementById("quick-city-search");
  const query = input.value.trim();
  if (!query) return;

  const existing = currentCities.find(c => c.city_name.toLowerCase() === query.toLowerCase());
  if (existing) {
    activeCityId = existing.id;
    document.getElementById("city-selector").value = existing.id;
    onCityChange();
    input.value = "";
    showToast(`Displaying ${existing.city_name}`, "success");
    return;
  }

  input.disabled = true;
  input.placeholder = "Locating city via satellite geocoder...";
  try {
    const res = await fetch(`${API_BASE}/api/geocoding/search?q=${encodeURIComponent(query)}`);
    const candidates = await res.json();
    if (candidates && candidates.length > 0) {
      const cand = candidates[0];
      const addRes = await fetch(`${API_BASE}/api/cities`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name: cand.name, latitude: cand.latitude, longitude: cand.longitude, country: cand.country })
      });
      const added = await addRes.json();
      await loadCities();
      activeCityId = added.city_id;
      document.getElementById("city-selector").value = added.city_id;
      onCityChange();
      showToast(`Discovered ${cand.name}! Fetching satellite air quality...`, "success");
      triggerIngestCurrentCity();
    } else {
      showToast(`Could not find coordinates for "${query}".`, "error");
    }
  } catch (e) {
    showToast("Search failed: " + e, "error");
  } finally {
    input.disabled = false;
    input.placeholder = "Search your city e.g. Delhi, London, Tokyo...";
    input.value = "";
  }
}

// -------------------------------------------------------------
// 9. CUSTOMER-FRIENDLY OVERVIEW CONTROLLER
// -------------------------------------------------------------
async function loadOverview() {
  try {
    const res = await fetch(`${API_BASE}/api/overview`);
    const data = await res.json();
    latestOverviewData = data.cities_summary || [];

    if (latestOverviewData.length === 0) return;

    const active = latestOverviewData.find(c => c.city_id === activeCityId) || latestOverviewData[0];

    // Customer Friendly Welcome Banner Updates
    const friendlyCity = document.getElementById("hero-friendly-city");
    if (friendlyCity) friendlyCity.innerText = active.city_name;

    const greetingEl = document.getElementById("hero-greeting");
    if (greetingEl) {
      const hr = new Date().getHours();
      if (hr >= 5 && hr < 12) greetingEl.innerText = "Good morning! ☀️";
      else if (hr >= 12 && hr < 17) greetingEl.innerText = "Good afternoon! 🌤️";
      else if (hr >= 17 && hr < 21) greetingEl.innerText = "Good evening! 🌇";
      else greetingEl.innerText = "Night Air Forecast 🌙";
    }

    const subtextEl = document.getElementById("hero-breeze-subtext");
    if (subtextEl) {
      if (active.us_aqi <= 50) subtextEl.innerText = `Air is fresh, crisp, and safe across ${active.city_name}. Great day for outdoor activities!`;
      else if (active.us_aqi <= 100) subtextEl.innerText = `Air in ${active.city_name} is acceptable. Sensitive individuals can keep an eye on afternoon conditions.`;
      else if (active.us_aqi <= 150) subtextEl.innerText = `Mild haze detected over ${active.city_name}. Asthmatics and children should moderate outdoor exertion.`;
      else subtextEl.innerText = `Air pollution is elevated in ${active.city_name}. Recommended to stay indoors with purifiers running.`;
    }

    // Populate Hero Consumer Card
    document.getElementById("hero-city-name").innerText = `${active.city_name}`;
    document.getElementById("hero-timestamp").innerText = `Live: ${active.timestamp.replace("T", " ")} UTC`;
    
    // Smooth Count-Up Animation
    animateCountUp("hero-aqi-val", Math.round(active.us_aqi));

    // Update Sticky Mini Ticker
    const tickerCity = document.getElementById("ticker-city");
    const tickerAqi = document.getElementById("ticker-aqi");
    const tickerTier = document.getElementById("ticker-tier");
    if (tickerCity) tickerCity.innerText = active.city_name;
    if (tickerAqi) {
      tickerAqi.innerText = Math.round(active.us_aqi);
      tickerAqi.style.color = active.color;
    }
    if (tickerTier) {
      tickerTier.innerText = active.tier;
      tickerTier.style.color = active.color;
    }

    // Update Radial SVG Gauge Meter
    updateRadialGauge(active.us_aqi, active.color);

    // Update Atmospheric Mountain Sky Color
    updateAtmosphericSkyColor(active.us_aqi);

    // Update Blue Breeze Particle Canvas Dynamics
    updateParticleDynamicsForAqi(active.us_aqi, active.color);

    // Update Tier Badge
    const tierBadge = document.getElementById("hero-tier-badge");
    document.getElementById("hero-tier-text").innerText = active.tier;
    tierBadge.style.backgroundColor = `${active.color}18`;
    tierBadge.style.color = active.color;
    tierBadge.style.borderColor = `${active.color}50`;

    // Customer Friendly Headline & Advisory
    const adv = getConsumerAdvisory(active.tier);
    document.getElementById("hero-headline").innerText = adv.headline;
    document.getElementById("hero-short-summary").innerText = adv.summary;
    document.getElementById("hero-advisory-text").innerText = adv.text;
    updateActivityBadges(adv);

    // Primary Pollutant Context
    updatePrimaryPollutantCallout(active);

    // Pollutant Chemical Strips with Micro-bars
    document.getElementById("pill-pm25").innerText = active.pm2_5;
    document.getElementById("pill-pm10").innerText = active.pm10;
    document.getElementById("pill-no2").innerText = active.no2;
    document.getElementById("pill-so2").innerText = active.so2;
    document.getElementById("pill-co").innerText = active.co;
    document.getElementById("pill-o3").innerText = active.o3;

    updatePollutantMicroBars(active);

    // Consumer Leaderboard
    renderConsumerLeaderboard(latestOverviewData);

    // Dev Overview Chart
    if (document.getElementById("chart-dev-comparison")) {
      renderDevComparisonChart(latestOverviewData);
    }
  } catch (err) {
    console.error("Overview load failed:", err);
  }
}

function updatePollutantMicroBars(data) {
  const setBar = (id, val, maxRef) => {
    const el = document.getElementById(id);
    if (!el) return;
    const pct = Math.min(Math.max((val / maxRef) * 100, 8), 100);
    el.style.width = `${pct}%`;
  };
  setBar("bar-pm25", data.pm2_5, 75);
  setBar("bar-pm10", data.pm10, 150);
  setBar("bar-no2", data.no2, 100);
  setBar("bar-so2", data.so2, 60);
  setBar("bar-co", data.co, 2000);
  setBar("bar-o3", data.o3, 120);
}

function updateRadialGauge(aqi, color) {
  const circle = document.getElementById("gauge-circle-progress");
  const ambientGlow = document.getElementById("hero-ambient-glow");
  if (!circle) return;

  const circumference = 251.2;
  const maxAQI = 400.0;
  const fraction = Math.min(Math.max(aqi, 0), maxAQI) / maxAQI;
  const offset = circumference * (1 - fraction);

  circle.style.strokeDashoffset = offset;
  circle.style.stroke = color;

  if (ambientGlow) {
    ambientGlow.style.setProperty("--glow-color", `${color}38`);
  }
}

function updateAtmosphericSkyColor(aqi) {
  const root = document.documentElement;
  if (aqi <= 50) {
    // Crisp clean mountain sky
    root.style.setProperty("--sky-top", "#8fb9d4");
    root.style.setProperty("--sky-mid", "#c4dbe8");
    root.style.setProperty("--sky-bottom", "#e8edf2");
  } else if (aqi <= 100) {
    // Warm morning golden sky
    root.style.setProperty("--sky-top", "#9bbcc9");
    root.style.setProperty("--sky-mid", "#d6cbbe");
    root.style.setProperty("--sky-bottom", "#edeae4");
  } else if (aqi <= 150) {
    // Hazy amber / warm dusk
    root.style.setProperty("--sky-top", "#a89689");
    root.style.setProperty("--sky-mid", "#d4af94");
    root.style.setProperty("--sky-bottom", "#ede0d4");
  } else if (aqi <= 200) {
    // Smoggy dusky terracotta
    root.style.setProperty("--sky-top", "#8f6e69");
    root.style.setProperty("--sky-mid", "#be8d84");
    root.style.setProperty("--sky-bottom", "#dbc3be");
  } else {
    // Twilight smog emergency
    root.style.setProperty("--sky-top", "#504b5e");
    root.style.setProperty("--sky-mid", "#826b7c");
    root.style.setProperty("--sky-bottom", "#ad97a6");
  }
}

function updatePrimaryPollutantCallout(cityData) {
  const titleEl = document.getElementById("primary-pollutant-title");
  const descEl = document.getElementById("primary-pollutant-desc");
  if (!titleEl || !descEl) return;

  if (cityData.pm2_5 > 35) {
    titleEl.innerText = `Main Contributor: Fine Soot & PM2.5 (${cityData.pm2_5} µg/m³)`;
    descEl.innerText = "Vehicle exhaust and smoke particles are currently the primary drivers of haze in this area.";
  } else if (cityData.pm10 > 75) {
    titleEl.innerText = `Main Contributor: Road Dust & PM10 (${cityData.pm10} µg/m³)`;
    descEl.innerText = "Coarse street dust and building dust are mildly elevated today.";
  } else if (cityData.no2 > 40) {
    titleEl.innerText = `Main Contributor: Traffic Fumes & NO₂ (${cityData.no2} µg/m³)`;
    descEl.innerText = "Combustion fumes from cars and trucks are the main factor in local air readings.";
  } else {
    titleEl.innerText = "Clean Atmosphere: All Pollutants Well Below Safe Limits";
    descEl.innerText = "All measured particulate and exhaust gases are currently in favorable healthy ranges.";
  }
}

function getConsumerAdvisory(tier) {
  switch (tier) {
    case "Good":
      return {
        headline: "Crisp & Clean Blue Breeze Air 🍃",
        summary: "Air quality is ideal. You and your family can breathe freely with zero health risks.",
        text: "Great day for outdoor jogging, walks with pets, playground visits, and opening windows for natural fresh air.",
        outdoor: true, windows: true, mask: false, purifier: false
      };
    case "Moderate":
      return {
        headline: "Acceptable Everyday Air Quality 🌤️",
        summary: "Air is acceptable for almost everyone. Minor dryness possible for unusually sensitive people.",
        text: "Safe for regular outdoor activities. People with severe allergies or asthma may consider pacing heavy workouts.",
        outdoor: true, windows: true, mask: false, purifier: false
      };
    case "Unhealthy for Sensitive Groups":
      return {
        headline: "Hazy Atmospheric Alert ⚠️",
        summary: "Children, older adults, and individuals with asthma should take precautions.",
        text: "Sensitive groups should limit prolonged outdoor exercise. Keep windows closed during rush hour.",
        outdoor: false, windows: false, mask: true, purifier: true
      };
    case "Unhealthy":
      return {
        headline: "Heavy Urban Smog Warning 😷",
        summary: "Air pollution is elevated. Breathing air outdoors may cause throat discomfort or eye fatigue.",
        text: "Wear an N95 mask if walking outside, keep windows sealed, and run your indoor air purifier.",
        outdoor: false, windows: false, mask: true, purifier: true
      };
    case "Very Unhealthy":
    case "Hazardous":
      return {
        headline: "Emergency Air Pollution Alert 🚨",
        summary: "Severe atmospheric health risk. Everyone is likely to experience noticeable symptoms.",
        text: "Avoid all outdoor physical activity. Keep indoor air sealed with HEPA purifiers and avoid strenuous exertion.",
        outdoor: false, windows: false, mask: true, purifier: true
      };
    default:
      return {
        headline: "Normal Ambient Air Conditions",
        summary: "Standard regional conditions.",
        text: "Normal ambient conditions. Safe for daily routines.",
        outdoor: true, windows: true, mask: false, purifier: false
      };
  }
}

function updateActivityBadges(adv) {
  const setBadge = (id, textId, allowed, allowedText, blockedText) => {
    const el = document.getElementById(id);
    const textEl = document.getElementById(textId);
    if (!el || !textEl) return;
    if (allowed) {
      el.className = "lifestyle-card p-3 rounded-2xl bg-emerald-50 text-emerald-800 border border-emerald-100 flex items-center space-x-2.5";
      textEl.innerText = allowedText;
      textEl.className = "text-[10px] text-emerald-600 font-bold";
    } else {
      el.className = "lifestyle-card p-3 rounded-2xl bg-rose-50 text-rose-800 border border-rose-100 flex items-center space-x-2.5";
      textEl.innerText = blockedText;
      textEl.className = "text-[10px] text-rose-600 font-bold";
    }
  };

  setBadge("badge-outdoor", "badge-outdoor-text", adv.outdoor, "Safe & Healthy", "Limit Heavy Workouts");
  setBadge("badge-windows", "badge-windows-text", adv.windows, "Open for Breeze", "Keep Windows Closed");
  setBadge("badge-mask", "badge-mask-text", !adv.mask, "Not Needed", "N95 Mask Advised");
  setBadge("badge-purifier", "badge-purifier-text", !adv.purifier, "Can Remain Idle", "Run HEPA Purifier");
}

function renderConsumerLeaderboard(cities) {
  const container = document.getElementById("consumer-city-leaderboard");
  if (!container) return;
  container.innerHTML = "";

  cities.forEach((c, idx) => {
    const isSelected = c.city_id === activeCityId;
    const item = document.createElement("div");
    item.className = `p-3.5 rounded-2xl border transition-all cursor-pointer flex items-center justify-between ${
      isSelected ? "bg-sky-50/95 border-sky-300 shadow-xs" : "bg-white/80 border-sky-100 hover:bg-sky-50/60 hover:border-sky-200"
    }`;
    item.onclick = () => {
      activeCityId = c.city_id;
      document.getElementById("city-selector").value = c.city_id;
      onCityChange();
      showToast(`Switched view to ${c.city_name}`, "info");
    };

    item.innerHTML = `
      <div class="flex items-center space-x-3">
        <span class="w-5 text-center text-xs font-mono font-bold text-slate-400">#${idx + 1}</span>
        <span class="w-3 h-3 rounded-full shrink-0 shadow-2xs" style="background-color: ${c.color}"></span>
        <div>
          <h4 class="font-extrabold text-slate-900 text-xs">${c.city_name}</h4>
          <span class="text-[10px] text-slate-500 font-medium">PM2.5: ${c.pm2_5} µg/m³</span>
        </div>
      </div>
      <div class="text-right">
        <span class="font-black text-sm font-mono-telemetry" style="color: ${c.color}">${Math.round(c.us_aqi)}</span>
        <p class="text-[10px] font-bold text-slate-500">${c.tier}</p>
      </div>
    `;
    container.appendChild(item);
  });
}

// -------------------------------------------------------------
// 10. 72-HOUR TRAJECTORY CHART (OBSERVED + FORECAST)
// -------------------------------------------------------------
async function renderConsumerTrajectory() {
  if (!activeCityId) return;
  try {
    const res = await fetch(`${API_BASE}/api/hourly/${activeCityId}?pollutant=us_aqi`);
    const data = await res.json();

    const canvas = document.getElementById("chart-consumer-trajectory");
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (currentChartInstances["consumerTrajectory"]) {
      currentChartInstances["consumerTrajectory"].destroy();
    }

    const obs = data.observed.slice(-24);
    const fc = data.forecast.slice(0, 48);

    const labels = [
      ...obs.map(d => d.time.slice(5, 16).replace("T", " ")),
      ...fc.map(d => d.time.slice(5, 16).replace("T", " "))
    ];
    const obsVals = [...obs.map(d => d.value), ...Array(fc.length).fill(null)];
    const fcVals = [...Array(obs.length).fill(null), ...fc.map(d => d.value)];

    const gradientObs = ctx.createLinearGradient(0, 0, 0, 260);
    gradientObs.addColorStop(0, "rgba(14, 165, 233, 0.35)");
    gradientObs.addColorStop(1, "rgba(14, 165, 233, 0.0)");

    currentChartInstances["consumerTrajectory"] = new Chart(ctx, {
      type: "line",
      data: {
        labels: labels,
        datasets: [
          {
            label: "Observed Air (Past 24h)",
            data: obsVals,
            borderColor: "#0284c7",
            backgroundColor: gradientObs,
            fill: true,
            borderWidth: 3,
            tension: 0.38,
            pointRadius: 0
          },
          {
            label: "Forecast Horizon (Next 48h)",
            data: fcVals,
            borderColor: "#f59e0b",
            borderDash: [5, 5],
            borderWidth: 2.8,
            tension: 0.38,
            pointRadius: 0
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        interaction: { mode: "index", intersect: false },
        plugins: {
          legend: { display: false }
        },
        scales: {
          x: { ticks: { maxTicksLimit: 12, font: { size: 10, family: "'Plus Jakarta Sans', sans-serif" } }, grid: { display: false } },
          y: { grid: { color: "rgba(186, 230, 253, 0.5)" }, ticks: { font: { size: 10, family: "'JetBrains Mono', monospace" } } }
        }
      }
    });
  } catch (e) {
    console.error("Failed to render trajectory:", e);
  }
}

// -------------------------------------------------------------
// 10B. 5 HISTORICAL & COMPARATIVE DATA VISUALIZATIONS
// -------------------------------------------------------------
async function renderConsumerAnalytics() {
  if (!activeCityId) return;
  try {
    let data = null;
    const res = await fetch(`${API_BASE}/api/city-analytics/${activeCityId}`);
    if (res.ok) {
      data = await res.json();
    } else {
      data = await buildClientSideAnalyticsFallback(activeCityId);
    }
    if (!data || !data.has_data) return;

    const cityObj = currentCities.find(c => c.id === activeCityId);
    const cityName = cityObj ? cityObj.city_name : "Selected City";
    const badgeEl = document.getElementById("analytics-city-badge");
    if (badgeEl) {
      badgeEl.innerText = `${cityName} • ${data.total_observed_hours}h Observed`;
    }

    renderPollutantComparisonBar(data.pollutant_comparison);
    renderDailyTrendChart(data.daily_trend);
    renderTierDoughnutChart(data.tier_breakdown);
    renderDiurnalRhythmChart(data.hourly_pattern);
    renderWhoRadarChart(data.who_profile);
  } catch (e) {
    console.error("Failed to render consumer analytics:", e);
  }
}

async function buildClientSideAnalyticsFallback(cityId) {
  const cols = ["us_aqi", "pm2_5", "pm10", "no2", "so2", "co", "o3"];
  const responses = await Promise.all(
    cols.map(p => fetch(`${API_BASE}/api/hourly/${cityId}?pollutant=${p}`).then(r => r.json()))
  );
  const series = {};
  cols.forEach((p, idx) => {
    series[p] = responses[idx]?.observed || [];
  });

  const aqiRows = series["us_aqi"];
  if (!aqiRows.length) return { has_data: false };

  const mean = (arr) => {
    const valid = arr.filter(v => v !== null && v !== undefined && !isNaN(v));
    return valid.length ? +(valid.reduce((a, b) => a + b, 0) / valid.length).toFixed(1) : 0;
  };

  const getTier = (val) => {
    if (val <= 50) return { label: "Good", color: "#10B981" };
    if (val <= 100) return { label: "Moderate", color: "#FBBF24" };
    if (val <= 150) return { label: "Unhealthy for Sensitive Groups", color: "#F97316" };
    if (val <= 200) return { label: "Unhealthy", color: "#EF4444" };
    if (val <= 300) return { label: "Very Unhealthy", color: "#8B5CF6" };
    return { label: "Hazardous", color: "#881337" };
  };

  const pollutant_comparison = {};
  ["pm2_5", "pm10", "no2", "so2", "co", "o3"].forEach(col => {
    const vals = series[col].map(d => d.value);
    const r24 = mean(vals.slice(-24));
    const p7 = mean(vals.slice(-168));
    const pw = vals.length > 168 ? mean(vals.slice(-336, -168)) : mean(vals);
    const pct = p7 > 0 ? +(((r24 - p7) / p7) * 100).toFixed(1) : 0;
    pollutant_comparison[col] = { recent_24h: r24, past_7d: p7, prev_week: pw, pct_change_vs_7d: pct };
  });

  const dailyMap = {};
  aqiRows.forEach((row, i) => {
    const date = row.time.slice(0, 10);
    if (!dailyMap[date]) dailyMap[date] = { aqi: [], pm25: [], pm10: [] };
    if (row.value !== null) dailyMap[date].aqi.push(row.value);
    if (series["pm2_5"][i]?.value !== null) dailyMap[date].pm25.push(series["pm2_5"][i].value);
    if (series["pm10"][i]?.value !== null) dailyMap[date].pm10.push(series["pm10"][i].value);
  });
  const daily_trend = Object.keys(dailyMap).sort().slice(-14).map(date => {
    const u = mean(dailyMap[date].aqi);
    const t = getTier(u);
    return { date, us_aqi: u, pm2_5: mean(dailyMap[date].pm25), pm10: mean(dailyMap[date].pm10), tier: t.label, color: t.color };
  });

  const hourBuckets = Array.from({ length: 24 }, () => ({ pm25: [], no2: [], o3: [], aqi: [] }));
  aqiRows.forEach((row, i) => {
    const hr = parseInt(row.time.slice(11, 13), 10);
    if (!isNaN(hr) && hr >= 0 && hr < 24) {
      if (series["pm2_5"][i]?.value !== null) hourBuckets[hr].pm25.push(series["pm2_5"][i].value);
      if (series["no2"][i]?.value !== null) hourBuckets[hr].no2.push(series["no2"][i].value);
      if (series["o3"][i]?.value !== null) hourBuckets[hr].o3.push(series["o3"][i].value);
      if (row.value !== null) hourBuckets[hr].aqi.push(row.value);
    }
  });
  const hourly_pattern = hourBuckets.map((b, hr) => ({
    hour: `${String(hr).padStart(2, "0")}:00`,
    pm2_5: mean(b.pm25),
    no2: mean(b.no2),
    o3: mean(b.o3),
    us_aqi: mean(b.aqi)
  }));

  const whoLimits = [
    ["pm2_5", "PM2.5", 15], ["pm10", "PM10", 45], ["no2", "NO₂", 25],
    ["so2", "SO₂", 40], ["o3", "O₃", 100], ["co", "CO", 4000]
  ];
  const who_profile = whoLimits.map(([col, label, limit]) => {
    const r24 = pollutant_comparison[col].recent_24h;
    const p14 = mean(series[col].map(d => d.value));
    return {
      pollutant: label,
      recent_pct: +((r24 / limit) * 100).toFixed(1),
      baseline_pct: +((p14 / limit) * 100).toFixed(1),
      recent_val: r24,
      limit
    };
  });

  const counts = {};
  const colors = {};
  let totalValid = 0;
  aqiRows.forEach(r => {
    if (r.value !== null && !isNaN(r.value)) {
      const t = getTier(r.value);
      counts[t.label] = (counts[t.label] || 0) + 1;
      colors[t.label] = t.color;
      totalValid++;
    }
  });
  const tier_breakdown = Object.keys(counts).map(label => ({
    label,
    hours: counts[label],
    pct: +((counts[label] / Math.max(totalValid, 1)) * 100).toFixed(1),
    color: colors[label]
  }));

  return {
    has_data: true,
    total_observed_hours: aqiRows.length,
    pollutant_comparison,
    daily_trend,
    hourly_pattern,
    who_profile,
    tier_breakdown
  };
}

function renderPollutantComparisonBar(comp) {
  const canvas = document.getElementById("chart-viz-pollutant-bars");
  if (!canvas || !comp) return;

  const keys = ["pm2_5", "pm10", "no2", "so2", "o3", "co"];
  const labels = ["PM2.5", "PM10", "NO₂", "SO₂", "O₃", "CO (×10)"];

  const recent24 = keys.map(k => k === "co" ? +(comp[k].recent_24h / 10).toFixed(1) : comp[k].recent_24h);
  const past7d = keys.map(k => k === "co" ? +(comp[k].past_7d / 10).toFixed(1) : comp[k].past_7d);
  const prevWeek = keys.map(k => k === "co" ? +(comp[k].prev_week / 10).toFixed(1) : comp[k].prev_week);

  // Populate compact % change pills vs 7-day average
  const pillsEl = document.getElementById("analytics-delta-pills");
  if (pillsEl) {
    const shortNames = { pm2_5: "PM2.5", pm10: "PM10", no2: "NO₂", so2: "SO₂", o3: "O₃", co: "CO" };
    pillsEl.innerHTML = keys.map(k => {
      const pct = comp[k].pct_change_vs_7d;
      const isUp = pct > 0;
      const cls = isUp
        ? "bg-rose-50 text-rose-700 border-rose-200"
        : "bg-emerald-50 text-emerald-700 border-emerald-200";
      const sign = isUp ? "+" : "";
      return `<span class="px-2 py-0.5 rounded-full border font-mono-telemetry font-bold ${cls}">${shortNames[k]} ${sign}${pct}%</span>`;
    }).join("");
  }

  if (currentChartInstances["vizPollutantBars"]) {
    currentChartInstances["vizPollutantBars"].destroy();
  }

  currentChartInstances["vizPollutantBars"] = new Chart(canvas.getContext("2d"), {
    type: "bar",
    data: {
      labels,
      datasets: [
        {
          label: "Last 24 Hours",
          data: recent24,
          backgroundColor: "#0284c7",
          borderRadius: 6,
          barPercentage: 0.72,
          categoryPercentage: 0.72
        },
        {
          label: "Past 7-Day Avg",
          data: past7d,
          backgroundColor: "#38bdf8",
          borderRadius: 6,
          barPercentage: 0.72,
          categoryPercentage: 0.72
        },
        {
          label: "Prior Week Avg",
          data: prevWeek,
          backgroundColor: "#cbd5e1",
          borderRadius: 6,
          barPercentage: 0.72,
          categoryPercentage: 0.72
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      interaction: { mode: "index", intersect: false },
      plugins: {
        legend: {
          position: "top",
          align: "end",
          labels: { usePointStyle: true, boxWidth: 8, font: { size: 11, family: "'Plus Jakarta Sans', sans-serif", weight: "600" } }
        },
        tooltip: {
          callbacks: {
            label: (ctx) => {
              const key = keys[ctx.dataIndex];
              const rawVal = key === "co" ? (ctx.parsed.y * 10).toFixed(1) : ctx.parsed.y;
              return `${ctx.dataset.label}: ${rawVal} µg/m³`;
            }
          }
        }
      },
      scales: {
        x: { grid: { display: false }, ticks: { font: { size: 11, weight: "700", family: "'Plus Jakarta Sans', sans-serif" } } },
        y: {
          beginAtZero: true,
          grid: { color: "rgba(186, 230, 253, 0.45)" },
          ticks: { font: { size: 10, family: "'JetBrains Mono', monospace" } },
          title: { display: true, text: "Concentration (µg/m³, CO ÷ 10)", font: { size: 10, weight: "600" }, color: "#64748b" }
        }
      }
    }
  });
}

function renderDailyTrendChart(daily) {
  const canvas = document.getElementById("chart-viz-daily-trend");
  if (!canvas || !daily) return;

  if (currentChartInstances["vizDailyTrend"]) {
    currentChartInstances["vizDailyTrend"].destroy();
  }

  const labels = daily.map(d => d.date.slice(5));
  const aqiVals = daily.map(d => d.us_aqi);
  const pm25Vals = daily.map(d => d.pm2_5);
  const barColors = daily.map(d => d.color);

  currentChartInstances["vizDailyTrend"] = new Chart(canvas.getContext("2d"), {
    type: "bar",
    data: {
      labels,
      datasets: [
        {
          label: "Daily Avg US AQI",
          data: aqiVals,
          backgroundColor: barColors,
          borderRadius: 6,
          order: 2
        },
        {
          label: "PM2.5 (µg/m³)",
          data: pm25Vals,
          type: "line",
          borderColor: "#0f172a",
          backgroundColor: "rgba(15, 23, 42, 0.08)",
          borderWidth: 2.5,
          pointRadius: 3,
          pointBackgroundColor: "#ffffff",
          pointBorderColor: "#0f172a",
          tension: 0.35,
          order: 1
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      interaction: { mode: "index", intersect: false },
      plugins: {
        legend: {
          position: "top",
          align: "end",
          labels: { usePointStyle: true, boxWidth: 8, font: { size: 11, family: "'Plus Jakarta Sans', sans-serif", weight: "600" } }
        }
      },
      scales: {
        x: { grid: { display: false }, ticks: { font: { size: 10, family: "'JetBrains Mono', monospace" } } },
        y: { beginAtZero: true, grid: { color: "rgba(186, 230, 253, 0.45)" }, ticks: { font: { size: 10, family: "'JetBrains Mono', monospace" } } }
      }
    }
  });
}

function renderTierDoughnutChart(tiers) {
  const canvas = document.getElementById("chart-viz-tier-doughnut");
  if (!canvas || !tiers) return;

  const healthyPct = tiers
    .filter(t => t.label === "Good" || t.label === "Moderate")
    .reduce((sum, t) => sum + t.pct, 0);
  const pctEl = document.getElementById("viz-healthy-pct");
  if (pctEl) pctEl.innerText = `${Math.round(healthyPct)}%`;

  if (currentChartInstances["vizTierDoughnut"]) {
    currentChartInstances["vizTierDoughnut"].destroy();
  }

  currentChartInstances["vizTierDoughnut"] = new Chart(canvas.getContext("2d"), {
    type: "doughnut",
    data: {
      labels: tiers.map(t => t.label),
      datasets: [{
        data: tiers.map(t => t.hours),
        backgroundColor: tiers.map(t => t.color),
        borderColor: "#ffffff",
        borderWidth: 2,
        hoverOffset: 6
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      cutout: "66%",
      plugins: {
        legend: {
          position: "bottom",
          labels: { usePointStyle: true, boxWidth: 8, padding: 10, font: { size: 10, family: "'Plus Jakarta Sans', sans-serif", weight: "600" } }
        },
        tooltip: {
          callbacks: {
            label: (ctx) => {
              const item = tiers[ctx.dataIndex];
              return `${item.label}: ${item.hours} hrs (${item.pct}%)`;
            }
          }
        }
      }
    }
  });
}

function renderDiurnalRhythmChart(hourly) {
  const canvas = document.getElementById("chart-viz-diurnal");
  if (!canvas || !hourly) return;

  if (currentChartInstances["vizDiurnal"]) {
    currentChartInstances["vizDiurnal"].destroy();
  }

  currentChartInstances["vizDiurnal"] = new Chart(canvas.getContext("2d"), {
    type: "line",
    data: {
      labels: hourly.map(h => h.hour),
      datasets: [
        {
          label: "PM2.5 (µg/m³)",
          data: hourly.map(h => h.pm2_5),
          borderColor: "#0284c7",
          backgroundColor: "rgba(2, 132, 199, 0.12)",
          fill: true,
          borderWidth: 2.5,
          tension: 0.4,
          pointRadius: 0
        },
        {
          label: "NO₂ Traffic (µg/m³)",
          data: hourly.map(h => h.no2),
          borderColor: "#f59e0b",
          backgroundColor: "rgba(245, 158, 11, 0.08)",
          fill: true,
          borderWidth: 2.2,
          tension: 0.4,
          pointRadius: 0
        },
        {
          label: "O₃ Ozone (µg/m³)",
          data: hourly.map(h => h.o3),
          borderColor: "#06b6d4",
          borderDash: [4, 4],
          borderWidth: 2.2,
          tension: 0.4,
          pointRadius: 0
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      interaction: { mode: "index", intersect: false },
      plugins: {
        legend: {
          position: "top",
          align: "end",
          labels: { usePointStyle: true, boxWidth: 8, font: { size: 11, family: "'Plus Jakarta Sans', sans-serif", weight: "600" } }
        }
      },
      scales: {
        x: { grid: { display: false }, ticks: { maxTicksLimit: 8, font: { size: 10, family: "'JetBrains Mono', monospace" } } },
        y: { beginAtZero: true, grid: { color: "rgba(186, 230, 253, 0.45)" }, ticks: { font: { size: 10, family: "'JetBrains Mono', monospace" } } }
      }
    }
  });
}

function renderWhoRadarChart(profile) {
  const canvas = document.getElementById("chart-viz-who-radar");
  if (!canvas || !profile) return;

  if (currentChartInstances["vizWhoRadar"]) {
    currentChartInstances["vizWhoRadar"].destroy();
  }

  currentChartInstances["vizWhoRadar"] = new Chart(canvas.getContext("2d"), {
    type: "radar",
    data: {
      labels: profile.map(p => p.pollutant),
      datasets: [
        {
          label: "Last 24h (% of WHO Limit)",
          data: profile.map(p => p.recent_pct),
          borderColor: "#0284c7",
          backgroundColor: "rgba(2, 132, 199, 0.20)",
          borderWidth: 2.5,
          pointBackgroundColor: "#0284c7"
        },
        {
          label: "14-Day Avg (% of WHO Limit)",
          data: profile.map(p => p.baseline_pct),
          borderColor: "#8b5cf6",
          backgroundColor: "rgba(139, 92, 246, 0.12)",
          borderWidth: 2,
          pointBackgroundColor: "#8b5cf6"
        },
        {
          label: "WHO Safe Limit (100%)",
          data: profile.map(() => 100),
          borderColor: "#10b981",
          backgroundColor: "transparent",
          borderDash: [5, 5],
          borderWidth: 1.8,
          pointRadius: 0
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: {
          position: "top",
          labels: { usePointStyle: true, boxWidth: 8, font: { size: 10, family: "'Plus Jakarta Sans', sans-serif", weight: "600" } }
        },
        tooltip: {
          callbacks: {
            label: (ctx) => `${ctx.dataset.label}: ${ctx.parsed.r}%`
          }
        }
      },
      scales: {
        r: {
          beginAtZero: true,
          grid: { color: "rgba(186, 230, 253, 0.6)" },
          angleLines: { color: "rgba(186, 230, 253, 0.6)" },
          pointLabels: { font: { size: 11, weight: "700", family: "'Plus Jakarta Sans', sans-serif" }, color: "#334155" },
          ticks: { backdropColor: "transparent", font: { size: 9, family: "'JetBrains Mono', monospace" } }
        }
      }
    }
  });
}

// -------------------------------------------------------------
// 11. INTERACTIVE WHAT-IF PREDICTION SIMULATOR
// -------------------------------------------------------------
async function onConsumerSimulatorChange() {
  const pm25 = parseFloat(document.getElementById("c-sim-pm25").value);
  const pm10 = parseFloat(document.getElementById("c-sim-pm10").value);
  const no2 = parseFloat(document.getElementById("c-sim-no2").value);

  document.getElementById("c-sim-pm25-val").innerText = `${pm25}`;
  document.getElementById("c-sim-pm10-val").innerText = `${pm10}`;
  document.getElementById("c-sim-no2-val").innerText = `${no2}`;

  try {
    const res = await fetch(`${API_BASE}/api/mining/predict-sample`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ pm2_5: pm25, pm10: pm10, no2: no2, so2: 12.0, co: 800.0, o3: 35.0 })
    });
    const pred = await res.json();

    const tierEl = document.getElementById("c-sim-result-tier");
    tierEl.innerText = pred.predicted_category;
    tierEl.style.color = pred.color;

    const descEl = document.getElementById("c-sim-result-desc");
    descEl.innerText = getConsumerAdvisory(pred.predicted_category).summary;

    const box = document.getElementById("c-sim-result-box");
    box.style.borderColor = `${pred.color}40`;
    box.style.backgroundColor = `${pred.color}10`;

    const probs = Object.entries(pred.probabilities).filter(([_, v]) => v > 0).map(([k, v]) => `${k}: ${v}%`).join(" | ");
    document.getElementById("c-sim-result-probs").innerText = probs ? `Confidence: ${probs}` : "";
  } catch (err) {
    console.error("Consumer simulator error:", err);
  }
}

async function triggerIngestCurrentCity() {
  if (!activeCityId) return;
  const btn = document.getElementById("btn-fetch-live");
  btn.classList.add("animate-spin");
  try {
    const res = await fetch(`${API_BASE}/api/ingest/city/${activeCityId}`, { method: "POST" });
    const data = await res.json();
    showToast(`Updated live satellite air reading for ${data.city_name}!`, "success");
    await loadOverview();
    await renderConsumerTrajectory();
    await renderConsumerAnalytics();
    await loadStats();
  } catch (e) {
    showToast("API fetch error: " + e, "error");
  } finally {
    btn.classList.remove("animate-spin");
  }
}

// -------------------------------------------------------------
// 12. DEV / VIVA MODE (ACADEMIC DATA MINING LAB)
// -------------------------------------------------------------
function switchDevTab(tabId) {
  const tabs = [
    "dev-overview", "dev-preprocessing", "dev-clustering",
    "dev-classification", "dev-association", "dev-trends", "dev-reports"
  ];
  tabs.forEach(t => {
    const el = document.getElementById(`dev-view-${t}`);
    const btn = document.getElementById(`dev-tab-btn-${t}`);
    if (el) el.classList.add("hidden");
    if (btn) {
      btn.classList.remove("bg-slate-800", "text-white");
      btn.classList.add("text-slate-400");
    }
  });

  const targetEl = document.getElementById(`dev-view-${tabId}`);
  const targetBtn = document.getElementById(`dev-tab-btn-${tabId}`);
  if (targetEl) targetEl.classList.remove("hidden");
  if (targetBtn) {
    targetBtn.classList.add("bg-slate-800", "text-white");
    targetBtn.classList.remove("text-slate-400");
  }

  if (tabId === "dev-overview") loadStats();
  else if (tabId === "dev-preprocessing") runPreprocessingAudit();
  else if (tabId === "dev-clustering") runKMeans();
  else if (tabId === "dev-classification") runDecisionTree();
  else if (tabId === "dev-association") runApriori();
  else if (tabId === "dev-trends") runRegression();

  if (window.lucide) lucide.createIcons();
}

function renderDevComparisonChart(cities) {
  const canvas = document.getElementById("chart-dev-comparison");
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  if (currentChartInstances["devComparison"]) currentChartInstances["devComparison"].destroy();

  currentChartInstances["devComparison"] = new Chart(ctx, {
    type: "bar",
    data: {
      labels: cities.map(c => c.city_name),
      datasets: [{
        label: "US AQI Ground Truth",
        data: cities.map(c => c.us_aqi),
        backgroundColor: cities.map(c => c.color),
        borderRadius: 8
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { display: false } },
      scales: {
        y: { beginAtZero: true, grid: { color: "rgba(226, 232, 240, 0.6)" }, ticks: { font: { family: "'JetBrains Mono', monospace" } } },
        x: { grid: { display: false }, ticks: { font: { family: "'Plus Jakarta Sans', sans-serif" } } }
      }
    }
  });
}

async function runPreprocessingAudit() {
  try {
    const res = await fetch(`${API_BASE}/api/preprocessing`);
    const data = await res.json();
    const tbody = document.getElementById("dev-prep-tbody");
    tbody.innerHTML = "";
    for (const [feat, info] of Object.entries(data.report.outliers_detected)) {
      const tr = document.createElement("tr");
      tr.innerHTML = `
        <td class="p-3 font-semibold uppercase text-slate-800">${feat}</td>
        <td class="p-3 text-amber-600 font-bold">${info.count}</td>
        <td class="p-3">${info.lower_bound}</td>
        <td class="p-3 font-medium">${info.upper_bound}</td>
      `;
      tbody.appendChild(tr);
    }
    showToast("Loaded Preprocessing Audit metrics", "info");
  } catch (e) {
    console.error("Prep audit error:", e);
  }
}

async function runKMeans() {
  const k = parseInt(document.getElementById("dev-input-k")?.value || 4);
  try {
    const res = await fetch(`${API_BASE}/api/mining/kmeans`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ k: k })
    });
    const data = await res.json();

    const pcaTrace = {
      x: data.pca_points.map(p => p.x),
      y: data.pca_points.map(p => p.y),
      mode: "markers",
      type: "scatter",
      text: data.pca_points.map(p => `${p.city}<br>Cluster: ${p.cluster}<br>AQI: ${p.us_aqi}`),
      marker: { color: data.pca_points.map(p => p.cluster), colorscale: "Viridis", size: 7 }
    };
    Plotly.newPlot("chart-dev-pca", [pcaTrace], {
      margin: { l: 40, r: 20, t: 20, b: 40 },
      xaxis: { title: "Principal Component 1" },
      yaxis: { title: "Principal Component 2" },
      plot_bgcolor: "#ffffff"
    }, { responsive: true });

    const container = document.getElementById("dev-km-archetypes");
    container.innerHTML = "";
    data.cluster_summaries.forEach(c => {
      const d = document.createElement("div");
      d.className = "p-3 rounded-xl bg-slate-50 border border-slate-200 flex justify-between items-center";
      d.innerHTML = `<strong>Cluster ${c.cluster}: ${c.archetype}</strong> <span class="text-slate-500 font-mono text-xs font-semibold">${c.count} samples (${c.percentage}%)</span>`;
      container.appendChild(d);
    });
    showToast(`K-Means computed with k=${k}`, "success");
  } catch (e) {
    console.error("K-Means error:", e);
  }
}

async function runDecisionTree() {
  try {
    const res = await fetch(`${API_BASE}/api/mining/decision-tree`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ max_depth: 4, criterion: "gini" })
    });
    const data = await res.json();

    document.getElementById("dev-dt-acc").innerText = `${data.accuracy}%`;
    document.getElementById("dev-dt-prec").innerText = `${data.precision}%`;
    document.getElementById("dev-dt-rec").innerText = `${data.recall}%`;
    document.getElementById("dev-dt-f1").innerText = `${data.f1_score}%`;

    const cmTrace = {
      z: data.confusion_matrix,
      x: data.confusion_matrix_labels,
      y: data.confusion_matrix_labels,
      type: "heatmap",
      colorscale: "Blues"
    };
    Plotly.newPlot("chart-dev-cm", [cmTrace], { margin: { l: 60, r: 20, t: 20, b: 60 } }, { responsive: true });

    const canvas = document.getElementById("chart-dev-importance");
    if (canvas) {
      const ctx = canvas.getContext("2d");
      if (currentChartInstances["devImportance"]) currentChartInstances["devImportance"].destroy();
      currentChartInstances["devImportance"] = new Chart(ctx, {
        type: "bar",
        data: {
          labels: Object.keys(data.feature_importances).map(f => f.toUpperCase()),
          datasets: [{ data: Object.values(data.feature_importances), backgroundColor: "#0284c7", borderRadius: 6 }]
        },
        options: {
          indexAxis: "y",
          responsive: true,
          maintainAspectRatio: false,
          plugins: { legend: { display: false } },
          scales: { x: { beginAtZero: true }, y: { grid: { display: false } } }
        }
      });
    }
    showToast("Trained Decision Tree model", "success");
  } catch (e) {
    console.error("DT error:", e);
  }
}

async function runApriori() {
  try {
    const res = await fetch(`${API_BASE}/api/mining/apriori`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ min_support: 0.10, min_confidence: 0.50, min_lift: 1.0 })
    });
    const data = await res.json();

    const tbody = document.getElementById("dev-apriori-tbody");
    tbody.innerHTML = "";
    data.rules.slice(0, 15).forEach(r => {
      const tr = document.createElement("tr");
      tr.innerHTML = `
        <td class="p-3 font-semibold text-slate-800">${r.antecedents}</td>
        <td class="p-3 text-sky-700 font-semibold">${r.consequents}</td>
        <td class="p-3">${r.support}%</td>
        <td class="p-3">${r.confidence}%</td>
        <td class="p-3 font-bold text-emerald-600">${r.lift}x</td>
      `;
      tbody.appendChild(tr);
    });
    showToast(`Discovered ${data.rules.length} association rules`, "success");
  } catch (e) {
    console.error("Apriori error:", e);
  }
}

async function runRegression() {
  if (!activeCityId) return;
  try {
    const res = await fetch(`${API_BASE}/api/mining/regression`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ city_id: activeCityId, pollutant: "pm2_5", forecast_hours: 24 })
    });
    const data = await res.json();

    document.getElementById("dev-reg-status").innerText = data.trend_status;
    document.getElementById("dev-reg-drift").innerText = `${data.change_per_day > 0 ? "+" : ""}${data.change_per_day}/day`;
    document.getElementById("dev-reg-mae").innerText = data.mae;
    document.getElementById("dev-reg-rmse").innerText = data.rmse;

    const canvas = document.getElementById("chart-dev-regression");
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (currentChartInstances["devRegression"]) currentChartInstances["devRegression"].destroy();

    const labels = [
      ...data.history.map(d => d.time.slice(5, 16).replace("T", " ")),
      ...data.extrapolation.map(d => d.time.slice(5, 16).replace("T", " "))
    ];
    const actuals = [...data.history.map(d => d.actual), ...Array(data.extrapolation.length).fill(null)];
    const fitted = [...data.history.map(d => d.fitted), ...Array(data.extrapolation.length).fill(null)];
    const fut = [...Array(data.history.length).fill(null), ...data.extrapolation.map(d => d.predicted)];

    currentChartInstances["devRegression"] = new Chart(ctx, {
      type: "line",
      data: {
        labels: labels,
        datasets: [
          { label: "Actual Readings", data: actuals, borderColor: "#0f172a", pointRadius: 1.5, showLine: false },
          { label: "OLS Linear Fit", data: fitted, borderColor: "#0284c7", borderWidth: 2.5, pointRadius: 0 },
          { label: "Extrapolated Trend", data: fut, borderColor: "#ef4444", borderDash: [4, 4], borderWidth: 2.5, pointRadius: 0 }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { position: "top" } },
        scales: { x: { ticks: { maxTicksLimit: 10 } } }
      }
    });
    showToast("OLS Regression line fitted", "info");
  } catch (e) {
    console.error("Regression error:", e);
  }
}

async function generateReport() {
  try {
    const res = await fetch(`${API_BASE}/api/report`);
    const data = await res.json();
    document.getElementById("dev-report-output").value = data.report;
    showToast("Compiled academic defense report", "success");
  } catch (e) {
    showToast("Report error: " + e, "error");
  }
}
