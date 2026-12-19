import gm10,sys
for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
    gm10.build(n,f'/home/claude/dco/exam/c10_maths_model{n}.pdf')
print('done')
