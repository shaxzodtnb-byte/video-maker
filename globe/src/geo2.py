import sys;src=open('geo.py').read().split("def conn")[0].replace("'t7/","'tz/{Z}_").replace("os.makedirs('t7'","os.makedirs('tz'");exec(src)
import concurrent.futures as c2
V=dict(fuji=(138.35,139.0,34.9,35.6,12,.00025),mv=(-110.35,-109.85,36.8,37.15,13,.0001),lof=(12.75,13.5,67.8,68.1,12,.0002),tor=(-73.3,-72.6,-51.25,-50.8,13,.00015),gc=(-112.35,-111.8,35.95,36.35,13,.0001),mat=(7.4,7.95,45.8,46.1,13,.0001))
if __name__=='__main__':
    for n in sys.argv[1:] or V:patch('v_'+n,*V[n])
