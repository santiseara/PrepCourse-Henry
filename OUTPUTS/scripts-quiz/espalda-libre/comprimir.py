import io,base64,json,sys
from PIL import Image
I='img/';W='work/'
plan={
 'genF':(I+'female-gender-image.1e1e431e357ba5e1201f.png',150,75),
 'genM':(I+'male-gender-image.3f9b6b03c220f230d3a4.png',150,75),
 'rojo1':(I+'man_standing_red.webp',400,58),'rojo2':(I+'neck_pain_red.webp',380,45),
 'rojo3':(I+'woman_red.webp',420,58),'rojo4':(I+'wheelchair_red._2webp.webp',380,45),
 'caminoF':(I+'improvement_example_female.webp',480,60),'caminoM':(I+'improvement_example_male.webp',480,60),
 'ejercF':(I+'pain_exercise_female.webp',480,60),'ejercM':(I+'pain_exercise_male.webp',480,60),
 'posturaF':(I+'improving_posture_female.webp',480,60),'posturaM':(I+'improving_posture_male.webp',480,60),
 'analisis':(W+'analisis_postura.png',520,70),
 'semanasF':(I+'improvement_4weeks_female.webp',480,60),'semanasM':(I+'improvement_4weeks_male.webp',480,60),
 'adF':(W+'antes_despues_female.png',480,60),'adM':(W+'antes_despues_male.png',480,60),
 'dolorF':(I+'back_pain_before_female.webp',380,60),'dolorM':(I+'back_pain_before_male.webp',380,60),
 'bienF':(I+'back_pain_after_female.webp',380,60),'bienM':(I+'back_pain_after_male.webp',380,60),
 'resF1':(I+'ba_before-after-female-1.webp',400,58),'resF2':(I+'ba_before-after-female-3.webp',400,58),'resF3':(I+'ba_before-after-female-4.webp',400,58),
 'resM1':(I+'ba_before-after-male3.webp',400,58),'resM2':(I+'ba_before-after-male4.webp',400,58),'resM3':(I+'ba_before-after-male5.webp',400,58),
}
out={};tot=0
for k,(f,w,q) in plan.items():
    im=Image.open(f).convert('RGBA')
    if not k.startswith('rojo'):
        _b=Image.new('RGBA',im.size,(255,255,255,255)); _b.alpha_composite(im); im=_b.convert('RGB')
    if k.startswith(('semanas','postura')): im=im.crop((0,0,im.width,int(im.height*0.86)))
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=4); d=b.getvalue(); tot+=len(d)
    out[k]={'src':'data:image/webp;base64,'+base64.b64encode(d).decode(),'w':im.width,'h':im.height}
    im.save(f'final/{k}.webp','WEBP',quality=q,method=4)
json.dump(out,open('imgs.json','w'))
print('bytes',tot,'b64',sum(len(v['src']) for v in out.values()))
