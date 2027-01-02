import json,subprocess,os
C='https://cdn.impultienda.ar/store-resources/'
V={'fr':'d86988a4-5329-4979-901e-4fed208b6983/1798733528362_ni-ritual-fr.mp4','da':'2d0df942-da79-44c2-8d43-cf6d1f0f9b5c/1798733564384_ni-ritual-da.mp4','he':'422ef322-1491-4444-81e7-7205ba21a347/1798733486334_ni-ritual-he.mp4','hr':'7064cbc1-6471-4813-9d34-d756584fa36e/1798855182392_ni-ritual-hr.mp4','nl':'a75b3f38-5803-49b1-af2d-e0eb70b1d612/1798855182419_ni-ritual-nl.mp4','it':'5d8c6774-a8b5-41ca-8191-363cb1919744/1798906724573_ni-ritual-it.mp4','pl':'96428c51-c50e-450b-a068-972d5d822e25/1798908850428_ni-ritual-pl.mp4'}
json.dump({L:{'video':C+v} for L,v in V.items()},open('media.json','w'))
