import Foundation
public enum Place: String, Codable, CaseIterable { case home, work, university, library, traveling, plane, other }
public struct Context: Codable, Equatable {
 public var place: Place = .home; public var minutes = 15; public var speaking = true; public var audio = true; public var online = false; public var goal = "Learn Arabic from scratch"
 public init() {}
}
public enum Kind: String, Codable { case lesson, video, writing, listening, speaking, quiz }
public struct Unit: Codable, Equatable, Identifiable {
 public let id: String; public let letter: String; public let name: String; public let word: String; public let meaning: String; public let prerequisite: String?
 public init(_ id:String,_ letter:String,_ name:String,_ word:String,_ meaning:String,_ prerequisite:String? = nil) { self.id=id; self.letter=letter; self.name=name; self.word=word; self.meaning=meaning; self.prerequisite=prerequisite }
}
public struct Activity: Codable, Equatable, Identifiable {
 public let id: String; public let kind: Kind; public let minutes: Int; public let unit: Unit
 public init(kind:Kind,minutes:Int,unit:Unit) { self.id=unit.id+"-"+kind.rawValue; self.kind=kind; self.minutes=minutes; self.unit=unit }
}
public struct Evidence: Codable, Equatable { public var practiced = 0; public var correct = 0; public var incorrect = 0; public var mastered: Bool { correct >= 2 && correct > incorrect }; public init() {} }
public struct Profile: Codable, Equatable {
 public var skills: [String:Evidence] = [:]; public var recorded: Set<String> = []
 public init() {}
 public mutating func record(id:String,skill:String,correct:Bool?) { guard recorded.insert(id).inserted else { return }; var e=skills[skill] ?? Evidence(); e.practiced += 1; if let correct { if correct { e.correct += 1 } else { e.incorrect += 1 } }; skills[skill]=e }
}
public enum Planner {
 public static let curriculum = [Unit("alif","أ","Alif with hamza","أَهْلًا","Hello"), Unit("ba","ب","Ba","بَاب","Door","alif"), Unit("ta","ت","Ta","تَمْر","Dates","ba")]
 public static func next(_ p:Profile)->Unit { curriculum.first { !(p.skills[$0.id]?.mastered ?? false) && ($0.prerequisite.map { p.skills[$0]?.mastered ?? false } ?? true) } ?? curriculum[0] }
 public static func plan(_ c:Context,_ p:Profile,videoMinutes:Int? = nil)->[Activity] {
  guard (1...60).contains(c.minutes) else { return [] }; let u=next(p); var left=c.minutes; var result:[Activity]=[]
  func add(_ k:Kind,_ m:Int) { if left >= m { result.append(Activity(kind:k,minutes:m,unit:u)); left -= m } }
  let audio=c.audio && c.place != .library; let voice=audio && c.speaking
  if c.online, let v=videoMinutes, (1...15).contains(v), v+1<=left { add(.video,v) } else if left>=2 { add(.lesson,1) }
  if left>=3 { add(.writing, min(4,left-1)) }; if audio && left>=3 { add(.listening,2) }; if voice && c.online && left>=3 { add(.speaking,2) }; add(.quiz,1); return result
 }
}
public struct Point: Codable { public let x:Double; public let y:Double; public init(_ x:Double,_ y:Double){ self.x=x; self.y=y } }
public enum WritingCheck {
 public static func feedback(_ strokes:[[Point]], letter:String)->String? {
  let valid=strokes.filter{$0.count>=2}; guard !valid.isEmpty else { return nil }; guard letter=="أ" else { return "Attempt recorded. Compare with the guide; not formally assessed." }
  let tallest=valid.max { height($0)<height($1) }!; let h=height(tallest); let w=(tallest.map(\.x).max() ?? 0)-(tallest.map(\.x).min() ?? 0)
  guard h>0.15, w<h*0.55 else { return "Try a taller, straighter main stroke." }; guard valid.count>=2 else { return "Remember the hamza above the alif." }; return "Main stroke looks vertical. Compare the hamza with the guide; shape not formally assessed."
 }
 private static func height(_ p:[Point])->Double { (p.map(\.y).max() ?? 0)-(p.map(\.y).min() ?? 0) }
}
public enum Lexicon { public static let entries=["مقهى":"Café","باب":"Door","ماء":"Water","قهوة":"Coffee","كتاب":"Book","أهلا":"Hello","أهلاً":"Hello"] }
