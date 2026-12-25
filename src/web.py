# Jeden soubor pro vlastní web: three.js vložený dovnitř. Spusť po src/build.py.
import os;R=os.path.dirname(os.path.abspath(__file__))+'/../'
s=open(R+'public/index.html',encoding='utf-8').read()
js=open(R+'public/vendor/three.min.js',encoding='utf-8').read().replace('</script','<\\/script')
tag='<script src="vendor/three.min.js"></script>';assert tag in s
open(R+'release/zajcobrani-hra.html','w',encoding='utf-8').write(s.replace(tag,'<script>'+js+'</script>'))
