/tmp/b3/bin/python -c "
import sys
from PIL import Image
k=sys.argv[1:];c=4;n=(len(k)+c-1)//c;o=Image.new('RGB',(c*420,n*420))
for i,x in enumerate(k):
    im=Image.open(f'/home/user/vu/build/r/{x}.png').convert('RGB');im.thumbnail((420,420));o.paste(im,(i%c*420,i//c*420))
o.save('/tmp/o.jpg',quality=88)" "$@"
