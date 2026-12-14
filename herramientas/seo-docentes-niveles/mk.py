import subprocess,os
from PIL import Image
EB={'dpp':('/home/claude/ebook-docentes-preescolar-primaria.pdf',[3,7,11]),'dsm':('/home/claude/ebook-docentes-secundaria-media.pdf',[4,7,11]),'dor':('/home/claude/ebook-docentes-orientador.pdf',[5,8,10]),'ddi':('/home/claude/ebook-docentes-directivos.pdf',[5,8,10])}
for k,(pdf,pp) in EB.items():
    subprocess.run(['pdftoppm','-r','130','-f','1','-l','1','-png',pdf,f'{k}c'],check=True)
    c=[f for f in os.listdir('.') if f.startswith(f'{k}c')][0]
    Image.open(c).convert('RGB').resize((720,1019),Image.LANCZOS).save(f'og-ebook-{k}-portada.png',optimize=True)
    for i,p in enumerate(pp):
        subprocess.run(['pdftoppm','-r','110','-f',str(p),'-l',str(p),'-png',pdf,f'{k}p{i}'],check=True)
        f=[x for x in os.listdir('.') if x.startswith(f'{k}p{i}')][0]
        Image.open(f).convert('RGB').resize((640,905),Image.LANCZOS).save(f'og-ebook-{k}-p{i+1}.png',optimize=True)
print(sorted(x for x in os.listdir('.') if x.startswith('og-')))
