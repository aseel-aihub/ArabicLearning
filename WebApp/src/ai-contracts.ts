/** Future integration contract. No external request or credentials in this module. */
export type SpeakingEvaluationRequest={sessionId:string;objectiveId:string;expectedArabic:string;level:'Beginner'|'Elementary'|'Intermediate';context:'Home'|'Work'|'University'|'Public Space';audio:Blob;consent:true};
export type SpeakingEvaluationResult={recognizedArabic:string;correction?:string;vocabularyFeedback?:string;grammarFeedback?:string;pronunciationFeedback?:string;pronunciationMethod?:'validated-acoustic-model';retryRecommended:boolean};
export type VisualVocabularyResult={arabic:string;translation:string;language:string;example?:string};
export const capabilities=Object.freeze({liveVoice:false,aiSpeaking:false,aiVision:false});
