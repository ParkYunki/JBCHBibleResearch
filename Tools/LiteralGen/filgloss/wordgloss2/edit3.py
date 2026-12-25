R='JBCHBibleResearch/'
def ed(f,*subs):
    s=open(f,encoding='utf-8',newline='').read()
    for a,b in subs:
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    open(f,'w',encoding='utf-8',newline='').write(s)
ed(R+'BibleResearchPlatform/Sources/BibleResearchModels/BibleReference/LiteralCommentaryStore.swift',
('원어 단어 카드의 사전 뜻(AI 생성). 지금은 `Literal_ko.sqlite`에만 있다.','원어 단어 카드의 사전 뜻(AI 생성). 만든 언어의 파일에만 있다(ko, fil).'))
ed(R+'Services/LiteralCommentaryService.swift',
('원어 단어의 한글 사전 뜻(`koreanWordGlosses`): `Literal_ko.sqlite`의 `WordGloss`.','원어 단어의 앱 언어 사전 뜻(`appLanguageWordGlosses`): 앱 언어 `Literal_<언어>.sqlite`의 `WordGloss`.\n//    표가 없는 언어는 빈 결과 — 화면이 영어 뜻이나 기기 번역을 쓴다.'),
('원어 단어 카드의 한글 사전 뜻. 파일·표가 없거나 조회에 실패하면 빈 결과(화면은 영어 뜻을 보인다).','원어 단어 카드의 앱 언어 사전 뜻. 그 언어의 파일·표가 없거나 조회에 실패하면 빈 결과\n    /// (화면은 한국어·영어면 영어 뜻, 다른 언어면 기기 번역을 쓴다). 표를 넣은 언어는 코드 변경 없이 바로 쓰인다.'),
('''    func koreanWordGlosses(for words: [OriginalWordInfo]) -> [OriginalWordGlossKey: String] {
        guard let store = store(forLanguage: "ko") else { return [:] }
''','''    func appLanguageWordGlosses(for words: [OriginalWordInfo]) -> [OriginalWordGlossKey: String] {
        guard let store = store(forLanguage: AppLanguage.isKorean ? "ko" : AppLanguage.baseCode) else { return [:] }
'''))
f=R+'Views/Bible/OriginalTextInfoView.swift'
s=open(f,encoding='utf-8').read();assert s.count('koreanGlosses')==6
open(f,'w',encoding='utf-8').write(s.replace('koreanGlosses','bundledGlosses'))
ed(f,
('//  한글 뜻풀이 [2026-12-25 wordgloss1]: 번들 사전(`Literal_ko.sqlite`의 `WordGloss`, AI 생성)에서 Strong 번호 + 영어 뜻으로 찾는다.\n//  사용자가','//  뜻풀이 [2026-12-25 wordgloss1·2]: 앱 언어의 번들 사전(`Literal_<언어>.sqlite`의 `WordGloss`, AI 생성 — 지금은 ko, fil)에서\n//  Strong 번호 + 영어 뜻으로 찾는다. 사전이 없는 언어는 영어 뜻을 기기 번역으로 옮긴다(영어는 그대로).\n//  한국어는 사용자가'),
('뜻풀이를 앱 언어로(한국어는 번들 사전 + 수정 기능, 다른 언어는 기기 번역 결과를','뜻풀이를 앱 언어로(한국어는 번들 사전 + 수정 기능, 번들 사전이 없는 언어는 기기 번역 결과를'),
('    /// 한국어 화면의 단어 뜻(번들 사전, 사용자가 고친 뜻이 우선).','    /// 앱 언어 번들 사전의 단어 뜻. 한국어는 사용자가 고친 뜻이 우선. 사전이 없는 언어는 비어 있다.'),
('    /// 한국어가 아닌 앱 언어의 단어 뜻(영어 뜻 → 기기 번역). 키는','    /// 한국어가 아닌 앱 언어에서 번들 사전에 없는 단어의 뜻(영어 뜻 → 기기 번역). 키는'),
('한국어는 번들 사전(사용자가 고친 뜻 우선, 없으면 영어 뜻), 영어는 원문 뜻,\n    /// 그 밖은 기기 번역 결과. 아직 없으면 nil.','번들 사전(한국어는 사용자가 고친 뜻 우선)이 먼저고, 사전에 없으면\n    /// 한국어·영어는 영어 뜻, 그 밖은 기기 번역 결과. 아직 없으면 nil.'),
('        if AppLanguage.isKorean, let gloss = bundledGlosses[word.glossKey] { return gloss }','        if let gloss = bundledGlosses[word.glossKey] { return gloss }'),
('''    /// 이 절 단어들의 뜻을 앱 언어로 채운다. 한국어는 번들 사전을 읽고, 사용자가 고친 뜻이 있으면 그 위에 덮는다.
    private func loadGlosses() {
        guard AppLanguage.isKorean else {
            loadForeignGlosses()
            return
        }
        var glosses = LiteralCommentaryService.shared.koreanWordGlosses(for: words)
''','''    /// 이 절 단어들의 뜻을 앱 언어로 채운다. 번들 사전을 읽고, 한국어는 사용자가 고친 뜻이 있으면 그 위에 덮는다.
    /// 다른 언어는 사전에 없는 단어만 기기 번역으로 넘긴다.
    private func loadGlosses() {
        var glosses = LiteralCommentaryService.shared.appLanguageWordGlosses(for: words)
        guard AppLanguage.isKorean else {
            bundledGlosses = glosses
            loadForeignGlosses(excluding: Set(glosses.keys))
            return
        }
'''),
('    /// [2026-10-12] 한국어가 아닌 앱 언어의 단어 뜻. 실행 중','    /// [2026-10-12] 한국어가 아닌 앱 언어에서 번들 사전에 없는(`excluding` 밖의) 단어 뜻. 실행 중'),
('''            .foregroundStyle(settings.bibleTextColor ?? .primary)
            .multilineTextAlignment(.center)
            .lineLimit(2)
''','''            .foregroundStyle(settings.bibleTextColor ?? .primary)
            .multilineTextAlignment(.center)
            // [2026-12-25 wordgloss2] 필리핀어처럼 낱말이 긴 언어는 뜻 셋이 좁은 카드에서 3줄이 된다(한국어 사전 뜻은 2줄 안).
            .lineLimit(3)
'''),
('    private func loadForeignGlosses() {','    private func loadForeignGlosses(excluding bundled: Set<OriginalWordGlossKey>) {'),
('Array(Set(words.map(\\.displayGlossEn).filter { !$0.isEmpty }))','Array(Set(words.filter { !bundled.contains($0.glossKey) }.map(\\.displayGlossEn).filter { !$0.isEmpty }))'))
OLD='원문 정보 화면의 한글 뜻풀이는 위 STEPBible 영어 뜻풀이와 성경 본문의 쓰임을 바탕으로 AI가 만든 것이며, 사용자가 직접 수정할 수 있습니다. 신학 용어의 표준 역어와 다를 수 있습니다.'
NEW='원문 정보 화면의 단어 뜻풀이는 위 STEPBible 영어 뜻풀이와 성경 본문의 쓰임을 바탕으로 AI가 만들었거나, 언어에 따라 기기에서 자동 번역(Apple Translation 프레임워크)한 것입니다. 영어 화면에서는 STEPBible 뜻풀이를 그대로 보여 줍니다. 신학 용어의 표준 역어와 다를 수 있으며, 한글 뜻풀이는 직접 수정할 수 있습니다.'
ENO="The Korean glosses on the Original Text screen were created by AI from the STEPBible English glosses above and how each word is used in the Bible text, and you can edit them yourself. They may differ from standard renderings of theological terms."
ENN="Word glosses on the Original Text screen were either created by AI from the STEPBible English glosses above and how each word is used in the Bible text or, depending on the language, translated automatically on your device (Apple Translation framework). In English, the STEPBible glosses are shown as they are. Glosses may differ from standard renderings of theological terms. Korean glosses can be edited."
ed(R+'Views/Settings/SettingsView.swift',(OLD,NEW))
s=open(R+'Localizable.xcstrings',encoding='utf-8',newline='').read();assert s.count(OLD)==2 and s.count(ENO)==1
open(R+'Localizable.xcstrings','w',encoding='utf-8',newline='').write(s.replace(OLD,NEW).replace(ENO,ENN))
import json;d=json.load(open(R+'Localizable.xcstrings'));print(NEW in d['strings'],OLD in d['strings'],len(d['strings']))
