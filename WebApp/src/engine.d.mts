export type Level='Beginner'|'Elementary'|'Intermediate';
export type Evidence={id:string;kind:string;unit?:string;word?:string;skill?:string;correct?:boolean;response?:string;level?:string;date?:string;seconds?:number};
export type Question={id:string;word:string;answer:string;skill:string;prompt:string;options:string[];feedback:string};
export type Unit={id:string;goal:string;skill:string;words:[string,string][];bands:[string,string][][]};
export type Plan=Unit&{level:Level;questions:Question[];listening:boolean;speaking:boolean;writing:string;practiceMinutes:number};
export const units:Unit[];export const levels:Level[];export function migrateLevel(x:unknown):Level;export function plan(goal:string,minutes:number,history?:Evidence[],prefs?:{level?:string;context?:string;listen?:string;speak?:string}):Plan;export function stats(events:Evidence[]):{answered:number;correct:number;accuracy:number|null;sessions:number;video:number;text:number;minutes:number};export function append(events:Evidence[],event:Evidence):Evidence[];export function estimate(events:Evidence[],starting?:string):{level:Level;provisional:boolean};export function normalizeArabic(x:string):string;

export const introDurations:number[];export const contexts:string[];export function migratePreferences(a:string[]):string[];export function validPreferences(a:string[]):boolean;export const activityOrder:string[];export function resumable(s:{page:string;status?:string}|null):boolean;
