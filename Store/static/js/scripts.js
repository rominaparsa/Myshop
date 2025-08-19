// تابع نمایش/عدم نمایش متن کامل درباره ما
function toggleAbout() {
    const fullText = document.getElementById('about-full');
    if (!fullText) return;  // اگر المان وجود نداشت، کاری نکن
    fullText.style.display = fullText.style.display === 'none' ? 'block' : 'none';
}

// اسکرول نرم برای لینک‌های داخلی (href با # شروع میشه)
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({ behavior: 'smooth' });
        }
    });
});
