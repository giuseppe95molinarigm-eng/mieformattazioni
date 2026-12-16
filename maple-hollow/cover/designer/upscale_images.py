import sys, io, pikepdf, zlib
from pikepdf import PdfImage, Name
from PIL import Image, ImageFilter
src, dst, F = sys.argv[1], sys.argv[2], 3
pdf = pikepdf.open(src)
done = set()
def up(im, sharpen):
    im = im.resize((im.width*F, im.height*F), Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(1.2, 40, 2)) if sharpen else im
for page in pdf.pages:
    for obj in pdf.objects:
        if not isinstance(obj, pikepdf.Stream) or obj.get('/Subtype') != '/Image': continue
        if obj.objgen in done or obj.get('/Width', 0) < 2: continue
        smask = obj.get('/SMask')
        pim = PdfImage(obj).as_pil_image()
        if pim.mode not in ('RGB', 'L'): pim = pim.convert('RGB')
        is_mask = obj.get('/ColorSpace') == Name.DeviceGray and obj.get('/BitsPerComponent') == 8 and pim.mode == 'L'
        big = up(pim, pim.mode == 'RGB')
        if big.mode == 'RGB':
            b = io.BytesIO(); big.save(b, 'JPEG', quality=94, subsampling=0)
            obj.write(b.getvalue(), filter=Name.DCTDecode)
            obj.ColorSpace = Name.DeviceRGB
        else:
            obj.write(zlib.compress(big.tobytes()), filter=Name.FlateDecode)
            obj.ColorSpace = Name.DeviceGray
        obj.BitsPerComponent = 8
        for k in ('/DecodeParms', '/Decode'):
            if k in obj: del obj[k]
        obj.Width, obj.Height = big.width, big.height
        done.add(obj.objgen)
    break
pdf.save(dst)
print("upscaled", len(done))
