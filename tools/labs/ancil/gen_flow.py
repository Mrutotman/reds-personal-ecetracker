import json
B=r'''// One message = one minute of a day in a lecture hall. You do not need to change this node.
let s = context.get('s'); const S = global.get('hall') || {};
if (msg.topic === 'start') { s = { m: 0, T: 31, co2: 450 }; global.set('hall', { ac: false, fan: false, light: false, on: 0, kwh: 0, hot: 0, bad: 0, dark: 0, last: false, run: true }); context.set('s', s); node.status({ text: 'running' }); return null; }
if (!s || !S.run) return null;
const h = s.m / 60, people = (h >= 8 && h < 11.5) ? 45 : (h >= 13 && h < 16) ? 60 : (h >= 18 && h < 20) ? 30 : 0, out = 27 + 6 * Math.sin((h - 9) / 24 * 2 * Math.PI), sun = Math.max(0, Math.sin((h - 6) / 12 * Math.PI));
s.T += (out - s.T) * .006 + people * .0016 + sun * .02 - (S.ac ? .19 : 0); s.co2 += people * .55 - (s.co2 - 420) * (S.fan ? .06 : .004);
S.kwh += (S.ac ? 5 / 60 : 0) + (S.fan ? .4 / 60 : 0) + (S.light ? .8 / 60 : 0); if (S.ac && !S.last) S.on++; S.last = S.ac;
const lux = Math.round(420 * sun + (S.light ? 350 : 0)); if (people) { if (s.T > 27) S.hot++; if (s.co2 > 1100) S.bad++; if (lux < 300) S.dark++; }
s.m++; if (s.m >= 1440) { S.run = false; context.set('s', s); global.set('hall', S); const E = []; if (S.hot > 30) E.push('too warm for ' + S.hot + ' min'); if (S.bad > 20) E.push('bad air for ' + S.bad + ' min'); if (S.dark > 20) E.push('dark for ' + S.dark + ' min'); if (S.on > 30) E.push('the compressor started ' + S.on + ' times'); if (S.kwh > 42) E.push('energy ' + S.kwh.toFixed(1) + ' kWh');
  msg = { topic: 'result', payload: (E.length ? 'Not yet: ' + E.join(', ') : 'CODE 6482') + ' | warm ' + S.hot + ', air ' + S.bad + ', dark ' + S.dark + ' min, starts ' + S.on + ', ' + S.kwh.toFixed(1) + ' kWh' }; node.status({ text: msg.payload }); return [null, msg]; }
context.set('s', s); global.set('hall', S);
const p = { hour: +h.toFixed(2), occupied: people > 0, temp: +s.T.toFixed(2), co2: Math.round(s.co2), lux: Math.round(420 * sun) }; if (s.m % 30 === 0) node.status({ text: h.toFixed(1) + ' h, ' + p.temp + ' °C, ' + p.co2 + ' ppm' });
return [{ topic: 'hall', payload: p }, null];'''
R=lambda k:f"const S = global.get('hall') || {{}}; S.{k} = msg.payload === true; global.set('hall', S); node.status({{ fill: S.{k} ? 'green' : 'grey', shape: 'dot', text: S.{k} ? 'on' : 'off' }}); return null;"
def flow(path, extra, wires):
    z="tab1"; N=[dict(id=z,type="tab",label="Lecture hall",disabled=False,info="")]
    def a(i,t,x,y,w=(),**k): N.append(dict(id=i,type=t,z=z,name=k.pop("name",""),x=x,y=y,wires=[list(q) for q in w],**k))
    inj=dict(props=[dict(p="topic",vt="str"),dict(p="payload")],crontab="",once=False,onceDelay=.1,payload="",payloadType="date")
    a("start","inject",120,60,[["hall"]],name="Start a new day",topic="start",repeat="",**{**inj,"once":path.startswith("solutions")}); a("clock","inject",120,120,[["hall"]],name="Clock: one minute",topic="tick",repeat="0.02",**inj)
    a("hall","function",330,90,[wires,["result"]],name="Lecture hall",func=B,outputs=2,timeout=0,noerr=0,initialize="",finalize="",libs=[]); a("result","debug",560,60,[],name="Result",active=True,tosidebar=True,console=True,tostatus=True,complete="payload",targetType="msg",statusVal="payload",statusType="auto")
    for i,(k,n) in enumerate((("ac","Air conditioner"),("fan","Fresh air fan"),("light","Light"))): a(k,"function",1050,160+100*i,[],name=n+" (true / false)",func=R(k),outputs=0,timeout=0,noerr=0,initialize="",finalize="",libs=[])
    a("help","comment",420,30,[],name="Build your control between the hall and the three machines",info="")
    for e in extra: a(*e[0:4],e[4],**e[5])
    json.dump(N,open(path,"w"),indent=1)
flow("hall.json",[],[])
sw=lambda i,x,y,prop,rules,w,n:(i,"switch",x,y,w,dict(name=n,property=prop,propertyType="msg",rules=rules,checkall="true",repair=False,outputs=len(rules)))
ch=lambda i,x,y,v,to,n:(i,"change",x,y,[[to]],dict(name=n,rules=[dict(t="set",p="payload",pt="msg",to=v,tot="bool")],action="",property="",reg=False))
gt=lambda v:dict(t="gt",v=str(v),vt="num"); lt=lambda v:dict(t="lt",v=str(v),vt="num"); bt=lambda a,b:dict(t='btwn',v=str(a),vt='num',v2=str(b),v2t='num'); T=dict(t="true"); F=dict(t="false")
flow("solutions/hall.json",[sw("occ",520,220,"payload.occupied",[T,F],[["co2","lux"],["foff","loff"]],"somebody there?"),
 ("plan","switch",520,140,[["temp"],["temp"],["temp"],["aoff"]],dict(name="time plan: 30 min early",property="payload.hour",propertyType="msg",rules=[bt(7.5,11.3),bt(12.4,15.8),bt(17.6,19.8),dict(t="else")],checkall="false",repair=False,outputs=4)),
 sw("temp",700,160,"payload.temp",[gt(26.3),lt(24.3)],[["aon"],["aoff"]],"warm / cold"),sw("co2",700,260,"payload.co2",[gt(900),lt(650)],[["fon"],["foff"]],"air"),sw("lux",700,360,"payload.lux",[lt(300),dict(t="gte",v="300",vt="num")],[["lon"],["loff"]],"dark?"),
 ch("aon",870,140,"true","ac","on"),ch("aoff",870,180,"false","ac","off"),ch("fon",870,240,"true","fan","on"),ch("foff",870,280,"false","fan","off"),ch("lon",870,340,"true","light","on"),ch("loff",870,380,"false","light","off")],["occ","plan"])
