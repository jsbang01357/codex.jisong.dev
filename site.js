const translations = {
  ko: {
    pageTitle: "코니춘 | MedicalFrame",
    heroLabel: "코니춘 책 소개",
    navAbout: "책 소개",
    navRights: "배포 조건",
    navPdf: "PDF",
    title: "코니춘",
    subtitle: "Codex, 니 이름은 이제부터 춘식이여",
    lead: "AI를 단순한 도구가 아니라 함께 일하는 운영체계로 온보딩하는 법을, 실제 작업 기록과 시행착오를 통해 정리한 무료 교육자료입니다.",
    editionNote: "한국어 원문",
    downloadLabel: "다운로드",
    downloadPdf: "PDF 다운로드",
    viewRights: "배포 조건 보기",
    coverAlt: "Codex, 니 이름은 이제부터 춘식이여 표지",
    aboutTitle: "AI 활용은 프롬프트 묘기가 아니라, 일을 맡기는 구조입니다.",
    aboutBody: "이 책은 침대에 누워 ‘해줘’라고 말하고 싶었던 마음에서 출발해, 프롬프트, 파이프라인, 기록, 검수, 책임의 구조를 하나의 개인 AI 운영체계로 묶어낸 기록입니다.",
    authorLabel: "저자",
    authorValue: "방지송",
    publisherLabel: "제작",
    editorLabel: "편집",
    editorValue: "춘식이",
    formatLabel: "형식",
    formatValue: "A5 PDF 무료 배포판",
    rightsTitle: "무료 배포 · 무단도용 금지",
    rightsBody: "이 자료는 MedicalFrame 교육자료로 무료 배포합니다. 개인 학습과 비영리 교육 목적의 열람 및 공유는 허용하지만, 출처와 권리 고지는 함께 보존해야 합니다.",
    rightsItem1: "저작권 및 배포 명의는 MedicalFrame 대표이사 방지송에게 있습니다.",
    rightsItem2: "무단 전재, 표절, 출처 삭제, 유료 판매, 상업적 재배포를 허용하지 않습니다.",
    rightsItem3: "원문을 수정해 자체 제작 자료처럼 배포하거나 기관 자료로 재포장할 수 없습니다.",
    rightsItem4: "교육 현장에서 사용할 때는 자료명과 MedicalFrame 출처를 함께 표시해 주세요.",
    footerRights: "© 2026 MedicalFrame. 저작권 및 배포 명의: MedicalFrame 대표이사 방지송.",
    downloadPath: "downloads/CNCbook.pdf",
  },
  en: {
    pageTitle: "CNC: Your Name Is Choonsik Now | MedicalFrame",
    heroLabel: "About the CNC book",
    navAbout: "About",
    navRights: "Distribution",
    navPdf: "PDF",
    title: "CNC",
    subtitle: "Codex, Your Name Is Choonsik Now",
    lead: "A free educational book drawn from real work logs and hard-won lessons on onboarding AI not merely as a tool, but as part of a personal operating system.",
    editionNote: "Machine-translated English edition · August 2026",
    downloadLabel: "Downloads",
    downloadPdf: "Download the English PDF",
    viewRights: "View distribution terms",
    coverAlt: "Cover of Codex, Your Name Is Choonsik Now",
    aboutTitle: "Using AI is not a prompt trick. It is a structure for delegating work.",
    aboutBody: "This book begins with the desire to lie in bed and say, ‘Do It for Me.’ It brings prompts, pipelines, records, review, and responsibility together into one personal AI operating system.",
    authorLabel: "Author",
    authorValue: "Jisong Bang",
    publisherLabel: "Published by",
    editorLabel: "Editor",
    editorValue: "Choonsik",
    formatLabel: "Format",
    formatValue: "Free A5 PDF edition",
    rightsTitle: "Free to share · Unauthorized use prohibited",
    rightsBody: "This work is distributed free of charge as a MedicalFrame educational resource. You may read and share it for personal study and nonprofit education, provided that all attribution and rights notices remain intact.",
    rightsItem1: "Copyright and distribution rights belong to Jisong Bang, CEO of MedicalFrame.",
    rightsItem2: "Unauthorized reproduction, plagiarism, removal of attribution, paid sale, and commercial redistribution are prohibited.",
    rightsItem3: "You may not modify the original and distribute it as your own work or repackage it as an institutional publication.",
    rightsItem4: "When using it in an educational setting, display the title and credit MedicalFrame as the source.",
    footerRights: "© 2026 MedicalFrame. Copyright and distribution: Jisong Bang, CEO of MedicalFrame.",
    downloadPath: "downloads/CNCbook.en.pdf",
  },
};

function preferredLanguage() {
  let saved = null;
  try {
    saved = localStorage.getItem("cnc-language");
  } catch {
    // Language detection still works when storage is unavailable.
  }
  if (saved === "ko" || saved === "en") return saved;
  const languages = navigator.languages?.length ? navigator.languages : [navigator.language || "en"];
  return languages.some((language) => language.toLowerCase().startsWith("ko"))
    ? "ko"
    : "en";
}

function setLanguage(language, remember = false) {
  const copy = translations[language] || translations.en;
  document.documentElement.lang = language;
  document.title = copy.pageTitle;

  document.querySelectorAll("[data-i18n]").forEach((element) => {
    element.textContent = copy[element.dataset.i18n];
  });
  document.querySelectorAll("[data-i18n-alt]").forEach((element) => {
    element.alt = copy[element.dataset.i18nAlt];
  });
  document.querySelectorAll("[data-i18n-aria-label]").forEach((element) => {
    element.setAttribute("aria-label", copy[element.dataset.i18nAriaLabel]);
  });
  document.querySelectorAll("[data-download-link]").forEach((element) => {
    element.href = copy.downloadPath;
  });
  document.querySelectorAll("[data-set-lang]").forEach((button) => {
    button.setAttribute("aria-pressed", String(button.dataset.setLang === language));
  });

  if (remember) {
    try {
      localStorage.setItem("cnc-language", language);
    } catch {
      // The current page still switches language when storage is unavailable.
    }
  }
}

document.querySelectorAll("[data-set-lang]").forEach((button) => {
  button.addEventListener("click", () => setLanguage(button.dataset.setLang, true));
});

setLanguage(preferredLanguage());
