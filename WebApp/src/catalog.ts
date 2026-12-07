import localCatalog from './local-catalog.json';
import {isApproved,chooseVideo} from './selection.mjs';
import type {Evidence} from './engine.mjs';
// Metadata candidates are not represented as reviewed or embed-tested.
export type VideoRecord={id:string;title:string;channel:string;topic:string;nominal:number;duration:number|null;reviewBasis?:string;localPath?:string;words?:[string,string][];reviewed:boolean;embedded:boolean;level:string;questions:{id:string;word:string;answer:string;skill:string;prompt:string;options:string[];feedback:string;sourceTopic?:string;sourceSeconds?:number}[]};
export const youtubeCandidates:VideoRecord[]=[
{id:'j9BwXWpzB1Y',title:'Learn Arabic Alphabet in LESS THAN 3 MINUTES',channel:'Arabic 101',topic:'letters',nominal:3,duration:null,reviewed:false,embedded:false,level:'Beginner',questions:[]},
{id:'c-7SVieC_04',title:'How to READ ARABIC? The alphabet Lesson 1',channel:'Arabic 101',topic:'letters',nominal:10,duration:null,reviewed:false,embedded:false,level:'Beginner',questions:[]},
{id:'u0psf0FHhf8',title:'Learn Arabic in 30 Minutes ALL the Basics You Need',channel:'ArabicPod101',topic:'letters',nominal:30,duration:null,reviewed:false,embedded:false,level:'Beginner',questions:[]},
{id:'6mMxSqF76Vs',title:'20 Minutes of Arabic Conversation Practice for Everyday Life',channel:'ArabicPod101',topic:'greetings',nominal:20,duration:null,reviewed:false,embedded:false,level:'Beginner',questions:[]},
{id:'hEApCv1bIeg',title:'Arabic in 3 Minutes — How to Greet People in Arabic',channel:'ArabicPod101',topic:'greetings',nominal:3,duration:null,reviewed:false,embedded:false,level:'Beginner',questions:[]},
{id:'KVcZT-m1cDE',title:'Learn Arabic in 10 Minutes: Basic Conversations for Complete Beginners',channel:'Arabic with Miral',topic:'greetings',nominal:10,duration:null,reviewed:false,embedded:false,level:'Beginner',reviewBasis:'Publisher chapters: 5:09 greetings; 6:19 asking how someone is; 6:55 replying Alhamdulillah; 7:31 asking names. Spoken Arabic dialects discussed. Full content and embedding not independently checked.',questions:[
{id:'miral-1',word:'الحمد لله',prompt:'Which expression was introduced as a reply to How are you?',answer:'الحمد لله',options:['أين المطار','الحمد لله','إلى اللقاء','كم السعر'],skill:'Vocabulary',feedback:'Alhamdulillah is introduced at 6:55 as a reply.'},
{id:'miral-2',word:'How are you?',prompt:'What conversation skill is introduced around 6:19?',answer:'Asking how someone is',options:['Buying a ticket','Asking how someone is','Counting to ten','Ordering a meal'],skill:'Reading',feedback:'The publisher labels the 6:19 section as asking how someone is.'},
{id:'miral-3',word:'Names',prompt:'What is the topic of the section at 7:31?',answer:'Asking someone’s name',options:['Asking the price','Asking someone’s name','Finding a hotel','Giving directions'],skill:'Reading',feedback:'The publisher identifies this chapter as asking someone’s name.'}]},
{id:'ddEE6hnLQ1w',title:'Sound More Natural in Arabic in 15 Minutes',channel:'ArabicPod101',topic:'greetings',nominal:15,duration:null,reviewed:false,embedded:false,level:'Elementary',questions:[]}
];
export const videos:VideoRecord[]=[...(localCatalog as unknown as VideoRecord[]),...youtubeCandidates];
export {isApproved};
export function selectVideo(topic:string,level:string,budget:number,history:Evidence[]=[]){return chooseVideo(videos,topic,level,budget,history)}
export function candidateVideo(topic:string,level:string,budget:number){return youtubeCandidates.filter(v=>v.topic===topic&&v.level===level).sort((a,b)=>Math.abs(a.nominal-budget)-Math.abs(b.nominal-budget))[0]}
