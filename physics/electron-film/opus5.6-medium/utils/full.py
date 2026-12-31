import sys,film,cv2
o=film.frame(float(sys.argv[1]));cv2.imwrite(sys.argv[2],(o[...,::-1].clip(0,1)*255).astype('uint8'))
