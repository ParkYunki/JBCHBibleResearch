import Foundation

// 원문 정보(히브리어/그리스어) 모델. 데이터 출처는 STEPBible-Data(TAHOT/TAGNT, CC BY 4.0)이며
// Resources/OriginalText.sqlite로 변환해 번들에 포함한다.
//
// BibleVerse/Book과 같이 정적 참조 데이터(CloudKit 동기화 대상 아님)라 SwiftData @Model이 아니라
// 순수 값 타입 + 읽기 전용 SQLite 접근(OriginalTextStore)으로 구현한다.

/// [2026-12-25 wordgloss1] 단어 뜻을 찾는 키 — Strong 번호와 영어 사전 뜻의 짝. 같은 번호라도 영어 뜻이 다르면
/// (예: H3117 "day"/"day;_when") 다른 뜻으로 다룬다.
public struct OriginalWordGlossKey: Sendable, Hashable {
    public let strongCode: String
    public let glossEn: String

    public init(strongCode: String, glossEn: String) {
        self.strongCode = strongCode
        self.glossEn = glossEn
    }
}

/// 절 하나에 속한 원어 단어 하나. `wordOrder`로 원문 어순대로 정렬된다.
public struct OriginalWordInfo: Sendable, Hashable, Identifiable {
    public var id: String { "\(bookId).\(chapter).\(verse)#\(wordOrder)" }

    public let bookId: Int
    public let chapter: Int
    public let verse: Int
    public let wordOrder: Int
    /// 원어 표기(히브리어/그리스어, 모음/악센트 포함).
    public let originalText: String
    /// 음역(라틴 문자 표기).
    public let transliteration: String
    /// Strong 번호(예: "G2316", "H7225") — 접두/접미 변형 문자는 제거한 표준형.
    public let strongCode: String
    /// 형태소 분석 코드(원본 표기 그대로, 예: "N-NSF", "HR/Ncfsa").
    public let morphCode: String
    /// STEPBible 원문 사전에서 뽑은 영어 뜻풀이. [2026-12-25 wordgloss1] 주로 한 절에 두 번 이상 나오는
    /// 단어에서 빠져 있던 뜻을 원본에서 채워 지금 데이터에는 빈 값이 없다(UI의 빈 값 처리는 그대로 둔다).
    public let glossEn: String
    /// [2026-10-12] 이 절 문맥에서의 영어 번역(STEPBible TAHOT `Translation` / TAGNT `English translation` 열).
    /// `glossEn`(사전형 뜻, 예: "origin")과 달리 문맥형이다(예: "of [the] genealogy"). 형태소 경계 표시 "/"는
    /// 변환 시 지웠고, "<obj.>"(목적격 표지)·"[ ]"(원문에 없는 보충어)는 원본 표기 그대로다. 매칭되지 않은 단어는 빈 문자열.
    public let translationEn: String

    /// 히브리어("H")/그리스어("G") 구분 — `strongCode`의 첫 글자로 판단한다.
    public var isHebrew: Bool { strongCode.hasPrefix("H") }

    /// [2026-12-25 glossfmt1] 화면에 보이거나 번역에 넘길 영어 뜻. STEPBible 원본의 구분 기호만 읽기 쉽게 바꾼다.
    /// 뜻을 찾거나 저장하는 키(`glossKey`)에는 원본 `glossEn`을 그대로 쓴다.
    public var displayGlossEn: String { Self.displayGloss(glossEn) }

    /// "day;_when" → "day, when" / "street|plaza" → "street/plaza" / "Cush@Gen.2.13-Act" → "Cush" /
    /// "no + ἔτι=still" → "no + still" / "(Mount )Hermon" → "(Mount) Hermon" / "Great( Sea)" → "Great (Sea)".
    static func displayGloss(_ raw: String) -> String {
        // "@" 뒤는 같은 이름을 가리는 원본의 성경 위치 표시라 끝까지 뺀다.
        let base = raw.firstIndex(of: "@").map { String(raw[..<$0]) } ?? raw
        return base
            .components(separatedBy: " + ")
            .map { part in part.firstIndex(of: "=").map { String(part[part.index(after: $0)...]) } ?? part }
            .joined(separator: " + ")
            .replacingOccurrences(of: ";_", with: ", ")
            .replacingOccurrences(of: "_", with: " ")
            .replacingOccurrences(of: "|!", with: "!")
            .replacingOccurrences(of: "|", with: "/")
            .replacingOccurrences(of: " )", with: ") ")
            .replacingOccurrences(of: "( ", with: " (")
            .trimmingCharacters(in: .whitespaces)
    }

    /// [2026-12-25 wordgloss1] 단어 뜻 키.
    public var glossKey: OriginalWordGlossKey { OriginalWordGlossKey(strongCode: strongCode, glossEn: glossEn) }

    public init(
        bookId: Int, chapter: Int, verse: Int, wordOrder: Int,
        originalText: String, transliteration: String,
        strongCode: String, morphCode: String, glossEn: String,
        translationEn: String = ""
    ) {
        self.bookId = bookId
        self.chapter = chapter
        self.verse = verse
        self.wordOrder = wordOrder
        self.originalText = originalText
        self.transliteration = transliteration
        self.strongCode = strongCode
        self.morphCode = morphCode
        self.glossEn = glossEn
        self.translationEn = translationEn
    }
}

/// [2026-10-12] 절 단위 영어 직역(공통 — 앱 언어와 무관). 현재 출처는 Literal Standard Version
/// (© 2020 Covenant Press, CC BY-SA 4.0, eBible.org `englsv`). 시가서의 " || "는 원본의 시행 구분 표기다.
public struct LiteralEnglishInfo: Sendable, Hashable, Identifiable {
    public var id: String { "\(bookId).\(chapter).\(verse)" }

    public let bookId: Int
    public let chapter: Int
    public let verse: Int
    public let text: String
    /// 출처 코드(현재 "LSV").
    public let source: String

    public init(bookId: Int, chapter: Int, verse: Int, text: String, source: String) {
        self.bookId = bookId
        self.chapter = chapter
        self.verse = verse
        self.text = text
        self.source = source
    }
}

/// 절 하나에 대한 "직역(원어 그대로의 표현)"과 "번역과의 차이" 설명. `original_words`와 같이
/// book/chapter/verse에만 종속되는 정적 참조 데이터라 OriginalTextStore로 읽는다.
public struct LiteralTranslationInfo: Sendable, Hashable, Identifiable {
    public var id: String { "\(bookId).\(chapter).\(verse)" }

    public let bookId: Int
    public let chapter: Int
    public let verse: Int
    /// 원어 직역 표현.
    public let literalTranslation: String
    /// 번역과의 차이 설명. `LiteralTranslation.difference` 컬럼은 NOT NULL이
    /// 아니라 값이 없는 절이 있을 수 있다(직역만 채워진 경우) — 그런 경우 nil.
    public let difference: String?

    public init(
        bookId: Int, chapter: Int, verse: Int,
        literalTranslation: String, difference: String?
    ) {
        self.bookId = bookId
        self.chapter = chapter
        self.verse = verse
        self.literalTranslation = literalTranslation
        self.difference = difference
    }
}

/// [2026-11-02 interlin1] 원어 단어(Strong 번호) 하나가 쓰인 절 — 원문 정보 화면 "쓰인 구절" 목록의 한 줄.
/// `forms`: 그 절에서 쓰인 원어 형태(그 절에 처음 나온 순서, 중복 없음). `OriginalTextStore.occurrences(strongCode:)`가 만든다.
public struct OriginalWordOccurrence: Sendable, Hashable, Identifiable {
    public var id: String { "\(bookId).\(chapter).\(verse)" }

    public let bookId: Int
    public let chapter: Int
    public let verse: Int
    public let forms: [String]

    public init(bookId: Int, chapter: Int, verse: Int, forms: [String]) {
        self.bookId = bookId
        self.chapter = chapter
        self.verse = verse
        self.forms = forms
    }
}
