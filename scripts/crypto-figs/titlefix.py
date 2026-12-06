from style import tx
def head(main, sub, tsize=24, ssize=18):
    return tx(40,52,main,cls="t",size=tsize)+"\n"+tx(40,80,sub,cls="s",size=ssize)
