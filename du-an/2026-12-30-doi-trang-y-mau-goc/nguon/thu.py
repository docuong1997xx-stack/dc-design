import cv2; from khop import *
L={'tram':[('TRẠM BIA BA MIỀN','Se',700,840,975,100,1100,110),('ĐỒI TRĂNG','Sa',400,975,1010,440,760,110),('CHÍNH THỨC MỞ BÁN TỪ','Sa',700,1085,1140,260,940,120),('31/12/2026','Se',700,1200,1345,230,970,180),('Phong vị Hà Nội nơi đảo ngọc','SeI',400,1430,1492,250,950,110),('BIA HƠI HÀ NỘI · ẨM THỰC BA MIỀN','Sa',400,1505,1552,260,940,110),('164 đường 30/4, Dương Đông, Phú Quốc','Sa',400,1622,1670,230,970,110),('HOTLINE: 0902 804 804','Sa',700,1685,1742,250,950,120)],
'dt79':[('NHÀ HÀNG','Sa',600,268,336,220,680,130),('ĐỒI TRĂNG','Se',700,336,442,130,770,130),('PHÒNG VIP','Sa',700,500,550,300,600,130),('VIP DINING ROOM','Sa',400,564,592,300,600,120),('Ẩm thực ba miền · Bia tươi','Se',400,1275,1325,200,700,120),('PHỤC VỤ TỪ','Sa',600,1342,1398,280,620,130),('17H','Se',700,1405,1550,260,640,130),('HẰNG NGÀY','Sa',600,1550,1615,250,650,130),('0902 804 804','Sa',600,1680,1750,260,640,130)],
'mon':[('TRẠM BIA BA MIỀN','Se',700,35,100,260,820,130),('Không thử dù chỉ 1 lần!','SeI',700,103,150,300,780,130),('Ghiền đó!!','SeI',700,150,208,380,700,130)]+[(a,'SeI',700,y,y+50,x0,x0+430,130) for a,y,x0 in(('Cua',532,70),('Tôm khô sấy',532,560),('Cá thòi lòi',952,70),('Vộp rừng',952,560),('Phá lấu rau rừng',1374,70),('Gỏi cá giỏi',1374,560))]+[(a,'Sa',400,y,y+32,x0,x0+430,120) for a,y,x0 in(('Crab',588,70),('Dried shrimp',588,560),('Mudskipper',1009,70),('Mangrove clams',1009,560),('Braised offal with wild greens',1430,70),('Local fish salad',1430,560))]}
if __name__=='__main__':
    for n,l in L.items():
        g=cv2.imread(f'../{n}/g.jpg'); v=g.copy()
        for t,f,w,y0,y1,x0,x1,ng in l:
            o=do(g,y0,y1,x0,x1,ng); print(n,t,[int(q) for q in o],[round(float(q),1) for q in dat(t,f,w,o)]); cv2.rectangle(v,(int(o[0]),int(o[2])),(int(o[1]),int(o[3])),(0,0,255),1)
        cv2.imwrite(f'do-{n}.jpg',v)
