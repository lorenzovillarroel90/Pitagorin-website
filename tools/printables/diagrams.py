"""Countable examples. Diagram coordinates are confined to the first step of a lesson."""
from dibujo import INK, SOFT, SUN, WARM, WHITE
from dibujos import stars, blocks


def place(b, *rows):
    for i, label in enumerate(["Centenas", "Decenas", "Unidades"]):
        x = 137 + 160*i
        b.mid(x, 235, label, 15, 900, b.dark)
        for j, number in enumerate(rows):
            y = 247+j*52
            b.box(x-64, y, 128, 45, 10, WHITE)
            b.mid(x, y+32, str(number)[i], 26, 900)
            if len(rows) == 1:
                b.mid(x, 329, int(str(number)[i]) * 10**(2-i), 21, 900, b.dark)


def base_ten(b, h, t, u):
    for x, name, count in zip([139,302,457], ["centenas","decenas","unidades"], [h,t,u]):
        if count:
            blocks(b, name, count, x, 266, compact=True)
        else:
            b.mid(x, 273, "0", 22, 900, SOFT)
        b.mid(x, 328, f"{count} {name}", 15, 800)


def jumps(b, start, *steps):
    total = sum(abs(step) for step in steps)
    x, val = 100, start
    b.line(x, 287, 495, 287, SOFT, 1.5)
    for i in range(len(steps)+1):
        b.box(x-6, 281, 12, 12, 6, SUN, INK, 1.1)
        b.mid(x, 323, val, 20, 900)
        if i < len(steps):
            change = steps[i]
            end = x+395*abs(change)/total
            b.arrow(x+7, 263, end-7)
            b.mid((x+end)/2, 247, f"+{change}", 17, 900, b.dark)
            val += change
            x = end


def near_double(b, n):
    for i in range(2):
        stars(b, 132, 252+i*52, n+i, 36, n)
        b.mid(477, 259+i*52, n+i, 21, 900, b.dark)
    b.box(132+n*36-18, 285, 36, 38, 6, None, b.dark, 1.5)


def groups(b, number, per_group, remainder=0):
    width = min(115, 455/(number+bool(remainder)))
    for i in range(number):
        cx = 297.5 + (i-(number-1+bool(remainder))/2)*width
        b.box(cx-width/2+5, 226, width-10, 106, 13, WHITE, b.dark, 1)
        for j in range(per_group):
            cols = 2 if per_group < 5 else 3
            rows = (per_group+cols-1)//cols
            x = cx+(j%cols-(cols-1)/2)*22
            y = 279+(j//cols-(rows-1)/2)*27
            b.star(x, y, 9.2, SUN, INK, 1)
    if remainder:
        stars(b, cx+width-(remainder-1)*11, 278, remainder, 22)


def rows(b, count, n, split):
    for i in range(count):
        stars(b, 258-(n-1)*11, 278+(i-(count-1)/2)*21, n, 22)
    y = 278 + (split-count/2)*21
    b.line(111, y, 404, y, SOFT, 1.1, [4,3])
    b.mid(465, y-14, f"{split} × {n}", 16, 900, b.dark)
    b.mid(465, y+22, f"{count-split} × {n}", 16, 900, b.dark)


def columns(b, left, op, right, result, carry=""):
    """Align place values even when the product has an extra digit."""
    x = 332
    for y, digits in [(256,left), (290,right), (335,result)]:
        for i, digit in enumerate(reversed(str(digits))):
            b.mid(x-35*i, y, digit, 25, 900, b.dark if y == 335 else INK)
    b.mid(x-35*len(str(left))-10, 290, op, 24, 900)
    b.line(204, 301, 354, 301, INK, 1.8)
    if carry:
        b.box(x-47, 209, 24, 23, 6, SUN)
        b.mid(x-35, 226, carry, 16, 900)
        b.arrow(313, 220, 389)
        b.text(400, 226, "Decena nueva", 13, 800)


def exchange(b, tens, units):
    blocks(b, "decenas", tens, 125, 261, compact=True)
    blocks(b, "unidades", units, 211, 261, compact=True)
    b.arrow(250, 261, 293)
    blocks(b, "decenas", tens-1, 347, 261, compact=True)
    for i in range(2):
        blocks(b, "unidades", (10+units)//2, 461, 246+i*30, compact=True)
    b.mid(156, 324, f"{tens} decenas y {units} unidades", 14.5, 900, b.dark)
    b.mid(428, 324, f"{tens-1} decenas y {10+units} unidades", 14.5, 900, b.dark)


def bars(b, left, right, total):
    cut = 100 + 395*left/(left+right)
    b.mid(297.5, 245, total, 19, 900, b.dark)
    for x, w, v, fill in [(100,cut-100,left,WHITE), (cut,495-cut,right,WARM)]:
        b.box(x, 263, w, 53, 0, fill, INK, 1.4)
        b.mid(x+w/2, 297, v, 20, 900)


def compare(b, small, large):
    for i, value in enumerate([large,small]):
        width = 339*value/large
        b.box(101, 225+i*62, width, 43, 6, WHITE, b.dark, 1.5)
        b.mid(101+width/2, 254+i*62, value, 19, 900)
    b.box(101+width, 287, 339-width, 43, 6, WARM, b.dark, 1.5)
    b.mid(101+(width+339)/2, 316, "?", 20, 900)
    b.text(451, 316, "de más", 14, 800)


def tens(b, n):
    for i in range(n):
        stars(b, 166, 244+i*35, 10, 29)
        b.mid(466, 250+i*35, "10", 17, 900, b.dark)


def array_split(b):
    for i in range(3):
        stars(b, 119, 239+i*38, 10, 26)
        stars(b, 404, 239+i*38, 2, 26, 0)
    b.line(379, 220, 379, 337, b.dark, 1.5, [3,3])
    b.mid(493, 284, "3 filas", 16, 900, b.dark)

def column_key(b, left, operator, right, result, carry):
    b.box(427, 598, 121, 96, 7, WHITE)
    if carry:
        b.box(474, 600, 17, 17, 4, SUN)
        b.mid(482, 613, carry, 13, 900)
    for y, digits in [(633,left), (656,right), (685,result)]:
        for i, digit in enumerate(reversed(str(digits))):
            b.mid(511-i*29, y, digit, 18, 900, b.dark if y == 685 else INK)
    b.mid(452, 656, operator, 18, 900)
    b.line(443, 664, 525, 664, INK, 1.4)
