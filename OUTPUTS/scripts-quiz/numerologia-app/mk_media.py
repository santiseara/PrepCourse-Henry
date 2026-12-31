import json,subprocess,os
C='https://cdn.impultienda.ar/store-resources/'
V={'fr':'d86988a4-5329-4979-901e-4fed208b6983/1798733528362_ni-ritual-fr.mp4','da':'2d0df942-da79-44c2-8d43-cf6d1f0f9b5c/1798733564384_ni-ritual-da.mp4','he':'422ef322-1491-4444-81e7-7205ba21a347/1798733486334_ni-ritual-he.mp4'}
json.dump({L:{'video':C+v} for L,v in V.items()},open('media.json','w'))
