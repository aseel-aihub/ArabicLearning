import XCTest
@testable import LearningCore
final class EngineTests:XCTestCase {
 func testBudget(){ for m in 1...60 { var c=Context(); c.minutes=m; XCTAssertLessThanOrEqual(Planner.plan(c,Profile()).reduce(0){$0+$1.minutes},m) } }
 func testSilent(){ var c=Context(); c.place = .library; c.online=true; XCTAssertFalse(Planner.plan(c,Profile()).contains{[.speaking,.listening].contains($0.kind)}) }
 func testOffline(){ XCTAssertFalse(Planner.plan(Context(),Profile(),videoMinutes:3).contains{[.video,.speaking].contains($0.kind)}) }
 func testPrerequisites(){ var p=Profile(); p.record(id:"1",skill:"alif",correct:true); XCTAssertEqual(Planner.next(p).id,"alif"); p.record(id:"2",skill:"alif",correct:true); XCTAssertEqual(Planner.next(p).id,"ba") }
 func testIdempotence(){ var p=Profile(); p.record(id:"1",skill:"alif",correct:true); p.record(id:"1",skill:"alif",correct:true); XCTAssertEqual(p.skills["alif"]?.correct,1) }
 func testUnassessed(){ var p=Profile(); p.record(id:"1",skill:"alif",correct:nil); XCTAssertEqual(p.skills["alif"]?.correct,0) }
 func testRoundtrip() throws { var p=Profile(); p.record(id:"1",skill:"alif",correct:false); XCTAssertEqual(try JSONDecoder().decode(Profile.self,from:JSONEncoder().encode(p)),p) }
 func testEmptyInk(){ XCTAssertNil(WritingCheck.feedback([],letter:"أ")) }
 func testVideoLimit(){ var c=Context(); c.online=true; XCTAssertFalse(Planner.plan(c,Profile(),videoMinutes:16).contains{$0.kind == .video}) }
}
