import {readFileSync as read,writeFileSync as write} from 'node:fs'
import {pathToFileURL,fileURLToPath} from 'node:url'
import assert from 'node:assert/strict'
import {createHash} from 'node:crypto'
const {SessionReading:S}=await import(pathToFileURL(process.cwd()+'/src/direct.ts'))
const dir=fileURLToPath(new URL('.',import.meta.url)),cfg=JSON.parse(read(dir+'config.json'))
const hash=b=>createHash('sha256').update(b).digest('hex')
assert.equal(hash(read(dir+'run.mjs')),cfg.code)
const ev=read(dir+'GPT.jsonl','utf8').trim().split('\n').map(JSON.parse)
const by=kind=>new Map(ev.filter(e=>e.kind===kind).map(e=>[e.id,e]))
const starts=by('start'),ends=by('done')
assert(ev.length===144&&starts.size===72&&ends.size===72)
const prev=read('runs/03-Q1-Q3-GPT-Claude.md','utf8').split('\n').filter(l=>l.startsWith('|Case-')).map(l=>l.split('|').slice(1,6))
assert.equal(prev.length,12)
const mark={present:'+',not_seen:'-',uncertain:'?',not_assessable:'x',absent:'-',unassessable:'x'}
class Signs{
 constructor(e){
 assert(e.valid&&e.model===cfg.spec.GPT.model)
 this.signs=Object.values(e.report)
 const states=this.signs.map(x=>x.state)
 this.state=states.filter(s=>s==='present').length>=2?'present':states.every(s=>s==='absent')?'not_seen':states.every(s=>s==='unassessable')?'not_assessable':'uncertain'
 this.code=['A','B','C'].map(k=>mark[e.report[k].state]).join('')
 this.lines=['A','B','C'].map(k=>k+' ('+mark[e.report[k].state]+') '+e.report[k].evidence.replaceAll('\n',' '))
 }}
const rows=[],detail=[],cost=[...ends.values()].reduce((a,e)=>a+e.usd,0)
for(const p of cfg.pairs){
const c=p.pair_key,[,tag,q0,q1,q3]=prev.find(x=>x[0]===c)
const repeats=[],codes=[]
detail.push('### '+c,'')
for(let i=1;i<=3;i++){
const pair=p.views.map((v,j)=>{
 const id=[c,'Q2',i,j].join('/'),start=starts.get(id)
 assert.equal(start.h,p.hashes[j])
 assert.equal(start.promptHash,hash(cfg.common.replace('VIEW',v)+cfg.prompts.Q2))
 const z=new Signs(ends.get(id))
 detail.push('**'+i+' · '+v+' · '+z.code+' → '+mark[z.state]+'**','',...z.lines.map(t=>'- '+t),'')
 return z
})
repeats.push(S.merge(pair[0].state,pair[1].state))
codes.push(pair.map(z=>z.code).join('/'))
}
const vote=S.vote(repeats),q2=repeats.map(x=>mark[x]).join('')+' → '+mark[vote.majority]
rows.push({c,tag,q0,q1,q2,q3,vote,codes})
console.log(c,tag,q2,...codes)
}
const line=a=>'|'+a.join('|')+'|'
const out=['# Terav · Q2 · GPT-6.2 Sol','', 'VetXRay v3 · 12 кошек · 24 снимка · 72 отдельных вызова · 3 повтора · detail high · effort medium. Расчётный расход $'+cost.toFixed(4)+' по ставке стенда с запасом. Лимит $5.','',
'Проверка техническая. Девять пар, включая четыре P, требуют подтверждения сеанса. P означает метку выпота, N1 означает другие изменения без этой метки, N2 означает отсутствие размеченных находок. Отсутствие метки не гарантирует отсутствия патологии. Степень выпота и признаки эксперт не подтверждал.','',
'## Как получен результат','',
'A — отступание края лёгкого от грудной стенки. B — расширенные междолевые щели с полосой или клином мягкотканной плотности. C — различимая периферическая полоса мягкотканной плотности между лёгким и стенкой грудной клетки или грудиной. A и C могут отражать одно явление.','',
'До запуска задано исследовательское правило. Два или три явных признака на одной проекции дают «+». Три отрицания дают «-». Если все признаки недоступны для оценки, ставится «x», иначе «?». При объединении приоритет у «+», затем «?», для «-» нужны два отрицания. Голосование выполнено кодом SessionReading стенда. В Q2 решение вычислено из признаков. В Q0 оно получено напрямую, в Q1 и Q3 извлечено из текста. В Q0 порядок снимков 004 и 010 отличался.','',
'## Сравнение по большинству','', '|Режим|P +|N1 −|N2 −|Лишние +|Сомнения|Нет оценки|Стабильны|','|---|---|---|---|---|---|---|---|']
for(const k of ['q0','q1','q2','q3','single','unanimous','anyPositive']){
const m=r=>r[k]?.at(-1)??mark[r.vote[k]]
const n=(g,v)=>rows.filter(r=>r.tag===g&&m(r)===v).length+'/4'
const l=line([({single:'Q2 первый',unanimous:'Q2 единогласно',anyPositive:'Q2 хотя бы один +'})[k]||k.toUpperCase(),n('P','+'),n('N1','-'),n('N2','-'),rows.filter(r=>r.tag!=='P'&&m(r)==='+').length,...['?','x'].map(s=>rows.filter(r=>m(r)===s).length),rows.filter(r=>new Set((r[k]||r.q2).slice(0,3)).size===1).length])
out.push(l);console.log(l)
}
out.push('','## Все повторы','', '|Код|Метка|Q0|Q1|Q2|Q3|','|---|---|---|---|---|---|',...rows.map(r=>line([r.c,r.tag,r.q0,r.q1,r.q2,r.q3])),'','## Признаки ABC по повторам','', 'В каждой ячейке слева LL, справа DV или VD.','', '|Код|1|2|3|','|---|---|---|---|',...rows.map(r=>line([r.c,...r.codes.map(x=>'`'+x+'`')])),'','## Запрос','',cfg.common+cfg.prompts.Q2,'','## Ответы по проекциям','',...detail)
console.log(cost)
out.splice(out.indexOf('## Как получен результат'),0,'## Итог технической серии','', 'По большинству совпали с меткой 7 из 12 решений. Два положительных (011 и 012), пять отрицательных, пять неопределённых (001, 002, 006, 008, 010). Ошибочных определённых решений по меткам нет. Низкая доля определённых ответов ограничивает полезность правила.','', 'В 008 на LL во всех повторах неясны A и C, на DV все признаки отрицательны. Даже один явный признак не набирается. В 010 на VD во втором повторе отмечены A и C, в остальных повторах оба сомнительны. Правило «хотя бы один +» добавляет 010. Для экспертной проверки приоритетны 008 и 010.','', 'Источник снимков — VetXRay v3, Banzato et al., CC BY 4.0, https://zenodo.org/records/23762009. Рабочие PNG подготовлены из DICOM. Признаки выбраны для пилота с опорой на [Feline Lung Disease, Auburn University](https://www.vetmed.auburn.edu/wp-content/uploads/conference/2023/smallanimal/1/Thur-02-SA1-Holland%20Feline%20Lung%20disease%202023%20final.pdf). Порог и алгоритм объединения выбраны для этого опыта.','')
write(dir+'04-Q2-GPT.md',out.join('\n'))
