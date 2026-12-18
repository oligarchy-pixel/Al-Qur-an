# Menghimpun engine.html (video) dan sampul.html (sampul HD) daripada fail src/
import os
d=os.path.dirname(os.path.abspath(__file__))
r=lambda f:open(os.path.join(d,'src',f),encoding='utf-8').read()
open(os.path.join(d,'engine.html'),'w',encoding='utf-8').write(r('kepala.html')+r('kongsi.js')+r('enjin.js')+r('ekor.js'))
open(os.path.join(d,'sampul.html'),'w',encoding='utf-8').write(r('kepala.html')+r('kongsi.js')+r('sampul.js')+r('ekor.js'))
print('engine.html & sampul.html siap')
