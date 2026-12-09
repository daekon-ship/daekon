import re
p="/home/claude/daekon/public/latvanytervek/honositas-a-tol-z-ig/index.html"
s=open(p).read(); m=open("/home/claude/daekon/belso/latvanytervek/honositas-a-tol-z-ig/_terkep/terkep.html").read()
a=s.index("<!--TERKEP-->")+len("<!--TERKEP-->"); b=s.index("      <!--/TERKEP-->")
s=s[:a]+"\n      "+m+"\n"+s[b:]
open(p,"w").write(s); print("ok")
