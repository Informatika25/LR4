class graf:
    def  __init__(self, value):
        self.value = value
        self.children = []

    def add_child(self, child_node):
        self.children.append(child_node)
a = []
def glubina(graf):
    if a.count(graf.value) == 0:
        a.append(graf.value)
    for i in graf.children:
        if a.count(i.value) == 0:
            a.append(i.value)
        glubina(i)
bu = []
ab = []
def shirina(graf):
    if bu.count(graf.value) == 0:
        bu.append(graf.value)
        ab.append(graf)
    for i in ab:
        for x in i.children:
            if bu.count(x.value) == 0:
                bu.append(x.value)
                ab.append(x)

start = graf("A")
b = graf("B")
c = graf("C")
d = graf("D")
e = graf("E")
f = graf("F")
g = graf("G")
h = graf("H")
i = graf("I")
j = graf("J")
start.add_child(b)
start.add_child(c)
start.add_child(d)
b.add_child(e)
b.add_child(f)
c.add_child(f)
c.add_child(g)
d.add_child(g)
d.add_child(h)
d.add_child(i)
e.add_child(j)
f.add_child(j)
glubina(start)
shirina(start)

print(a)
print(bu)