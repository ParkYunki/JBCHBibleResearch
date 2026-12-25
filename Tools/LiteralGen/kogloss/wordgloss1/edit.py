import re
R='JBCHBibleResearch/';P=R+'BibleResearchPlatform/Sources/BibleResearchModels/'
def ed(f,*subs):
    s=open(f,encoding='utf-8',newline='').read()
    for a,b in subs:
        assert s.count(a)==1,(f,s.count(a),a[:80]); s=s.replace(a,b)
    open(f,'w',encoding='utf-8',newline='').write(s)
def cut(f,start,end,new):
    s=open(f,encoding='utf-8',newline='').read()
    assert s.count(start)==1 and s.count(end)==1,(s.count(start),s.count(end),start[:60])
    i=s.index(start);j=s.index(end);assert i<j
    open(f,'w',encoding='utf-8',newline='').write(s[:i]+new+s[j:])

# 1) 모델: 단어 뜻 키
ed(P+'BibleReference/OriginalTextModels.swift',
('/// 절 하나에 속한 원어 단어 하나. `wordOrder`로','''/// [2026-12-25 wordgloss1] 단어 뜻을 찾는 키 — Strong 번호와 영어 사전 뜻의 짝. 같은 번호라도 영어 뜻이 다르면
/// (예: H3117 "day"/"day;_when") 다른 뜻으로 다룬다.
public struct OriginalWordGlossKey: Sendable, Hashable {
    public let strongCode: String
    public let glossEn: String

    public init(strongCode: String, glossEn: String) {
        self.strongCode = strongCode
        self.glossEn = glossEn
    }
}

/// 절 하나에 속한 원어 단어 하나. `wordOrder`로'''),
('''관사/전치사 등 일부 기능어는
    /// 빈 문자열일 수 있다(원본 데이터에 뜻풀이가 없는 경우 — UI에서 빈 값으로 처리).''','''[2026-12-25 wordgloss1] 주로 한 절에 두 번 이상 나오는
    /// 단어에서 빠져 있던 뜻을 원본에서 채워 지금 데이터에는 빈 값이 없다(UI의 빈 값 처리는 그대로 둔다).'''),
('''    public var isHebrew: Bool { strongCode.hasPrefix("H") }
''','''    public var isHebrew: Bool { strongCode.hasPrefix("H") }

    /// [2026-12-25 wordgloss1] 단어 뜻 키.
    public var glossKey: OriginalWordGlossKey { OriginalWordGlossKey(strongCode: strongCode, glossEn: glossEn) }
'''))

# 2) 저장소
f=P+'BibleReference/LiteralCommentaryStore.swift'
ed(f,('''//     PRIMARY KEY(book_id, chapter, verse, word_index)) WITHOUT ROWID
//
''','''//     PRIMARY KEY(book_id, chapter, verse, word_index)) WITHOUT ROWID
//   CREATE TABLE WordGloss (              -- [2026-12-25 wordgloss1] 원어 단어 카드의 사전 뜻(AI 생성). 지금은 `Literal_ko.sqlite`에만 있다.
//     strong_code TEXT NOT NULL,
//     gloss_en TEXT NOT NULL,             -- `original_words.gloss_en`과 글자까지 같다
//     gloss TEXT NOT NULL,                -- 그 언어의 뜻
//     PRIMARY KEY(strong_code, gloss_en)) WITHOUT ROWID
//
'''),
('''    /// 표 존재 여부(파일이''','''    /// [2026-12-25 wordgloss1] 원어 단어의 사전 뜻(`WordGloss`). 찾은 것만 결과에 넣는다. 표가 없는 DB면 빈 결과(정상 상태).
    public func wordGlosses(for keys: Set<OriginalWordGlossKey>) throws -> [OriginalWordGlossKey: String] {
        guard !keys.isEmpty, try hasTable("WordGloss") else { return [:] }
        var statement: OpaquePointer?
        defer { sqlite3_finalize(statement) }
        let sql = "SELECT gloss FROM WordGloss WHERE strong_code = ? AND gloss_en = ? LIMIT 1"
        guard sqlite3_prepare_v2(handle, sql, -1, &statement, nil) == SQLITE_OK else {
            throw BibleReferenceError.statementPrepareFailed(code: sqlite3_errcode(handle))
        }
        var glosses: [OriginalWordGlossKey: String] = [:]
        for key in keys {
            sqlite3_reset(statement)
            sqlite3_bind_text(statement, 1, key.strongCode, -1, SQLITE_TRANSIENT)
            sqlite3_bind_text(statement, 2, key.glossEn, -1, SQLITE_TRANSIENT)
            let step = sqlite3_step(statement)
            if step == SQLITE_DONE { continue }
            guard step == SQLITE_ROW else { throw BibleReferenceError.stepFailed(code: step) }
            guard let cString = sqlite3_column_text(statement, 0) else { continue }
            let gloss = String(cString: cString)
            if !gloss.isEmpty { glosses[key] = gloss }
        }
        return glosses
    }

    /// 표 존재 여부(파일이'''))

# 3) 서비스
ed(R+'Services/LiteralCommentaryService.swift',
('''//    표가 없으면 빈 결과 — 화면은 "—"로 보인다.
//
''','''//    표가 없으면 빈 결과 — 화면은 "—"로 보인다.
//  - [2026-12-25 wordgloss1] 원어 단어의 한글 사전 뜻(`koreanWordGlosses`): `Literal_ko.sqlite`의 `WordGloss`.
//
'''),
('''    /// [2026-11-05 rowhide1] 앱 언어에 단어 짝''','''    /// [2026-12-25 wordgloss1] 원어 단어 카드의 한글 사전 뜻. 파일·표가 없거나 조회에 실패하면 빈 결과(화면은 영어 뜻을 보인다).
    func koreanWordGlosses(for words: [OriginalWordInfo]) -> [OriginalWordGlossKey: String] {
        guard let store = store(forLanguage: "ko") else { return [:] }
        do {
            return try store.wordGlosses(for: Set(words.map(\\.glossKey)))
        } catch {
            print("[LiteralCommentaryService] 단어 뜻 조회 실패: \\(error)")
            return [:]
        }
    }

    /// [2026-11-05 rowhide1] 앱 언어에 단어 짝'''))

# 4) SwiftData 모델(필드는 그대로)
f=P+'Models/StrongGlossTranslation.swift'
cut(f,'// Strong 번호별 한글 뜻풀이 캐시.','@Model','''// 사용자가 연필로 고친 원어 단어의 한글 뜻.
//
// [2026-12-25 wordgloss1] 기본 뜻은 번들 사전(`Literal_ko.sqlite`의 `WordGloss`)에서 읽고, 여기에는 사용자가 고친 뜻만 저장한다.
// 예전에는 Apple Translation 결과와 사용자가 고친 뜻을 Strong 번호(`strongCode` = "H0430") 하나에 함께 저장했다. 사용자 결정으로
// 예전 행은 모두 쓰지 않는다. CloudKit 스키마를 바꾸지 않고 새 행을 가려내려고 `strongCode`에 `editKey`("H0430|God") 모양으로 저장한다
// — 예전 행(구분자 없음)은 조회되지 않고, 옛 버전 앱도 새 행을 읽거나 덮어쓰지 않는다. 예전 행은 지우지 않고 그대로 둔다.
''')
ed(f,('''    public init(
''','''    /// 사용자가 고친 뜻의 저장 키(`strongCode`에 넣는 값). Strong 번호에는 "|"가 없어 영어 뜻에 무엇이 들어 있어도 겹치지 않는다.
    public static func editKey(for key: OriginalWordGlossKey) -> String {
        "\\(key.strongCode)|\\(key.glossEn)"
    }

    public init(
'''))

# 5) 화면
f=R+'Views/Bible/OriginalTextInfoView.swift'
cut(f,'//  ⚠️ 한글 뜻풀이: 오픈','//  [2026-10-12] 다국어 개편','''//  한글 뜻풀이 [2026-12-25 wordgloss1]: 번들 사전(`Literal_ko.sqlite`의 `WordGloss`, AI 생성)에서 Strong 번호 + 영어 뜻으로 찾는다.
//  사용자가 연필로 고친 뜻(`StrongGlossTranslation`)이 있으면 그것이 우선이다. 예전의 Apple 번역 캐시는 쓰지 않는다.
//
''')
ed(f,
('//  - 단어 카드: 뜻풀이를 앱 언어로(한국어는 기존 캐시·수정 기능 그대로, 다른 언어는','//  - 단어 카드: 뜻풀이를 앱 언어로(한국어는 번들 사전 + 수정 기능, 다른 언어는'),
('    @State private var koreanGlosses: [String: String] = [:]\n','''    /// 한국어 화면의 단어 뜻(번들 사전, 사용자가 고친 뜻이 우선).
    @State private var koreanGlosses: [OriginalWordGlossKey: String] = [:]
'''),
('await translateMissingGlosses(session: session)\n        }\n        // Strong 번호 단위 캐시(`StrongGlossTranslation`)를 직접 고치므로, 같은 Strong 번호가 나오는\n        // 다른 모든 절에도 수정이 적용된다(알림창 메시지에 명시).',
 'await translateForeignGlosses(session: session)\n        }\n        // 고친 뜻은 Strong 번호 + 영어 뜻 단위로 저장하므로, 같은 단어가 같은 뜻으로 쓰인\n        // 다른 모든 절에도 적용된다(알림창 메시지에 명시).'),
('— 같은 Strong 번호가 나오는 다른 절에도 이 번역이 적용됩니다.")','— 이 단어가 같은 뜻으로 쓰인 다른 절에도 고친 뜻이 적용됩니다.")'),
('            // 직접 수정은 한국어 뜻(`StrongGlossTranslation` 캐시)만 지원한다.','            // 직접 수정은 한국어 뜻(`StrongGlossTranslation`)만 지원한다.'),
('''한국어는 기존 캐시, 영어는 원문 뜻, 그 밖은 기기 번역 결과. 아직 없으면 nil.''','''한국어는 번들 사전(사용자가 고친 뜻 우선, 없으면 영어 뜻), 영어는 원문 뜻,
    /// 그 밖은 기기 번역 결과. 아직 없으면 nil.'''),
('''        if AppLanguage.isKorean { return koreanGlosses[word.strongCode] }
        guard !word.glossEn.isEmpty else { return nil }
''','''        if AppLanguage.isKorean, let gloss = koreanGlosses[word.glossKey] { return gloss }
        guard !word.glossEn.isEmpty else { return nil }
        if AppLanguage.isKorean { return word.glossEn }
'''),
('        editingText = koreanGlosses[word.strongCode] ?? ""','        editingText = koreanGlosses[word.glossKey] ?? ""'),
('''        koreanGlosses[word.strongCode] = trimmed
        upsertCache(strongCode: word.strongCode, sourceEnglishGloss: word.glossEn, koreanGloss: trimmed)
''','''        koreanGlosses[word.glossKey] = trimmed
        saveKoreanEdit(trimmed, for: word.glossKey)
'''),
('        guard !trimmed.isEmpty else { return }\n        koreanGlosses[word.strongCode] = trimmed'.split('\n')[0],'''        // 바꾸지 않고 저장하면 행을 만들지 않는다 — 만들면 나중에 번들 사전의 뜻을 바로잡아도 이 단어만 옛 뜻으로 남는다.
        guard !trimmed.isEmpty, trimmed != koreanGlosses[word.glossKey] else { return }'''),
('실수로 지우고 저장하면 자동번역 결과였는지 사용자가 일부러 비운 것인지','실수로 지우고 저장한 것인지 사용자가 일부러 비운 것인지'),
('        loadCachedGlosses()\n','        loadGlosses()\n'),
('    /// 한국어가 아닌 앱 언어에서 이번에 번역할 영어 뜻 목록.\n','''    /// 한국어가 아닌 앱 언어에서 이번에 번역할 영어 뜻 목록. `translationTask`의 클로저는 `translationConfiguration`이 바뀔 때만
    /// 다시 불리므로, 매개변수로 직접 못 넘기고 상태로 들고 있다가 `translateForeignGlosses`가 읽는다.
'''),
)
cut(f,'    /// 이 절에 등장하는 Strong 번호들의 캐시를','    /// [2026-10-12] 한국어가 아닌 앱 언어의 단어 뜻. 실행','''    /// 이 절 단어들의 뜻을 앱 언어로 채운다. 한국어는 번들 사전을 읽고, 사용자가 고친 뜻이 있으면 그 위에 덮는다.
    private func loadGlosses() {
        guard AppLanguage.isKorean else {
            loadForeignGlosses()
            return
        }
        var glosses = LiteralCommentaryService.shared.koreanWordGlosses(for: words)
        let keys = Set(words.map(\\.glossKey))
        var keyByEditKey: [String: OriginalWordGlossKey] = [:]
        for key in keys { keyByEditKey[StrongGlossTranslation.editKey(for: key)] = key }
        // `#Predicate`의 `contains`는 `Set`보다 `Array` 캡처가 안정적이라 배열로 넘긴다.
        let editKeys = Array(keyByEditKey.keys)
        if !editKeys.isEmpty {
            // 두 기기에서 따로 고치면 동기화 뒤 같은 키의 행이 둘일 수 있다 — 오래된 순으로 읽어 마지막에 고친 뜻이 남게 한다.
            let descriptor = FetchDescriptor<StrongGlossTranslation>(
                predicate: #Predicate { editKeys.contains($0.strongCode) },
                sortBy: [SortDescriptor(\\.updatedAt, order: .forward)]
            )
            for entry in (try? modelContext.fetch(descriptor)) ?? [] where !entry.koreanGloss.isEmpty {
                if let key = keyByEditKey[entry.strongCode] { glosses[key] = entry.koreanGloss }
            }
        }
        koreanGlosses = glosses
    }

''')
cut(f,'    /// `loadCachedGlosses`가 채워 두는','    /// 한국어가 아닌 앱 언어에서 이번에','')
cut(f,'    private func translateMissingGlosses(','    /// 한국어가 아닌 앱 언어의 단어 뜻 번역. 실패','')
s=open(f,encoding='utf-8').read()
i=s.index('    private func upsertCache(');j=s.index('/// 뷰 경계에서 변마다')
s=s[:i]+'''    private func saveKoreanEdit(_ gloss: String, for key: OriginalWordGlossKey) {
        let editKey = StrongGlossTranslation.editKey(for: key)
        // 같은 키의 행이 둘 이상이면(위 `loadGlosses` 참고) 가장 나중에 고친 행을 고친다.
        let descriptor = FetchDescriptor<StrongGlossTranslation>(
            predicate: #Predicate { $0.strongCode == editKey },
            sortBy: [SortDescriptor(\\.updatedAt, order: .reverse)]
        )
        if let existing = try? modelContext.fetch(descriptor).first {
            existing.koreanGloss = gloss
            existing.updatedAt = .now
        } else {
            modelContext.insert(StrongGlossTranslation(
                strongCode: editKey, sourceEnglishGloss: key.glossEn, koreanGloss: gloss
            ))
        }
    }
}

'''+s[j:]
open(f,'w',encoding='utf-8').write(s)

# 6) 설정 안내 + 문구
OLD='원문 정보 화면의 한글 뜻풀이는 위 STEPBible 영어 뜻풀이를 기기 내(Apple Translation 프레임워크) 자동 번역한 것이며, 사용자가 직접 수정할 수 있습니다. 신학 용어의 표준 역어와 다를 수 있습니다.'
NEW='원문 정보 화면의 한글 뜻풀이는 위 STEPBible 영어 뜻풀이와 성경 본문의 쓰임을 바탕으로 AI가 만든 것이며, 사용자가 직접 수정할 수 있습니다. 신학 용어의 표준 역어와 다를 수 있습니다.'
ed(R+'Views/Settings/SettingsView.swift',(OLD,NEW))
def ent(k,ko,en): return f'''    "{k}" : {{
      "localizations" : {{
        "en" : {{
          "stringUnit" : {{
            "state" : "needs_review",
            "value" : "{en}"
          }}
        }},
        "ko" : {{
          "stringUnit" : {{
            "state" : "translated",
            "value" : "{ko}"
          }}
        }}
      }}
    }},
'''
A='%@ (%@) — 이 단어가 같은 뜻으로 쓰인 다른 절에도 고친 뜻이 적용됩니다.'
OA='    "%@ (%@) — 같은 Strong 번호가 나오는 다른 절에도 이 번역이 적용됩니다." : {\n'
OB='    "'+OLD+'" : {\n'
ed(R+'Localizable.xcstrings',
(OA,ent(A,A.replace('%@ (%@)','%1$@ (%2$@)'),"%1$@ (%2$@) — Your edit also applies to other verses where this word has the same meaning.")+OA),
(OB,ent(NEW,NEW,"The Korean glosses on the Original Text screen were created by AI from the STEPBible English glosses above and how each word is used in the Bible text, and you can edit them yourself. They may differ from standard renderings of theological terms.")+OB))
import json;d=json.load(open(R+'Localizable.xcstrings',encoding='utf-8'));print(d['sourceLanguage'],len(d['strings']),A in d['strings'],NEW in d['strings'])
