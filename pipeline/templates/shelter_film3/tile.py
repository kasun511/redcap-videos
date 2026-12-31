import sys,cv2,numpy as np
I=[cv2.resize(cv2.imread(f),(432,768),interpolation=cv2.INTER_AREA) for f in sys.argv[2:]]; cv2.imwrite(sys.argv[1],np.hstack(I))
