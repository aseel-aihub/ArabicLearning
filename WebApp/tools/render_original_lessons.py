from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json,subprocess,tempfile,concurrent.futures
root=Path(__file__).resolve().parents[1]; out=root/'public/lessons';out.mkdir(exist_ok=True); units=json.loads(subprocess.check_output(['node','--input-type=module','-e',"import{units}from './src/engine.mjs';console.log(JSON.stringify(units))"],cwd=root))
font='/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf'; en='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
levels=['Beginner','Elementary','Intermediate']; durations=[5,10,15,20,30]; counts=[3,4,5,6,8]; targets=[240,480,720,960,1440]
def img(path,goal,level,idx,total,heading,ar,meaning,foot):
 im=Image.new('RGB',(640,360),'#d5d9de');d=ImageDraw.Draw(im);d.rounded_rectangle((22,20,618,340),radius=25,fill='#f3f4f6',outline='#ffffff',width=2);d.text((43,38),f'{goal.upper()}  /  {level}',font=ImageFont.truetype(bold,13),fill='#4c535b');d.text((597,38),f'{idx:02}/{total:02}',anchor='ra',font=ImageFont.truetype(en,13),fill='#4c535b');d.text((320,85),heading,anchor='mm',font=ImageFont.truetype(en,19),fill='#4c535b')
 if ar:
  size=54
  while d.textlength(ar,font=ImageFont.truetype(font,size),direction='rtl')>550 and size>19:size-=2
  d.text((320,171),ar,anchor='mm',font=ImageFont.truetype(font,size),direction='rtl',fill='#222932')
 if meaning:
  size=23
  while d.textlength(meaning,font=ImageFont.truetype(en,size))>550 and size>12:size-=1
  d.text((320,238),meaning,anchor='mm',font=ImageFont.truetype(en,size),fill='#363e49')
 d.text((320,305),foot,anchor='mm',font=ImageFont.truetype(en,13),fill='#5a626c');d.rounded_rectangle((44,324,596,328),radius=2,fill='#d7dbe0');d.rounded_rectangle((44,324,44+max(3,int(552*idx/total)),328),radius=2,fill='#717b87');im.save(path)
def create(args):
 u,level,band,budget,count,target,alternate=args; words=band[3:3+count] if alternate else band[:count]; id=f'local-{u["id"]}-{level.lower()}-{budget}'+('-next' if alternate else ''); slides=[]
 for ar,meaning in words: slides.extend([('Meet the expression',ar,meaning,'Read the Arabic from right to left'),('Recall the meaning',ar,'','Think of the English meaning before the next card'),('Check your answer',ar,meaning,'Compare with your answer')])
 for ar,meaning in reversed(words): slides.extend([('Recall the Arabic','',meaning,'Try to say or write the Arabic before the reveal'),('Review',ar,meaning,'Compare and practice again')])
 with tempfile.TemporaryDirectory() as tmp:
  t=Path(tmp); lines=[]; n=len(slides); base=target//n; rem=target% n
  for i,(heading,ar,meaning,foot) in enumerate(slides):
   path=t/f'{i}.png';img(path,u['goal'],level,i+1,n,heading,ar,meaning,foot);lines.extend([f"file '{path}'",f'duration {base+(i<rem)}'])
  lines.append(f"file '{path}'");(t/'list.txt').write_text('\n'.join(lines)+'\n')
  dest=out/f'{id}.mp4';subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(t/'list.txt'),'-vf','fps=1','-t',str(target),'-c:v','libx264','-threads','1','-preset','ultrafast','-crf','30','-pix_fmt','yuv420p','-g','120','-movflags','+faststart',str(dest)],check=True)
  actual=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(dest)])); assert abs(actual-target)<1.01,(id,actual,target)
 qs=[]
 for i,(ar,meaning) in enumerate(words[:2]):
  opts=[meaning]+[x[1] for x in band if x[1]!=meaning][:3];opts=opts[i+1:]+opts[:i+1];qs.append(dict(id=f'{id}-q{i+1}',word=ar,answer=meaning,skill='Vocabulary',prompt='Choose the correct meaning',options=opts,feedback=f'{ar} — {meaning}',sourceTopic='Meet the expression / Review',sourceSeconds=sum(base+(j<rem) for j in range(i*3))))
 return dict(id=id,title=f'Arabic for {u["goal"]}',channel='Original project curriculum',topic=u['id'],nominal=budget,duration=int(actual),reviewed=True,embedded=False,level=level,questions=qs,words=words,localPath=f'lessons/{id}.mp4',reviewBasis='Original visual lesson authored from existing curriculum; question answers are in the rendered cards. Silent video; no external audio or third-party footage.')
jobs=[(u,l,b,m,c,t,False) for u in units for l,b in zip(levels,u['bands']) for m,c,t in zip(durations,counts,targets)]+[(u,l,b,5,3,240,True) for u in units for l,b in zip(levels,u['bands'])]
records=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
 for i,r in enumerate(ex.map(create,jobs),1):
  records.append(r)
  if i%10==0:print(i,flush=True)
(root/'src/local-catalog.json').write_text(json.dumps(records,ensure_ascii=False,indent=2));print('done',len(records),flush=True)
