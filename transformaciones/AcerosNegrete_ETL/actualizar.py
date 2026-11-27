"""Windows launcher: local Excel checks and Kitchen job execution."""
from pathlib import Path, PurePosixPath
from collections import Counter
from datetime import datetime
from decimal import Decimal, InvalidOperation
import os, re, sys, json, zipfile, xml.etree.ElementTree as ET, subprocess, shutil, tempfile, threading, queue

ROOT = Path(__file__).resolve().parent
N = {'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
CHEAD = ['Nombre','Tipo Identificacion','Identificacion','Direccion','Celular','CorreoElectronico']
VHEAD = ['No','FECHA','SERIE','FACT','AUT SRI','RUC','CLIENTE','PRODUCTO','CANTIDAD','PRECIO','SUBTOTAL','IVA','TOTAL','CATEGORIA']
STAGES = ['01_validar_categorias','02_cargar_clientes','03_cargar_fechas','04_cargar_productos','05_validar_dimensiones','06_cargar_ventas','07_verificar_ventas']

def read_sheet(file, name, headers):
    with zipfile.ZipFile(file) as z:
        wb = ET.fromstring(z.read('xl/workbook.xml'))
        sheets = [x for x in wb.findall('m:sheets/m:sheet',N) if x.get('name')==name]
        if len(sheets)!=1: raise ValueError(f'{Path(file).name}: falta hoja {name}.')
        rid=sheets[0].get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')
        rels=ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
        target=next(x.get('Target') for x in rels if x.get('Id')==rid)
        target=target.lstrip('/') if target.startswith('/') else str(PurePosixPath('xl')/target)
        ss=[]
        if 'xl/sharedStrings.xml' in z.namelist():
            ss=[''.join(t.text or '' for t in s.findall('.//m:t',N)) for s in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si',N)]
        rows=[]
        for r in ET.fromstring(z.read(target)).findall('.//m:row',N):
            vals={}; kinds={}; errors=[]
            for cell in r.findall('m:c',N):
                idx=0
                for ch in re.match('[A-Z]+',cell.get('r')).group(): idx=idx*26+ord(ch)-64
                t=cell.get('t','n'); v=cell.findtext('m:v','',N)
                if t=='s': v=ss[int(v)] if v else ''
                if t=='inlineStr': v=''.join(x.text or '' for x in cell.findall('.//m:t',N))
                if t=='e' or cell.find('m:f',N) is not None: errors.append(cell.get('r'))
                vals[idx]=v.strip();kinds[idx]=t
            if errors: raise ValueError(f'{name}: formulas o errores en {", ".join(errors)}. Pegue valores primero.')
            if any(vals.values()):
                if any(vals.get(i) for i in vals if i>len(headers)): raise ValueError(f'{name}: columnas adicionales en fila {r.get("r")}')
                rows.append((int(r.get('r')), [vals.get(i,'') for i in range(1,len(headers)+1)], [kinds.get(i,'') for i in range(1,len(headers)+1)]))
        if not rows or rows[0][0]!=1 or rows[0][1]!=headers: raise ValueError(f'{name}: encabezados u orden incorrectos. Esperado: '+', '.join(headers))
        if len(rows)<2: raise ValueError(f'{name}: no hay registros.')
        return rows[1:]

def check_files(clientes,ventas):
    cr=read_sheet(clientes,'Clientes',CHEAD); vr=read_sheet(ventas,'Ventas Con Productos',VHEAD)
    ids={}; duplicates=0; differing=0
    for rn,r,k in cr:
        if not r[0] or not r[1] or not re.fullmatch(r'\d{10}|\d{13}',r[2]) or k[2] not in ('s','inlineStr','str'):
            raise ValueError(f'Clientes fila {rn}: nombre, tipo e identificacion textual de 10/13 digitos obligatorios.')
        if r[2] in ids:
            duplicates+=1; differing+=r!=ids[r[2]]
        else: ids[r[2]]=r
    keys=set(); cats={}
    for rn,r,k in vr:
        def err(msg): raise ValueError(f'Ventas fila {rn}: {msg}')
        if not all(r):err('hay campos vacios.')
        try:
            if not re.fullmatch(r'\d{2}/\d{2}/\d{4}',r[1]): raise ValueError()
            datetime.strptime(r[1],'%d/%m/%Y')
        except ValueError:err('FECHA debe ser texto dd/MM/yyyy.')
        if k[1] not in ('s','inlineStr','str'):err('FECHA debe ser texto dd/MM/yyyy.')
        if any(k[i] not in ('s','inlineStr','str') for i in (2,3,4)):err('SERIE, FACT y AUT SRI deben ser texto para conservar ceros y precision.')
        if not re.fullmatch(r'\d+',r[0]):err('No debe ser entero.')
        if not re.fullmatch(r'\d{9,13}',r[5]) or len(r[5]) not in (9,10,12,13):err('RUC invalido.')
        ident='0'+r[5] if len(r[5]) in (9,12) else r[5]
        if ident not in ids:err('el cliente no esta en el Excel de clientes.')
        for i in range(8,13):
            try:
                if k[i]!='n' or not Decimal(r[i]).is_finite():raise InvalidOperation()
            except InvalidOperation:err(f'{VHEAD[i]} debe ser numero de Excel.')
        key=(r[2],r[3],r[4],r[7])
        if key in keys:err('clave de venta repetida (SERIE, FACT, AUT SRI, PRODUCTO).')
        keys.add(key)
        if r[7] in cats and cats[r[7]]!=r[13]:err('producto con dos categorias distintas.')
        cats[r[7]]=r[13]
    return {'clientes':len(cr),'clientes_unicos':len(ids),'duplicados':duplicates,'duplicados_distintos':differing,'ventas':len(vr),'productos':len(cats),'categorias':len(set(cats.values()))}

# Command-line offline self-check; no database connection.
if len(sys.argv)==4 and sys.argv[1]=='--check':
    print(json.dumps(check_files(sys.argv[2],sys.argv[3]),ensure_ascii=False));sys.exit(0)

def run_stages(kitchen, values, password, mode, messages):
    # Work from a private snapshot so each stage receives exactly the same files.
    lock=ROOT/'.ejecucion.lock'; fd=None; log=None
    try:
        fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY)
    except FileExistsError:
        messages.put(('done',False,'Ya hay una ejecucion local o quedo un bloqueo anterior. Consulte al administrador.', ''));return
    try:
        os.close(fd)
        logs=ROOT/'logs';logs.mkdir(exist_ok=True)
        log=logs/(datetime.now().strftime('%Y%m%d_%H%M%S_%f')+'.log')
        with tempfile.TemporaryDirectory(prefix='aceros_etl_') as td:
            c=Path(td)/'Clientes.xlsx';v=Path(td)/'Ventas.xlsx';shutil.copy2(values['clientes'],c);shutil.copy2(values['ventas'],v)
            stats=check_files(c,v);messages.put(('status',f"Excel verificados: {stats['clientes_unicos']} clientes, {stats['ventas']} ventas."))
            env=os.environ.copy();env.update({'ACEROS_CLIENTES_FILE':str(c),'ACEROS_VENTAS_FILE':str(v),'ACEROS_DB_HOST':values['host'],'ACEROS_DB_NAME':values['db'],'ACEROS_DB_PORT':values['port'],'ACEROS_DB_USER':values['user'],'ACEROS_DB_PASSWORD':password,'ACEROS_KITCHEN':str(kitchen)})
            job = 'ACTUALIZAR_ACEROS_NEGRETE' if mode=='load' else 'VERIFICAR_ACEROS_NEGRETE'
            messages.put(('status','Ejecutando Job de Pentaho: '+job))
            with log.open('w',encoding='utf-8') as fh:
                fh.write('Validacion de origen: '+json.dumps(stats)+'\n');fh.flush()
                env['ACEROS_JOB']=str(ROOT/(job+'.kjb'))
                comspec=os.environ.get('COMSPEC',r'C:\Windows\System32\cmd.exe')
                command=f'"{comspec}" /d /v:off /s /c ""%ACEROS_KITCHEN%" "/file:%ACEROS_JOB%" /norep /level:Basic"'
                rc=subprocess.run(command,executable=comspec,cwd=kitchen.parent,env=env,stdout=fh,stderr=subprocess.STDOUT,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0)).returncode
                fh.write(f'\nCodigo Kitchen: {rc}\n');fh.flush()
                if rc!=0:raise RuntimeError(f'Fallo en Job (codigo {rc}). Consulte el log. Pueden existir cargas parciales.')
        messages.put(('done',True,'Proceso completado. Revise el registro; Power BI se actualiza por separado.',str(log)))
    except Exception as exc:
        messages.put(('done',False,str(exc),str(log or '')))
    finally:
        try: lock.unlink()
        except OSError:pass

# Configuracion del administrador. DPAPI cifra la contrasena para el usuario Windows actual.
DEFAULT_DB={'host':'ep-square-lake-b4s9rezv-pooler.c-6.us-east-2.aws.neon.tech','db':'Aceros_Negrete_DB','port':'5432','user':'neondb_owner'}
CFG=Path(os.environ.get('LOCALAPPDATA', str(ROOT)))/'AcerosNegrete'/'config.json'
LEGACY_CFG=ROOT/'config.json'

def saved_config():
    for path in (CFG,LEGACY_CFG):
        if path.is_file():
            try:return json.loads(path.read_text(encoding='utf-8'))
            except (OSError,ValueError):continue
    return {}

def find_kitchen(saved=None):
    """Check known locations, PATH, running Spoon, and bounded local folder search."""
    saved=saved or {}
    def valid(p):
        try:
            p=Path(p).expanduser()
            if p.is_dir():p=p/'kitchen.bat'
            return p.resolve() if p.name.lower()=='kitchen.bat' and p.is_file() else None
        except (OSError,ValueError):return None
    for value in (saved.get('kitchen'),os.environ.get('PENTAHO_HOME'),os.environ.get('KETTLE_HOME'),shutil.which('kitchen.bat')):
        if value:
            hit=valid(value)
            if hit:return hit
            hit=valid(Path(value)/'data-integration')
            if hit:return hit
    home=Path.home(); drive=Path(os.environ.get('SystemDrive','C:')+'/')
    bases=[ROOT,ROOT.parent,home,home/'Downloads',home/'Desktop',home/'Documents',drive,drive/'Pentaho',drive/'Tools',drive/'PDI']
    for env in ('ProgramFiles','ProgramFiles(x86)','OneDrive','OneDriveCommercial'):
        if os.environ.get(env):bases.append(Path(os.environ[env]))
    for base in bases:
        for rel in ('kitchen.bat','data-integration/kitchen.bat','Pentaho/data-integration/kitchen.bat','pdi/data-integration/kitchen.bat'):
            hit=valid(base/rel)
            if hit:return hit
    # Running Spoon often exposes the installation folder in the Java command line.
    if os.name=='nt':
        try:
            ps=subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',"Get-CimInstance Win32_Process | Where-Object {$_.Name -match '^(javaw?|Spoon|cmd)\\.exe$' -and $_.CommandLine -match 'spoon|kettle|data-integration'} | Select-Object -ExpandProperty CommandLine"],capture_output=True,text=True,errors='replace',timeout=5,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
            for line in ps.stdout.splitlines():
                for token in re.findall(r'"([^"]+)"|([^\s"]+)',line):
                    value=next((v for v in token if v),'')
                    value=value.removeprefix('-Duser.dir=')
                    if not re.match(r'^[A-Za-z]:[\\/]',value):continue
                    q=Path(value)
                    for parent in [q,*list(q.parents)[:5]]:
                        hit=valid(parent/'kitchen.bat')
                        if hit:return hit
        except (OSError,subprocess.SubprocessError):pass
    # Avoid scanning the entire disk; look in plausible Pentaho folders only.
    for base in bases:
        try:
            for child in base.iterdir():
                if not child.is_dir() or not any(word in child.name.lower() for word in ('pentaho','pdi','kettle','data-integration')):continue
                for candidate in (child/'kitchen.bat',child/'data-integration'/'kitchen.bat'):
                    hit=valid(candidate)
                    if hit:return hit
                for pattern in ('*/kitchen.bat','*/data-integration/kitchen.bat'):
                    for candidate in child.glob(pattern):
                        hit=valid(candidate)
                        if hit:return hit
        except OSError:continue
    return None

def save_config(vals,pw):
    import base64
    validate_config(vals)
    if not pw:raise ValueError('Ingrese la contraseña de la base de datos.')
    obj=dict(vals,password_dpapi=base64.b64encode(dpapi(pw.encode('utf-8'))).decode('ascii'))
    CFG.parent.mkdir(parents=True,exist_ok=True)
    temp=CFG.with_suffix('.tmp');temp.write_text(json.dumps(obj,indent=2),encoding='utf-8');os.replace(temp,CFG)

def first_setup(parent):
    from tkinter import filedialog,messagebox,simpledialog
    import base64
    saved=saved_config()
    vals={k:str(saved.get(k) or v) for k,v in DEFAULT_DB.items()}
    kitchen=find_kitchen(saved)
    if kitchen is None:
        messagebox.showinfo('Preparación del equipo','No se encontró Pentaho automáticamente. Selecciona kitchen.bat en la carpeta donde está Spoon. Solo se requiere una vez.',parent=parent)
        selected=filedialog.askopenfilename(parent=parent,title='Seleccionar Kitchen de Pentaho',filetypes=[('Kitchen','kitchen.bat')])
        if not selected:return None
        kitchen=Path(selected).resolve()
    vals['kitchen']=str(kitchen)
    pw=None
    if saved.get('password_dpapi'):
        try:pw=dpapi(base64.b64decode(saved['password_dpapi'],validate=True),True).decode('utf-8')
        except Exception:pass
    if not pw:
        pw=simpledialog.askstring('Activación inicial','Introduce la contraseña vigente de Neon. Se guardará cifrada para esta cuenta de Windows y no se pedirá en las próximas cargas.',show='*',parent=parent)
    if not pw:return None
    save_config(vals,pw)
    return vals,pw


def dpapi(data, decrypt=False):
    import ctypes as c
    from ctypes import wintypes as w
    if os.name!='nt': raise RuntimeError('La configuracion segura requiere Windows.')
    class Blob(c.Structure):
        _fields_=[('cbData',w.DWORD),('pbData',c.POINTER(c.c_ubyte))]
    buf=(c.c_ubyte*len(data)).from_buffer_copy(data)
    src=Blob(len(data),buf); dst=Blob()
    crypt=c.WinDLL('crypt32',use_last_error=True); kernel=c.WinDLL('kernel32',use_last_error=True)
    fn=crypt.CryptUnprotectData if decrypt else crypt.CryptProtectData
    fn.argtypes=[c.POINTER(Blob),c.c_void_p,c.POINTER(Blob),c.c_void_p,c.c_void_p,w.DWORD,c.POINTER(Blob)]
    fn.restype=w.BOOL
    kernel.LocalFree.argtypes=[c.c_void_p];kernel.LocalFree.restype=c.c_void_p
    if not fn(c.byref(src),None,None,None,None,1,c.byref(dst)):
        raise c.WinError(c.get_last_error())
    try:return c.string_at(dst.pbData,dst.cbData)
    finally:kernel.LocalFree(dst.pbData)

def load_config():
    import base64
    obj=saved_config()
    vals={k:str(obj[k]) for k in ('kitchen','host','db','port','user')}
    validate_config(vals)
    pw=dpapi(base64.b64decode(obj['password_dpapi'],validate=True),True).decode('utf-8')
    if not pw:raise ValueError('Contrasena vacia.')
    return vals,pw

def validate_config(vals):
    if not all(vals.values()):raise ValueError('Complete todos los campos de configuracion.')
    k=Path(vals['kitchen'])
    if not k.is_file() or k.name.lower()!='kitchen.bat':raise ValueError('Seleccione kitchen.bat de Pentaho.')
    if not vals['port'].isdigit() or not 1<=int(vals['port'])<=65535:raise ValueError('Puerto invalido.')

def classify_excel(path):
    p=Path(path)
    if not p.is_file() or p.suffix.lower()!='.xlsx' or p.name.startswith('~$'):
        raise ValueError('Seleccione un archivo Excel .xlsx guardado y cerrado.')
    with zipfile.ZipFile(p) as z:
        wb=ET.fromstring(z.read('xl/workbook.xml'))
        sheets={x.get('name') for x in wb.findall('m:sheets/m:sheet',N)}
    matches=[key for key,name in [('clientes','Clientes'),('ventas','Ventas Con Productos')] if name in sheets]
    if len(matches)!=1:raise ValueError(f'{p.name}: no se identifica una unica hoja Clientes o Ventas Con Productos.')
    return matches[0]

def setup_fonts(root):
    """Use named Tk fonts, avoiding Tcl parsing of multiword font families."""
    from tkinter import font as tkfont
    families = set(tkfont.families(root))
    family = 'Segoe UI' if 'Segoe UI' in families else tkfont.nametofont('TkDefaultFont', root=root).actual('family')
    for name in ('TkDefaultFont', 'TkTextFont', 'TkMenuFont', 'TkHeadingFont', 'TkCaptionFont', 'TkSmallCaptionFont', 'TkIconFont', 'TkTooltipFont'):
        tkfont.nametofont(name, root=root).configure(family=family, size=10)
    root.option_add('*Font', 'TkDefaultFont')
    specs = {'brand': (10, 'bold'), 'title': (25, 'bold'), 'action': (12, 'bold'), 'icon': (24, 'normal'), 'card': (14, 'bold'), 'small': (9, 'normal'), 'config': (20, 'bold')}
    fonts = {key: tkfont.Font(root=root, name='AcerosFont_' + key, family=family, size=size, weight=weight) for key, (size, weight) in specs.items()}
    root._aceros_fonts = fonts  # Keep named font objects alive for the entire window lifetime.
    return fonts

def config_ui():
    import tkinter as tk
    from tkinter import ttk,filedialog,messagebox
    import base64
    root=tk.Tk();root.title('Aceros Negrete | Configuracion tecnica');root.geometry('730x415');root.minsize(650,400)
    fonts=setup_fonts(root)
    f=ttk.Frame(root,padding=24);f.pack(fill='both',expand=True);f.columnconfigure(1,weight=1)
    ttk.Label(f,text='Configuracion inicial',font=str(fonts['config'])).grid(row=0,column=0,columnspan=3,sticky='w')
    ttk.Label(f,text='Solo para el administrador. Se guarda para esta cuenta de Windows.').grid(row=1,column=0,columnspan=3,sticky='w',pady=(4,16))
    saved=saved_config()
    fields=[('kitchen','Pentaho (kitchen.bat)',str(find_kitchen(saved) or '')),('host','Servidor PostgreSQL',DEFAULT_DB['host']),('db','Base de datos',DEFAULT_DB['db']),('port','Puerto',DEFAULT_DB['port']),('user','Usuario',DEFAULT_DB['user']),('password','Contrasena','')]
    vs={k:tk.StringVar(value=saved.get(k,d) if k!='password' else '') for k,_,d in fields}
    def browse():
        p=filedialog.askopenfilename(filetypes=[('Pentaho','kitchen.bat')]);
        if p:vs['kitchen'].set(p)
    for i,(k,label,d) in enumerate(fields,2):
        ttk.Label(f,text=label).grid(row=i,column=0,sticky='w',pady=5)
        ttk.Entry(f,textvariable=vs[k],show='*' if k=='password' else '').grid(row=i,column=1,sticky='ew',padx=10,pady=5)
        if k=='kitchen':ttk.Button(f,text='Buscar...',command=browse).grid(row=i,column=2)
    def save():
        try:
            vals={k:vs[k].get().strip() for k,_,_ in fields if k!='password'}; validate_config(vals)
            pw=vs['password'].get()
            if not pw:
                if not saved.get('password_dpapi'):raise ValueError('Ingrese la contrasena.')
                pw=dpapi(base64.b64decode(saved['password_dpapi']),True).decode('utf-8')
            save_config(vals,pw)
            messagebox.showinfo('Configuracion guardada','Ahora puede abrir ACTUALIZAR.bat. La conexion real se verificara al ejecutar el Job.',parent=root);root.destroy()
        except Exception as e:messagebox.showerror('Configuracion',str(e),parent=root)
    ttk.Button(f,text='Guardar configuracion',command=save).grid(row=8,column=1,sticky='w',pady=16)
    root.mainloop()

def operator_ui():
    import tkinter as tk
    from tkinter import ttk,filedialog,messagebox
    try:
        from tkinterdnd2 import TkinterDnD,DND_FILES
        root=TkinterDnD.Tk();dnd=True
    except (ImportError,RuntimeError,tk.TclError):
        root=tk.Tk();dnd=False
    root.title('Aceros Negrete | Actualizar ventas');root.geometry('790x580');root.minsize(680,550);root.configure(bg='#f5f6f8')
    fonts=setup_fonts(root)
    style=ttk.Style(root)
    try:style.theme_use('clam')
    except tk.TclError:pass
    style.configure('Action.TButton',font=str(fonts['action']),padding=(20,11),background='#b95115',foreground='white',borderwidth=0)
    style.map('Action.TButton',background=[('disabled','#c6c9cf'),('active','#963e0d')],foreground=[('disabled','#666b74')])
    outer=tk.Frame(root,bg='#f5f6f8',padx=30,pady=25);outer.pack(fill='both',expand=True)
    tk.Label(outer,text='ACEROS NEGRETE',font=str(fonts['brand']),fg='#b95115',bg='#f5f6f8').pack(anchor='w')
    tk.Label(outer,text='Actualizar información',font=str(fonts['title']),fg='#17202a',bg='#f5f6f8').pack(anchor='w',pady=(3,3))
    tk.Label(outer,text='Arrastra los dos archivos Excel o selecciónalos desde tu equipo.',fg='#4d5968',bg='#f5f6f8').pack(anchor='w',pady=(0,18))
    paths={};running=False;q=queue.Queue();last_log='';cards={};names={'clientes':'Clientes','ventas':'Ventas'}
    zones=tk.Frame(outer,bg='#f5f6f8');zones.pack(fill='x');zones.columnconfigure((0,1),weight=1,uniform='cards')
    status=tk.StringVar(value='Selecciona los archivos para comenzar.')
    def refresh():
        for k,(panel,icon,name,detail,choose,remove) in cards.items():
            p=paths.get(k);icon.config(text='✓' if p else '⇩',fg='#237448' if p else '#b95115')
            detail.config(text=p.name if p else 'Arrastra aquí tu Excel (.xlsx)',fg='#237448' if p else '#687384')
            choose.config(state='disabled' if running else 'normal',text='Cambiar archivo' if p else 'Seleccionar archivo')
            remove.config(state='normal' if p and not running else 'disabled')
        execute.config(state='normal' if len(paths)==2 and not running else 'disabled')
    def ingest(items):
        if running:return
        try:
            new={}
            for item in items:
                p=Path(item).resolve();k=classify_excel(p)
                if k in new:raise ValueError('Selecciona un solo Excel de clientes y uno de ventas.')
                new[k]=p
            paths.update(new);status.set('Todo listo para actualizar.' if len(paths)==2 else 'Selecciona el archivo que falta.');refresh()
        except Exception as exc:messagebox.showerror('Archivo no válido',str(exc),parent=root)
    def browse():
        p=filedialog.askopenfilenames(parent=root,filetypes=[('Excel','*.xlsx')]);
        if p:ingest(p)
    def remove(k):
        if running:return
        paths.pop(k,None);status.set('Selecciona el archivo que falta.');refresh()
    def drop(e):
        ingest(root.tk.splitlist(e.data));return 'copy'
    for i,k in enumerate(('clientes','ventas')):
        panel=tk.Frame(zones,bg='white',highlightbackground='#cbd1d8',highlightthickness=1,padx=14,pady=13);panel.grid(row=0,column=i,sticky='nsew',padx=(0,7) if i==0 else (7,0))
        icon=tk.Label(panel,text='⇩',font=str(fonts['icon']),bg='white',fg='#b95115');icon.pack()
        name=tk.Label(panel,text=names[k],font=str(fonts['card']),bg='white',fg='#17202a');name.pack()
        detail=tk.Label(panel,text='',bg='white',wraplength=280,justify='center');detail.pack(pady=(5,11))
        choose=ttk.Button(panel,text='Seleccionar archivo',command=browse);choose.pack()
        rem=ttk.Button(panel,text='Quitar',command=lambda k=k:remove(k));rem.pack(pady=(5,0))
        cards[k]=(panel,icon,name,detail,choose,rem)
        if dnd:
            for widget in (panel,icon,name,detail,choose,rem):widget.drop_target_register(DND_FILES);widget.dnd_bind('<<Drop>>',drop)
    if dnd:root.drop_target_register(DND_FILES);root.dnd_bind('<<Drop>>',drop)
    else:tk.Label(outer,text='Puedes seleccionar los archivos con el explorador. El arrastre requiere la instalación inicial.',bg='#f5f6f8',fg='#98621b',wraplength=650).pack(anchor='w',pady=(8,0))
    def start():
        nonlocal running,last_log
        try:vals,pw=load_config()
        except Exception:
            try:
                setup=first_setup(root)
                if setup is None:return
                vals,pw=setup
            except Exception as exc:
                messagebox.showerror('Activación inicial',str(exc),parent=root);return
        vals.update({k:str(p) for k,p in paths.items()});running=True;last_log='';logbutton.pack_forget();refresh();status.set('Validando archivos y preparando la actualización…');progress.start(12)
        threading.Thread(target=run_stages,args=(Path(vals['kitchen']).resolve(),vals,pw,'load',q),daemon=True).start()
    execute=ttk.Button(outer,text='Actualizar información',style='Action.TButton',command=start);execute.pack(fill='x',pady=(18,8))
    progress=ttk.Progressbar(outer,mode='indeterminate');progress.pack(fill='x',pady=(2,8))
    tk.Label(outer,textvariable=status,bg='#f5f6f8',fg='#435063',wraplength=650,justify='left').pack(anchor='w')
    def open_log():
        if last_log and Path(last_log).is_file():os.startfile(last_log)
    logbutton=ttk.Button(outer,text='Ver registro técnico',command=open_log)
    tk.Label(outer,text='Carga incremental: agrega registros nuevos. No elimina los existentes.',bg='#f5f6f8',fg='#687384',font=str(fonts['small'])).pack(side='bottom',anchor='w',pady=(8,0))
    def poll():
        nonlocal running,last_log
        try:
            while True:
                msg=q.get_nowait()
                if msg[0]=='status':status.set(msg[1])
                else:
                    running=False;progress.stop();last_log=msg[3];refresh()
                    if last_log:logbutton.pack(anchor='w',pady=4)
                    status.set('Actualización completada. Actualiza Power BI.' if msg[1] else 'No se completó la actualización. Consulta al administrador.')
                    if msg[1]:messagebox.showinfo('Actualización completada','El Job terminó correctamente. Actualiza el informe de Power BI para ver los cambios.',parent=root)
                    else:messagebox.showerror('Error de actualización',msg[2]+'\nConsulta el registro si está disponible.',parent=root)
        except queue.Empty:pass
        root.after(150,poll)
    def close():
        if running:messagebox.showwarning('Actualización en curso','No cierres el programa mientras se ejecuta la carga.',parent=root)
        else:root.destroy()
    root.protocol('WM_DELETE_WINDOW',close);refresh();root.after(150,poll);root.mainloop()

if __name__=='__main__':
    if '--config' in sys.argv:config_ui()
    else:operator_ui()
