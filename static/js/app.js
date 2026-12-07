const menuToggle = document.getElementById('menuToggle');
const navLinks = document.getElementById('navLinks');
menuToggle?.addEventListener('click', () => navLinks.classList.toggle('open'));

const languageToggle = document.getElementById('languageToggle');
let currentLanguage = localStorage.getItem('sanjeevani-language') || 'en';
function applyLanguage() {
  document.querySelectorAll('[data-en][data-mr]').forEach(el => {
    el.textContent = el.dataset[currentLanguage];
  });
  if (languageToggle) languageToggle.textContent = currentLanguage === 'en' ? 'मराठी' : 'English';
  document.documentElement.lang = currentLanguage === 'en' ? 'en' : 'mr';
}
languageToggle?.addEventListener('click', () => {
  currentLanguage = currentLanguage === 'en' ? 'mr' : 'en';
  localStorage.setItem('sanjeevani-language', currentLanguage);
  applyLanguage();
});
applyLanguage();
