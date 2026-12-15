import glob,os,yaml,warnings,collections,numpy as np,rebound
warnings.simplefilter("ignore")
ref={}
for d in sorted(glob.glob("outputs/SS_800MP_1000TP_10Myr_PSD2*_lorentzian")):
    n=d.split('10Myr_')[1][:-11]; psd,pl=n.split('_')
    c=yaml.safe_load(open(d+'/config.yaml'))
    m={}
    if os.path.exists(d+'/run_metadata.yaml'): m=yaml.safe_load(open(d+'/run_metadata.yaml'))
    sa=rebound.Simulationarchive(f"{d}/{os.path.basename(d)}.bin")
    s=sa[0]
    first=2 if s.particles[1].name=="GP" else 1
    xv=np.array([[p.x,p.y,p.z,p.vx,p.vy,p.vz,p.m] for p in [s.particles[k] for k in range(first,s.N)]])
    if psd not in ref: ref[psd]=(n,xv)
    r=ref[psd][1]
    same = xv.shape==r.shape and np.abs(xv[:,:6]-r[:,:6]).max()
    gp = s.particles[1] if first==2 else None
    info=""
    if gp:
        o=gp.orbit(primary=s.particles[0]); info=f"gp m={gp.m/s.particles[0].m*332946:.2f}Me a={o.a:.4f} e={o.e:.1e}"
    print(n,"|",info,"| ic diff vs",ref[psd][0],same,"| mdisk",f"{xv[:,6].sum()*332946:.4f}","|",s.integrator,"dt",s.dt,"rcrit",next((getattr(getattr(s,o,s),k) for o,k in (("ri_mercurius","r_crit_hill"),("ri_mercurius","hillfac"),("integrator","r_crit_hill")) if hasattr(getattr(s,o,None),k)),getattr(s.integrator,"__dict__",None)),"exit",s.exit_max_distance,"| cfg maxt",c['integration']['maxtime'],"a",(c.get('giant_planet') or {}).get('a'),"seed",c['simulation']['random_seed'],"|",{k:v for k,v in m.items() if not isinstance(m[k],(dict,list))})
