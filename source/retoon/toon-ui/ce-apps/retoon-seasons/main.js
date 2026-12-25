// SPDX-License-Identifier: GPL-2.0-or-later
// ReToon CE Seasons, 2026-12-25. All decisions use the display's local date.
'use strict';

// Gregorian computus (Meeus/Jones/Butcher). Compare civil dates, not elapsed
// local hours, because daylight saving can change between the holidays.
function easterSunday(y) {
    const floor = Math.floor, a = y % 19, b = floor(y / 100), c = y % 100;
    const f = floor((b + 8) / 25), g = floor((b - f + 1) / 3);
    const h = (19 * a + b - floor(b / 4) - g + 15) % 30;
    const l = (32 + 2 * (b % 4) + 2 * floor(c / 4) - h - c % 4) % 7;
    const m = floor((a + 11 * h + 22 * l) / 451);
    const n = h + l - 7 * m + 114;
    return Date.UTC(y, floor(n / 31) - 1, n % 31 + 1);
}

function holiday(date, settings) {
    const y = date.getFullYear(), month = date.getMonth(), d = date.getDate();
    if (!(y > 2020)) return null;
    const md = (month + 1) * 100 + d;
    const fixed = {
        101:'newyear', 214:'valentine', 505:'liberation', 1031:'halloween',
        1111:'martin', 1205:'nicholas', 1225:'christmas', 1226:'christmas', 1231:'newyear'
    };
    fixed[new Date(y, 3, 27).getDay() === 0 ? 426 : 427] = 'king';
    const offset = (Date.UTC(y, month, d) - easterSunday(y)) / 86400000;
    const movable = {'-2':'friday', 0:'easter', 1:'easter', 39:'ascension',
                     49:'pentecost', 50:'pentecost'};
    // One layer only. A disabled fixed holiday leaves room for a movable one.
    return [fixed[md], movable[offset]].find(key => key && settings[key] === true) || null;
}

// Bounding boxes of the transparent corner artwork on a 1024 x 530 Home page.
const frames = {"christmas-day":[[0,0,295,161],[46,457,18,18],[965,123,20,20],[777,372,247,158]],
  "christmas-night":[[0,0,295,161],[46,457,18,18],[965,123,20,20],[777,372,247,158]],
  "newyear-day":[[10,0,240,137],[43,431,57,77],[978,93,14,109],[765,339,258,182]],
  "newyear-night":[[10,0,240,137],[43,431,57,77],[978,93,14,109],[765,339,258,182]],
  "easter-day":[[0,0,251,128],[38,428,45,47],[954,164,41,69],[780,345,226,175]],
  "easter-night":[[0,0,251,128],[38,428,45,47],[954,164,41,69],[780,345,226,175]],
  "king-day":[[0,0,350,138],[31,462,60,39],[954,132,60,39],[838,400,186,109]],
  "king-night":[[0,0,350,138],[31,462,60,39],[954,132,60,39],[838,400,186,109]],
  "martin-day":[[0,0,304,151],[15,412,55,62],[965,167,20,19],[841,377,174,140]],
  "martin-night":[[0,0,305,152],[14,411,56,63],[965,167,20,19],[840,376,176,141]],
  "valentine-day":[[0,0,277,123],[36,432,42,38],[958,154,8,10],[860,414,140,106]],
  "valentine-night":[[0,0,277,123],[36,432,42,38],[958,154,8,10],[860,414,140,106]],
  "friday-day":[[2,12,274,130],[885,424,137,103]],
  "friday-night":[[2,12,274,130],[885,424,137,103]],
  "liberation-day":[[0,0,481,155],[818,443,206,82]],
  "liberation-night":[[0,0,481,155],[818,443,206,82]],
  "ascension-day":[[0,0,298,152],[32,359,44,44],[957,122,10,12],[848,445,176,71]],
  "ascension-night":[[0,0,298,152],[32,359,44,44],[957,122,10,12],[848,445,176,71]],
  "pentecost-day":[[6,0,276,175],[958,180,10,12],[861,404,151,122]],
  "pentecost-night":[[4,0,278,175],[958,180,10,12],[861,404,151,123]],
  "halloween-day":[[0,0,259,170],[33,425,8,10],[971,142,12,14],[832,365,171,149]],
  "halloween-night":[[0,0,259,170],[33,425,8,10],[971,142,12,14],[832,365,171,149]],
  "nicholas-day":[[26,7,243,125],[45,457,17,16],[952,162,16,16],[823,413,184,101]],
  "nicholas-night":[[26,7,243,125],[45,457,17,16],[952,162,16,16],[823,413,184,101]]};

let current = holiday(new Date(), retoon.settings);
function refresh() {
    const next = holiday(new Date(), retoon.settings);
    if (current !== next) {
        current = next;
        retoon.update();
    }
}
retoon.onSettings(refresh);
setInterval(refresh, 60000);
retoon.tile(el => {
    if (!current || el.width < 1000 || el.height < 500) return;
    const key = current + '-' + retoon.theme;
    const bottom = el.height - 530;
    frames[key].forEach(([x, y, w, h], i) => {
        el.image({file: key + '-' + i + '.png', x, y: y >= 320 ? y + bottom : y, w, h});
    });
});
