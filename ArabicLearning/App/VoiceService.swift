import SwiftUI
import AVFoundation
import ElevenLabs
@MainActor final class VoiceService:ObservableObject {
 @Published var status="Not connected"; @Published var connected=false; @Published var busy=false; @Published var transcripts:[String]=[]; @Published var accessCode=""
 private let client=ConversationClient(); private var timeout:Task<Void,Never>?; private var generation=UUID()
 struct Token:Decodable {let token:String}
 func start(model:Model,consent:Bool) async { guard consent,!busy,!connected else{return}; guard !accessCode.isEmpty else{status="Set the local access code in Settings.";return}; busy=true; let id=UUID();generation=id; defer{busy=false}; guard await AVAudioApplication.requestRecordPermission() else {status="Microphone permission denied";return};guard generation==id else{return};status="Connecting…";transcripts=[]
 client.callbacks.onAgentResponse={ [weak self] text,_ in Task{@MainActor in self?.transcripts.append("Tutor: "+text)} };client.callbacks.onUserTranscript={ [weak self] text,_ in Task{@MainActor in self?.transcripts.append("You: "+text)} };client.callbacks.onDisconnect={ [weak self] _ in Task{@MainActor in self?.connected=false;self?.status="Disconnected"} }
 client.callbacks.clientTools=["update_learning_context":{call in let args=try call.getParameters(); let f=args["field"] as? String ?? "";let v=args["value"] as? String ?? "";return .result(await model.toolContext(f,v))},"generate_learning_session":{_ in return .result(await MainActor.run{guard model.question>=4, [.voice,.context].contains(model.screen) else{return "Context incomplete"};model.plan();return "Session created"})}]
 do{var r=URLRequest(url:URL(string:"http://127.0.0.1:8765/token")!);r.httpMethod="POST";r.timeoutInterval=15;r.setValue("Bearer "+accessCode,forHTTPHeaderField:"Authorization");let (d,res)=try await URLSession.shared.data(for:r);guard (res as? HTTPURLResponse)?.statusCode==200 else{throw URLError(.badServerResponse)};let token=try JSONDecoder().decode(Token.self,from:d).token;guard generation==id else{return};_ = try await client.startVoiceConversation(.conversationToken(token));guard generation==id else{await client.endConversation();return};connected=true;status="Live voice connected";timeout=Task{try? await Task.sleep(for:.seconds(120));if !Task.isCancelled {await self.stop()}}}catch{status="Live connection unavailable. Check backend, agent and quota.";connected=false} }
 func send(_ text:String) async {guard connected else{return};do{try await client.sendMessage(text)}catch{status="Could not send message"}}
 func stop() async {generation=UUID();timeout?.cancel();await client.endConversation();connected=false;status="Not connected"}
}
