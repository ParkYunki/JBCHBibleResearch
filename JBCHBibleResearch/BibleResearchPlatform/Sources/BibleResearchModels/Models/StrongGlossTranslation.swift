import Foundation
import SwiftData

// 사용자가 연필로 고친 원어 단어의 한글 뜻.
//
// [2026-12-25 wordgloss1] 기본 뜻은 번들 사전(`Literal_ko.sqlite`의 `WordGloss`)에서 읽고, 여기에는 사용자가 고친 뜻만 저장한다.
// 예전에는 Apple Translation 결과와 사용자가 고친 뜻을 Strong 번호(`strongCode` = "H0430") 하나에 함께 저장했다. 사용자 결정으로
// 예전 행은 모두 쓰지 않는다. CloudKit 스키마를 바꾸지 않고 새 행을 가려내려고 `strongCode`에 `editKey`("H0430|God") 모양으로 저장한다
// — 예전 행(구분자 없음)은 조회되지 않고, 옛 버전 앱도 새 행을 읽거나 덮어쓰지 않는다. 예전 행은 지우지 않고 그대로 둔다.
@Model
public final class StrongGlossTranslation {
    public var strongCode: String = ""
    public var sourceEnglishGloss: String = ""
    public var koreanGloss: String = ""
    public var updatedAt: Date = Date.now

    /// 사용자가 고친 뜻의 저장 키(`strongCode`에 넣는 값). Strong 번호에는 "|"가 없어 영어 뜻에 무엇이 들어 있어도 겹치지 않는다.
    public static func editKey(for key: OriginalWordGlossKey) -> String {
        "\(key.strongCode)|\(key.glossEn)"
    }

    public init(
        strongCode: String,
        sourceEnglishGloss: String,
        koreanGloss: String,
        updatedAt: Date = .now
    ) {
        self.strongCode = strongCode
        self.sourceEnglishGloss = sourceEnglishGloss
        self.koreanGloss = koreanGloss
        self.updatedAt = updatedAt
    }
}
