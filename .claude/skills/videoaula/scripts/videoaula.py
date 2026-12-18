#!/usr/bin/env python3
"""Videoaula narrada: prepara, monta, revisa e grava. Só precisa de Python 3.10+ e Google Chrome.

  videoaula.py pacote  <aula>          script.json -> narracao-entrada.zip (enviar ao Colab)
  videoaula.py narrar  <aula>          alternativa ao Colab: gera a voz neste PC (lento; instala o Chatterbox)
  videoaula.py montar  <aula> [zip]    narracao-pronta.zip -> audio.wav + tempo de cada palavra
  videoaula.py quadros <aula>          folhas de quadros em revisao/ para conferir a animação
  videoaula.py gravar  <aula>          video.mp4 + poster.jpg, com teste de sincronia
  videoaula.py pagina  <aula>          video.html a partir de page.json
"""
import glob,http.server,json,os,re,shutil,subprocess,sys,tempfile,threading,time,unicodedata,wave,zipfile
from pathlib import Path
from urllib.parse import unquote,urlsplit
S=Path(__file__).resolve().parent.parent; CACHE=Path.home()/".cache/videoaula"
def le(p): return json.loads(Path(p).read_text("utf8"))
def grava(p,x): Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=1),"utf8")
def py(env): return env/("Scripts/python.exe" if os.name=="nt" else "bin/python")

def pacote(A,*_):
    d=le(A/"script.json"); ls=d["lines"]
    for l in ls:
        l["say"]=l["text"]
        for a,b in d.get("falar",{}).items(): l["say"]=l["say"].replace(a,b)
    G=[];c=[]
    for l in ls:
        if c and (c[-1]["id"][0]!=l["id"][0] or sum(len(x["say"]) for x in c)+len(l["say"])>190): G.append(c);c=[]
        c.append(l)
        if l.get("concept"): G.append(c);c=[]
    if c: G.append(c)
    E=A/"entrada"; E.mkdir(exist_ok=True)
    grava(E/"grupos.json",[{"ids":[x["id"] for x in g],"say":" ".join(x["say"] for x in g),"text":" ".join(x["text"] for x in g)} for g in G])
    grava(E/"num.json",d.get("num",[])); voz=S/"voz/voz.wav"
    if not voz.exists(): sys.exit(f"falta a gravação de referência: {voz} (veja voz/LEIA-ME.md)")
    shutil.copy(voz,E/"voz.wav")
    with zipfile.ZipFile(A/"narracao-entrada.zip","w",zipfile.ZIP_DEFLATED) as z:
        for n in ("voz.wav","grupos.json","num.json"): z.write(E/n,n)
    print(f"ok: {A/'narracao-entrada.zip'} ({len(G)} trechos, {sum(len(l['text']) for l in ls)} caracteres)")

def narrar(A,*_):
    env=CACHE/"chatterbox"; os.environ.update(PYTHONUTF8="1",HF_HOME=str(CACHE/"hf"),UV_CACHE_DIR=str(CACHE/"uv"),UV_PYTHON_INSTALL_DIR=str(CACHE/"python"))
    if not py(env).exists():
        print("primeira vez: instalando o Chatterbox (alguns GB)"); b=CACHE/"boot"; subprocess.run([sys.executable,"-m","venv",str(b)],check=True)
        subprocess.run([str(py(b)),"-m","pip","install","-q","uv"],check=True); uv=str(py(b).with_name("uv.exe" if os.name=="nt" else "uv"))
        subprocess.run([uv,"venv","--python","3.11","--managed-python",str(env)],check=True)
        subprocess.run([uv,"pip","install","--python",str(py(env)),"--torch-backend","auto","chatterbox-tts==0.1.7","setuptools<81"],check=True)
    pacote(A); subprocess.run([str(py(env)),str(S/"scripts/gera.py"),str(A/"entrada"),str(A/"nar")],check=True)

def montar(A,z=None,*_):
    try: import numpy as np
    except ImportError:
        env=CACHE/"venv"
        if Path(sys.prefix).resolve()==env.resolve(): sys.exit(f"numpy com defeito em {env}")
        if not py(env).exists(): subprocess.run([sys.executable,"-m","venv",str(env)],check=True)
        subprocess.run([str(py(env)),"-m","pip","install","-q","numpy"],check=True)
        sys.exit(subprocess.run([str(py(env)),"-X","utf8",__file__,"montar",str(A),*([z] if z else [])]).returncode)
    import difflib
    N=A/"nar"
    if z:
        N.mkdir(exist_ok=True)
        with zipfile.ZipFile(z) as f:
            for n in f.namelist():
                if re.fullmatch(r"\d+_\d+\.wav|check\.json|grupos\.json",n): (N/n).write_bytes(f.read(n))
    SR=24000; L={l["id"]:l for l in le(A/"script.json")["lines"]}; G=le(N/"grupos.json"); ck=le(N/"check.json")
    if [i for g in G for i in g["ids"]]!=list(L) or any(g["text"]!=" ".join(L[i]["text"] for i in g["ids"]) for g in G): sys.exit("a narração é de outro roteiro: gere de novo com 'pacote'")
    def norm(s):
        s=re.sub(r"[^a-z0-9]","",unicodedata.normalize("NFD",s.lower())); return "pra" if s=="para" else s
    out=[np.zeros(SR//2)]; n=SR//2; words=[]; anch={}
    for gi,g in enumerate(G):
        k=max([k for k in ck if k.startswith(f"{gi:02d}_")],key=lambda k:ck[k]["score"])
        with wave.open(str(N/f"{k}.wav")) as w:
            assert w.getframerate()==SR; a=np.frombuffer(w.readframes(w.getnframes()),"<i2")/32768
        H=240; dt=H/SR; e=np.convolve(np.array([np.sqrt(np.mean(a[i:i+H]**2)+1e-12) for i in range(0,len(a)-H,H)]),np.ones(3)/3,"same"); th=max(.008,e.max()*.035)
        tw=[(x,i) for i in g["ids"] for x in L[i]["text"].split()]; hw=ck[k]["words"]; t=[None]*len(tw)
        for b in difflib.SequenceMatcher(None,[norm(x) for x,_ in tw],[norm(h[0]) for h in hw],autojunk=False).get_matching_blocks():
            for j in range(b.size): t[b.a+j]=hw[b.b+j][1]
        kn=[i for i,v in enumerate(t) if v is not None]; v=np.where(e>th)[0]; s0,s1=max(0,v[0]*dt-.03),min(len(a)/SR,v[-1]*dt+.12); z0=0 not in kn
        t=list(np.maximum.accumulate(np.interp(range(len(tw)),([0] if z0 else [])+kn+[len(tw)],([s0] if z0 else [])+[t[i] for i in kn]+[s1])))
        cuts=[]  # silêncio entre uma linha e outra
        for i in range(1,len(tw)):
            if tw[i][1]==tw[i-1][1]: continue
            lo,hi=int(max(s0,t[i]-.75)/dt),int(min(s1,t[i]+.45)/dt); q=e[lo:hi]<th; best=(0,0); c=0
            for j in range(len(q)+1):
                if j<len(q) and q[j]: c+=1
                else: best=max(best,(c,lo+j-c),key=lambda x:x[0]); c=0
            if best[0]>=4: st,en=best[1]*dt,(best[1]+best[0])*dt
            else: st=en=(lo+int(np.argmin(e[lo:hi])))*dt
            cuts.append((i,st,en))
        def put(x):
            nonlocal n
            out.append(x); n+=len(x)
        pos=s0; base=n/SR-s0; off=[0.]*len(tw); add=0.
        for i,st,en in cuts:
            mid=(st+en)/2; ex=max(0,.5-(en-st)); seg=a[int(pos*SR):int(mid*SR)].copy(); f=min(120,len(seg)); seg[len(seg)-f:]*=np.linspace(1,0,f); put(seg); put(np.zeros(int(ex*SR))); pos=mid; add+=ex
            for j in range(len(tw)):
                if j<i: t[j]=min(t[j],st)
                else: off[j]=add; t[j]=max(t[j],en)
            t[i]=en
        seg=a[int(pos*SR):int(s1*SR)].copy(); f=min(600,len(seg)); seg[len(seg)-f:]*=np.linspace(1,0,f); put(seg)
        for (x,i),tt,o in zip(tw,t,off): words.append({"w":x,"t":round(float(base+tt+o),3),"line":i}); anch.setdefault(i,words[-1]["t"])
        put(np.zeros(int((1.1 if L[g["ids"][-1]].get("concept") else .5)*SR)))
        if ck[k]["score"]<.96: print(f"ATENÇÃO, ouça este trecho (nota {ck[k]['score']}): {g['text']}\n  entendido: {ck[k]['text']}")
    put=None; out.append(np.zeros(SR)); y=np.concatenate(out); y*=.9/np.abs(y).max(); anch["end"]=round(len(y)/SR,3)
    with wave.open(str(A/"audio.wav"),"wb") as o: o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((y*32767).astype("<i2").tobytes())
    grava(A/"words.json",words); grava(A/"anchors.json",anch); (A/"data.js").write_text("const WORDS="+json.dumps(words,ensure_ascii=False)+",END="+str(anch["end"])+";","utf8")
    print(f"ok: audio.wav com {anch['end']:.0f}s")

def chrome():
    for c in [os.environ.get("CHROME"),r"C:\Program Files\Google\Chrome\Application\chrome.exe",r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe","/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",shutil.which("google-chrome"),shutil.which("chromium")]:
        if c and Path(c).exists(): return c
    sys.exit("Google Chrome não encontrado; defina a variável CHROME")
RECEBE={"video.mp4","quadros.png","poster.jpg","log.txt","sync.txt"}
def servidor(A,T):
    FOTOS={f.name:f for f in (A/"imagens").glob("*") if f.suffix.lower() in (".png",".jpg",".jpeg",".webp")}
    tipos={".png":"image/png",".jpg":"image/jpeg",".jpeg":"image/jpeg",".webp":"image/webp",".html":"text/html",".js":"text/javascript",".wav":"audio/wav",".mp4":"video/mp4"}
    class H(http.server.BaseHTTPRequestHandler):
        def log_message(s,*a): pass
        def do_GET(s):
            n=unquote(urlsplit(s.path).path).strip("/")
            if n=="imagens.json": return s.manda(json.dumps(sorted(FOTOS)).encode(),"application/json")
            f=FOTOS.get(n[8:]) if n.startswith("imagens/") else {"":S/"modelo/motor.html","data.js":A/"data.js","cena.js":A/"cena.js","audio.wav":A/"audio.wav","video.mp4":T/"video.mp4"}.get(n)
            if not f or not f.exists(): return s.send_error(404)
            s.manda(f.read_bytes(),tipos[f.suffix.lower()])
        def manda(s,b,tipo):
            s.send_response(200); s.send_header("Content-Type",tipo); s.send_header("Content-Length",str(len(b))); s.send_header("Cache-Control","no-store"); s.end_headers(); s.wfile.write(b)
        def do_POST(s):
            n=s.path.rsplit("/",1)[-1]; b=s.rfile.read(int(s.headers["Content-Length"]))
            if n not in RECEBE: return s.send_error(403)
            (T/(n+".parte")).write_bytes(b); os.replace(T/(n+".parte"),T/n); s.send_response(200); s.end_headers()
    h=http.server.ThreadingHTTPServer(("127.0.0.1",0),H); threading.Thread(target=h.serve_forever,daemon=True).start(); return f"http://127.0.0.1:{h.server_port}/"
def abre(T,url,espera,limite):
    (T/espera).unlink(missing_ok=True)
    p=subprocess.Popen([chrome(),"--headless=new",f"--user-data-dir={T/'perfil'}","--mute-audio","--autoplay-policy=no-user-gesture-required","--disable-background-timer-throttling","--disable-renderer-backgrounding","--window-size=1920,1080","--remote-debugging-port=0",url],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    try:
        fim=time.time()+limite; ant=time.time()
        while not (T/espera).exists():
            if time.time()-ant>20: sys.exit("o PC suspendeu durante a gravação: deixe a tampa aberta e o carregador ligado, e rode de novo")
            ant=time.time()
            if espera!="log.txt" and (T/"log.txt").exists() and (T/"log.txt").read_text("utf8").startswith("ERR"): sys.exit("erro na cena: "+(T/"log.txt").read_text("utf8"))
            if ant>fim: sys.exit(f"o Chrome não terminou a tempo ({espera})"+(": "+(T/"log.txt").read_text("utf8") if (T/"log.txt").exists() else ""))
            time.sleep(.5)
    finally: p.terminate(); p.wait(20)
    return T/espera
def fim_de(A): return le(A/"anchors.json")["end"]

def quadros(A,*_):
    R=A/"revisao"; R.mkdir(exist_ok=True); end=fim_de(A)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        T=Path(t); u=servidor(A,T); i=0
        while i*56<end:
            f=R/f"quadros-{i+1}.png"; shutil.copy(abre(T,f"{u}?sheet={i*56+1}&step=2&n=28","quadros.png",120),f); print(f); i+=1

def gravar(A,*_):
    end=fim_de(A); print(f"não feche a tampa do notebook: leva uns {end/60+1:.0f} minutos",flush=True)
    if os.name=="nt":  # impede a suspensão por inatividade enquanto este programa roda
        import ctypes; ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)
    elif sys.platform=="darwin" and shutil.which("caffeinate"):  # no Mac, o caffeinate segura o sono até este programa terminar
        subprocess.Popen(["caffeinate","-dimsw",str(os.getpid())])
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        T=Path(t); u=servidor(A,T); shutil.copy(abre(T,u+"?poster","poster.jpg",60),A/"poster.jpg")
        for k in (1,2,3):
            print(f"gravando em tempo real ({end:.0f}s), tentativa {k}",flush=True); r=abre(T,u,"log.txt",end+120).read_text("utf8")
            if r.startswith("ERR"): sys.exit(r)
            d=abre(T,u+"?sync","sync.txt",300).read_text("utf8")
            if d.startswith("ERR"): sys.exit(d)
            d=json.loads(d)
            if len(d["video_ms"])<3: shutil.copy(T/"video.mp4",A/"video.mp4"); return print("ok:",A/"video.mp4","| sincronia NÃO medida: a cena quase não se move")
            a=d["audio_ms"][0][1]; m=max(abs(v-a) for _,v in d["video_ms"]); print(f"diferença entre imagem e voz: {m} ms (medida em {len(d['video_ms'])} pontos)")
            if m<=140: shutil.copy(T/"video.mp4",A/"video.mp4"); return print("ok:",A/"video.mp4")
    sys.exit("a imagem não ficou sincronizada: feche outros programas e grave de novo")

def pagina(A,*_):
    subprocess.run([sys.executable,"-X","utf8",str(S/"scripts/page.py"),str(A)],check=True)
    if not (A/"lesson.html").exists():
        h=(A/"video.html").read_text("utf8"); (A/"video.html").write_text(re.sub(r'<div class="nav">.*?</div>',"",h,count=1,flags=re.S),"utf8")

C={"pacote":pacote,"narrar":narrar,"montar":montar,"quadros":quadros,"gravar":gravar,"pagina":pagina}
if __name__=="__main__":
    for o in (sys.stdout,sys.stderr): o.reconfigure(encoding="utf-8")
    if len(sys.argv)<3 or sys.argv[1] not in C: sys.exit(__doc__)
    C[sys.argv[1]](Path(sys.argv[2]).resolve(),*sys.argv[3:])
