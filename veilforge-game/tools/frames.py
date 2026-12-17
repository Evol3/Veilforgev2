"""The box style of the whole game: notched corners, a double line and a small stud in each corner. build.py puts these into the page as CSS variables.
Change a colour here and every box of that kind changes. line, inner line, stud, top and bottom of the filling, how solid it is"""
from urllib.parse import quote
KINDS=dict(base=('#a9a4e6','#5a549c','#ffb9a0','#37306b','#221d49',.9),lite=('#8f8ad0','#4d4788','#8f8ad0','#453d80','#322b64',.72),steel=('#eef3fb','#8b96ae','#ffffff','#aab6cc','#5c677f',1),vio=('#e2c9ff','#8a55dc','#ffffff','#9a68ea','#4f2f9c',1),gold=('#fff0b8','#b8842c','#ffffff','#f0c257','#93661d',1),teal=('#b9fff0','#2c9c88','#ffffff','#3cc4a8','#1b6f66',1),hot=('#ffd9b0','#d8561e','#ffffff','#ff9a3c','#e8541f',1),off=('#716c9c','#3f3a66','#716c9c','#3a3560','#2c284c',.85),now=('#ffe9a8','#b8842c','#ffffff','#5a4a86','#3a2f66',.95))
def svg(k,small=False):
  a,b,d,f,g,o=KINDS[k];n=10 if small else 14;S=96
  # a box with cut corners, m in from the edge
  def box(m,c):return f'M{m+c} {m}H{S-m-c}L{S-m} {m+c}V{S-m-c}L{S-m-c} {S-m}H{m+c}L{m} {S-m-c}V{m+c}Z'
  studs='' if small else ''.join(f'<path d="M{x-6} {y}L{x} {y-6}L{x+6} {y}L{x} {y+6}Z" fill="#1a1638" stroke="{a}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="2" fill="{d}"/>' for x in(13,S-13) for y in(13,S-13))
  steps='' if small else ''.join(f'<path d="{p}" stroke="{b}" stroke-width="2" fill="none"/>' for p in(f'M24 9H31V13M9 24V31H13',f'M{S-24} 9H{S-31}V13M{S-9} 24V31H{S-13}',f'M24 {S-9}H31V{S-13}M9 {S-24}V{S-31}H13',f'M{S-24} {S-9}H{S-31}V{S-13}M{S-9} {S-24}V{S-31}H{S-13}'))
  return 'url("data:image/svg+xml,'+quote(f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}"><linearGradient id="g" x2="0" y2="1"><stop stop-color="{f}"/><stop offset="1" stop-color="{g}"/></linearGradient><path d="{box(1,n)}" fill="#15112e" fill-opacity="{o}"/><path d="{box(3,n)}" fill="url(#g)" fill-opacity="{o}" stroke="{a}" stroke-width="3"/><path d="{box(8,n-2)}" fill="none" stroke="{b}" stroke-width="2"/>{steps}{studs}</svg>',safe="/:=',() ")+'")'
css=lambda:':root{'+''.join(f'--f-{k}:{svg(k)};--s-{k}:{svg(k,True)};' for k in KINDS)+'}'
