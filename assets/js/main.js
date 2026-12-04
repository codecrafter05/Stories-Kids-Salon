/* Stories Kids Salon - Homepage script
   - Language switch (English / Arabic) with RTL
   - Services dropdown and mobile menu
   - Reviews slider
   - Gallery lightbox
*/

const translations = {
  en: {
    topAddress: 'My Town Center, Z23 · Mohamed Bin Zayed City, Abu Dhabi',
    topHours: 'Open daily · [OPENING HOURS]',
    navHome: 'Home', navServices: 'Services', navAbout: 'About Us', navBlogs: 'Blogs', navContact: 'Contact Us',
    book: 'Book Appointment', explore: 'Explore Services', heroBadge: 'Loved by parents on Fresha',
    h1a: 'Kids', h1b: 'Salon', h1c: 'in Abu Dhabi',
    heroText: 'Happy haircuts, tiny nails and gentle hair care for boys and girls, in a bright, playful salon where every visit feels like a new story.',
    bubble: 'Hi! I’m Storybook. Ready for your new look?',
    trust1Title: '4.8/5 on Fresha', trust1Text: 'Rated by real parents',
    trust2Title: 'Kid-friendly setting', trust2Text: 'Colourful, calm and fun',
    trust3Title: 'Parking available', trust3Text: 'Right at My Town Center',
    svcEyebrow: 'What we do', svcTitle: 'Our Services',
    svcText: 'Pick a service, see what’s included, and book the time that suits your family.', view: 'View services',
    svc1Name: 'Boys’ Hair', svc1Text: 'Haircuts and trims in a relaxed chair, from the first cut to a sharp school style.',
    svc2Name: 'Girls’ Hair', svc2Text: 'Cuts, styling and party hairdos with a gentle, patient touch.',
    svc3Name: 'Girls’ Nails', svc3Text: 'Little manicures and fun colours with kid-friendly products.',
    svc4Name: 'Girls’ Hair Treatments', svc4Text: 'Gentle treatments that leave hair soft, healthy and shiny.',
    whoTitle: 'Made for little ones',
    whoText: 'From the very first haircut to confident school-age styles, our team adapts every visit to your child.',
    who1Age: '3 months +', who1Title: 'First haircut', who1Text: 'A special moment we keep calm and fun for baby and parents.',
    who2Age: 'Boys', who2Title: 'Confident styles', who2Text: 'Neat, modern cuts that suit every age.',
    who3Age: 'Girls', who3Title: 'Hair & nails', who3Text: 'Cuts, hairdos, nails and gentle treatments.',
    galEyebrow: 'Take a peek', galTitle: 'Inside the salon',
    whyEyebrow: 'Why parents choose us', whyTitle: 'Why Stories Kids Salon',
    whyText: 'We keep visits calm for children and simple for parents: clean tools, kind hands and clear communication from start to finish.',
    why1Title: 'Kind, patient team', why1Text: 'Stylists who know how to make children feel safe and smiling.',
    why2Title: 'Natural products', why2Text: 'Gentle products chosen for children’s hair and skin.',
    why3Title: 'Clean & sterilised', why3Text: 'Sterilised tools and a spotless space, every visit.',
    why4Title: 'Parents in the loop', why4Text: 'We agree the look with you before we start.',
    revTitle: 'Happy families', viaFresha: 'Review on Fresha', moreReviews: 'Read more reviews',
    bookEyebrow: 'Easy booking', bookTitle: 'Book in 3 simple steps',
    step1N: '1', step1Title: 'Choose a service', step1Text: 'Hair, nails or a treatment.',
    step2N: '2', step2Title: 'Pick a time', step2Text: 'Choose the day and time on Fresha.',
    step3N: '3', step3Title: 'See you soon', step3Text: 'Get your confirmation right away.',
    bookFresha: 'Book on Fresha', bookNote: 'Your appointment is confirmed through the Fresha booking platform.',
    visitTitle: 'Find us in Mohamed Bin Zayed City',
    address: 'My Town Center, Z23, Mohamed Bin Zayed City, Abu Dhabi', hours: '[OPENING HOURS]',
    directions: 'Get Directions', mapPin: 'Stories Kids Salon',
    blogEyebrow: 'Tips for parents', blogTitle: 'From our blog', allArticles: 'All articles', read: 'Read article',
    blog1Tag: 'First haircut', blog1Title: 'How to prepare your child for their first haircut', blog1Text: 'Simple steps that turn nerves into fun.',
    blog2Tag: 'Hair care', blog2Title: 'An easy care routine for curly kids’ hair', blog2Text: 'Everyday tips for healthy curls.',
    blog3Tag: 'Tips', blog3Title: 'How often should kids get a haircut?', blog3Text: 'A quick guide by age and hair type.',
    footAbout: 'A children’s salon in Abu Dhabi where kind service and quality care help every child feel confident.',
    footVisit: 'Visit us', footFollow: 'Follow us', privacy: 'Privacy Policy', terms: 'Terms & Conditions'
  },
  ar: {
    topAddress: 'ماي تاون سنتر، Z23 · مدينة محمد بن زايد، أبوظبي',
    topHours: 'مفتوح يوميًا · [ساعات العمل]',
    navHome: 'الرئيسية', navServices: 'الخدمات', navAbout: 'من نحن', navBlogs: 'المدونة', navContact: 'تواصل معنا',
    book: 'احجز موعدك', explore: 'تعرّف على الخدمات', heroBadge: 'محبوب من الأهالي على Fresha',
    h1a: 'صالون', h1b: 'أطفال', h1c: 'في أبوظبي',
    heroText: 'قصّات سعيدة وعناية لطيفة بالشعر والأظافر للأولاد والبنات، في صالون مليء بالألوان والمرح، كل زيارة فيه حكاية جديدة.',
    bubble: 'مرحبًا! أنا ستوري بوك. جاهز لإطلالتك الجديدة؟',
    trust1Title: '٤.٨ من ٥ على Fresha', trust1Text: 'تقييمات حقيقية من الأهالي',
    trust2Title: 'مكان مناسب للأطفال', trust2Text: 'ألوان، مرح، وراحة تامة',
    trust3Title: 'مواقف متوفرة', trust3Text: 'في ماي تاون سنتر',
    svcEyebrow: 'ماذا نقدّم', svcTitle: 'خدماتنا',
    svcText: 'اختر الخدمة، تعرّف على تفاصيلها، واحجز الوقت المناسب لعائلتك.', view: 'عرض الخدمات',
    svc1Name: 'قص شعر الأولاد', svc1Text: 'قصّات وتهذيب بأسلوب مريح، من أول قصة إلى ستايل المدرسة.',
    svc2Name: 'شعر البنات', svc2Text: 'قص وتصفيف وتسريحات للمناسبات بلمسة ناعمة.',
    svc3Name: 'أظافر البنات', svc3Text: 'عناية بالأظافر وألوان مرحة بمنتجات مناسبة للأطفال.',
    svc4Name: 'علاجات شعر البنات', svc4Text: 'علاجات لطيفة تمنح الشعر نعومة ولمعانًا.',
    whoTitle: 'مصمَّم للصغار',
    whoText: 'من أول قصة شعر إلى إطلالات المدرسة، يتعامل فريقنا مع كل طفل بما يناسبه.',
    who1Age: 'من ٣ أشهر', who1Title: 'أول قصة شعر', who1Text: 'لحظة مميزة نجعلها هادئة وممتعة للطفل والأهل.',
    who2Age: 'الأولاد', who2Title: 'ستايل واثق', who2Text: 'قصّات عصرية ومرتبة تناسب كل عمر.',
    who3Age: 'البنات', who3Title: 'شعر وأظافر', who3Text: 'قص، تسريحات، أظافر وعلاجات لطيفة.',
    galEyebrow: 'ألقِ نظرة', galTitle: 'داخل الصالون',
    whyEyebrow: 'لماذا يختارنا الأهالي', whyTitle: 'لماذا ستوريز؟',
    whyText: 'نجعل الزيارة هادئة للطفل وسهلة للأهل: أدوات معقّمة، أيادٍ لطيفة، وتواصل واضح من البداية للنهاية.',
    why1Title: 'أيادٍ لطيفة', why1Text: 'فريق يعرف كيف يطمئن الطفل ويجعله يبتسم.',
    why2Title: 'منتجات طبيعية', why2Text: 'نختار منتجات لطيفة تناسب بشرة وشعر الأطفال.',
    why3Title: 'نظافة وتعقيم', why3Text: 'أدوات معقّمة ومكان نظيف في كل زيارة.',
    why4Title: 'تواصل مع الأهل', why4Text: 'نتفق معكم على الستايل قبل البدء.',
    revTitle: 'عائلات سعيدة', viaFresha: 'تقييم على Fresha', moreReviews: 'اقرأ المزيد من التقييمات',
    bookEyebrow: 'حجز سهل', bookTitle: 'احجز في ٣ خطوات',
    step1N: '١', step1Title: 'اختر الخدمة', step1Text: 'شعر، أظافر أو علاج.',
    step2N: '٢', step2Title: 'اختر الوقت', step2Text: 'اختر اليوم والوقت على Fresha.',
    step3N: '٣', step3Title: 'نراكم قريبًا', step3Text: 'يصلك تأكيد الموعد فورًا.',
    bookFresha: 'احجز عبر Fresha', bookNote: 'يتم تأكيد موعدك عبر منصة الحجز Fresha.',
    visitTitle: 'زورونا في مدينة محمد بن زايد',
    address: 'ماي تاون سنتر، Z23، مدينة محمد بن زايد، أبوظبي', hours: '[ساعات العمل]',
    directions: 'احصل على الاتجاهات', mapPin: 'صالون ستوريز للأطفال',
    blogEyebrow: 'نصائح للأهل', blogTitle: 'من مدونتنا', allArticles: 'كل المقالات', read: 'اقرأ المقال',
    blog1Tag: 'أول قصة', blog1Title: 'كيف تجهّز طفلك لأول قصة شعر', blog1Text: 'خطوات بسيطة تجعل التجربة ممتعة.',
    blog2Tag: 'العناية بالشعر', blog2Title: 'روتين سهل لشعر الأطفال المجعّد', blog2Text: 'نصائح يومية لشعر صحي.',
    blog3Tag: 'نصائح', blog3Title: 'كم مرة يحتاج طفلك قص الشعر؟', blog3Text: 'دليل سريع حسب العمر ونوع الشعر.',
    footAbout: 'صالون للأطفال في أبوظبي، خدمة لطيفة وعناية عالية الجودة تمنح كل طفل الثقة بنفسه.',
    footVisit: 'زورونا', footFollow: 'تابعونا', privacy: 'سياسة الخصوصية', terms: 'الشروط والأحكام'
  }
};

/* Demo reviews - replace with real reviews from Fresha before launch */
const reviews = {
  en: [
    { text: 'My son used to be scared of haircuts, now he asks to go to Stories! The team is so patient.', name: 'Sample parent review' },
    { text: 'Clean, colourful and the girls loved their nails. A really easy visit for us as parents.', name: 'Sample parent review' },
    { text: 'My baby’s first haircut was a lovely moment. Thank you for caring about every detail.', name: 'Sample parent review' }
  ],
  ar: [
    { text: 'ابني كان يخاف من قص الشعر، والحين يطلب يروح ستوريز بنفسه! الفريق صبور جدًا.', name: 'تقييم تجريبي' },
    { text: 'المكان نظيف وملوّن والبنات استمتعوا بالأظافر. تجربة مريحة لنا كأهل.', name: 'تقييم تجريبي' },
    { text: 'أول قصة شعر لطفلي كانت لحظة جميلة. شكرًا على الاهتمام بالتفاصيل.', name: 'تقييم تجريبي' }
  ]
};

let currentLang = 'en';
let reviewIndex = 0;

/* ---------- Language ---------- */
function setLanguage(lang) {
  currentLang = lang;
  const dict = translations[lang];
  const isAr = lang === 'ar';

  document.documentElement.lang = lang;
  document.documentElement.dir = isAr ? 'rtl' : 'ltr';

  document.querySelectorAll('[data-i18n]').forEach((el) => {
    const key = el.getAttribute('data-i18n');
    if (dict[key] !== undefined) el.textContent = dict[key];
  });

  document.querySelectorAll('.arrow').forEach((el) => { el.textContent = isAr ? '←' : '→'; });
  document.querySelectorAll('.arrow-prev').forEach((el) => { el.textContent = isAr ? '→' : '←'; });
  document.querySelectorAll('.arrow-next').forEach((el) => { el.textContent = isAr ? '←' : '→'; });

  document.querySelectorAll('.lang-switch button').forEach((btn) => {
    const active = btn.dataset.lang === lang;
    btn.classList.toggle('is-active', active);
    btn.setAttribute('aria-pressed', active ? 'true' : 'false');
  });

  showReview(reviewIndex);
  try { localStorage.setItem('sks-lang', lang); } catch (e) { /* ignore */ }
}

document.querySelectorAll('.lang-switch button').forEach((btn) => {
  btn.addEventListener('click', () => setLanguage(btn.dataset.lang));
});

/* ---------- Services dropdown ---------- */
const dropdown = document.getElementById('servicesDropdown');
const dropdownBtn = dropdown.querySelector('button');
dropdownBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  const open = dropdown.classList.toggle('is-open');
  dropdownBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
});
document.addEventListener('click', (e) => {
  if (!dropdown.contains(e.target)) {
    dropdown.classList.remove('is-open');
    dropdownBtn.setAttribute('aria-expanded', 'false');
  }
});

/* ---------- Mobile menu ---------- */
const menuToggle = document.getElementById('menuToggle');
const nav = document.getElementById('mainNav');
menuToggle.addEventListener('click', () => {
  const open = nav.classList.toggle('is-open');
  menuToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
});
nav.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => {
  nav.classList.remove('is-open');
  menuToggle.setAttribute('aria-expanded', 'false');
}));

/* ---------- Reviews slider ---------- */
const revText = document.getElementById('revText');
const revName = document.getElementById('revName');
const revDots = document.querySelectorAll('#revDots span');

function showReview(i) {
  const list = reviews[currentLang];
  reviewIndex = (i + list.length) % list.length;
  revText.textContent = '“' + list[reviewIndex].text + '”';
  revName.textContent = list[reviewIndex].name;
  revDots.forEach((d, n) => d.classList.toggle('is-active', n === reviewIndex));
}
document.getElementById('revPrev').addEventListener('click', () => showReview(reviewIndex - 1));
document.getElementById('revNext').addEventListener('click', () => showReview(reviewIndex + 1));

/* ---------- Gallery lightbox ---------- */
const lightbox = document.getElementById('lightbox');
const lightboxImg = document.getElementById('lightboxImg');
document.querySelectorAll('.gallery__item').forEach((item) => {
  item.addEventListener('click', () => {
    const img = item.querySelector('img');
    lightboxImg.src = img.src;
    lightboxImg.alt = img.alt;
    lightbox.classList.add('is-open');
  });
});
function closeLightbox() { lightbox.classList.remove('is-open'); }
document.getElementById('lightboxClose').addEventListener('click', closeLightbox);
lightbox.addEventListener('click', (e) => { if (e.target === lightbox) closeLightbox(); });
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeLightbox(); });

/* ---------- Start ---------- */
(function init() {
  let saved = null;
  try { saved = localStorage.getItem('sks-lang'); } catch (e) { /* ignore */ }
  const fromUrl = new URLSearchParams(location.search).get('lang');
  setLanguage(fromUrl === 'ar' || fromUrl === 'en' ? fromUrl : (saved || 'en'));
})();
