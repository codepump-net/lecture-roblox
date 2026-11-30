(function () {
  'use strict';
  var content = window.LECTURE_CONTENT;
  if (!content || !content.ko || !content.en) throw new Error('Missing lecture content');
  window.WEB_DECK_CONFIG = {
    brand: '로블록스 크리에이터 양성 기술교육',
    brandKey: 'course_title',
    homeHref: '../../',
    locales: ['ko', 'en'],
    defaultLocale: 'ko',
    storageKey: 'lectureRoblox.webDeck.language',
    messages: {
      ko: Object.assign({course_title: '로블록스 크리에이터 양성 기술교육'}, content.ko),
      en: Object.assign({course_title: 'Roblox Creator Training'}, content.en)
    }
  };
})();
