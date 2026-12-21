# 下一次失败给第一次失败的深度折扣

**研究推导，待复核。** 取[对数幂下界](power.md)的三维最近邻临界自由 XY、方差归一磁场的 Wick 反设 W 和全部尺度选择。可将该页的结论加强为
$$
       \boxed{\quad
           \mathcal B_r\gtrsim
                    \frac{(\log r)^{11/9}}{(\log\log r)^{17/9}}
                     \qquad(r\text{ 充分大}).
       \quad}                                                        \tag{1}
$$
故 W 与全尺度 $D_r=O((\log r)^a)$、$a<2/9$ 不相容。结论是全尺度平方泡图的下界，仍不排除 W。

记 $L$ 为待检验泡图的二进指标，$P=1+\mathcal B_{2^L}/L\le L$，$b=\lceil\log_2 L\rceil$，$\eta=1/b$，$E=P b$，$R=2^{i_0}$ 为所选宏观尺度，$i_0\in[\lfloor L/3\rfloor,2\lfloor L/3\rfloor)$。设 $\delta=c_0/E^2$。普通桥从 $w_+$ 到 $w_-$，两端在离镜面 $R$ 至 $2R$ 的互为镜像的窗上，系数 $1/\sqrt{R^3X_R}$。$\vartheta$ 为镜面 $x_1=0$ 的反射。固定大的 $K$，只考虑完全留在 $Q_{KR}$ 内的路。以下一切取盒极限时先固定 $L$。

## 反射差与层源

在同一平面取四份独立折叠，参数乘积记为 $T$，在非正侧置零。记 $K_T(x,y)=\sqrt{T_xT_y}G^{\sqrt T J\sqrt T}_{xy}$，$J$ 为有限自由盒原临界耦合。对正侧 $x,y$，
$$
       \limsup_{\rm box}\|K_T(x,y)\|_4
                            \le G^-(x,y):=G(x-y)-G(x-\vartheta y).
$$
确实由 Ginibre，$K_T$ 逐项不超过每个单参数的核，将四次方拆成四份再用[单份折叠 (2)](../../sector/fold.md#有限图的折叠参数)。可让四个反射盒都覆盖原有限图，放大原图时也按 Ginibre。

取确定性源
$$
      V_y=\sqrt{A_R}\,\mathbf1_{\{y_1\ge1,\ y\in Q_{(K+1)R}\}}
                                  g_{2(y_1-1)} .
$$
对 $x\in Q_{(K+1)R}$，$\delta R/2\le x_1=h\le(K+1)R$，有
$$
 \boxed{\quad
  \limsup_{\rm box}\|(K_T w_+)_x\|_4\lesssim_K (h/R)\sqrt{A_R},
       \qquad
  \limsup_{\rm box}\|(K_T V)_x\|_4\lesssim_K E\sqrt{A_R}.
 \quad}                                                             \tag{2}
$$
第一式由 $h<R/2$ 时的[浅层差分](../../large-charge/foldcharge.md#浅层用差分)及其余位置的普通行和得到。第二式需要把横向整层差分相加。

取横向大方块 $D=[-8(K+1)R,8(K+1)R]^2\cap\mathbb Z^2$，令
$$
       C_j=|D|^{-1}\sum_{u,v\in D}G((j,u-v)).
$$
由[两类面反射](../../sector/fold.md#二点函数与平方泡图的直接推论)，$C_j$ 递减且凸。对 $1\le j\le 4(K+1)R$，
$$
           C_0-C_j\lesssim_K \sqrt E R^\eta j^{1/2-\eta}.
$$
确实，对横向坐标 $(u_1,u_2)$，由对角面反射向一轴集中位移的[位置比较](../../infrared/scale.md#自由态与两个方向的反射)，
$$
       G((j,u_1,u_2))\ge G((0,|u_1|+j,u_2)).
$$
在 $C_0-C_j$ 中每个横向差的系数至多一，故可对各 $u_2$ 在第一坐标直接望远镜，费用至多 $2\sum_{a=0}^{j-1}g_{\max(a,|u_2|)}$。对第二坐标求和，用[宏观振幅 (4)](power.md#尺度和局部振幅)的 $g_l\lesssim_K\sqrt E R^\eta(1+l)^{-3/2-\eta}$，得到所称估计。这只涉及固定倍数的宏观盒。

对 $1\le t\le(K+1)R$，各横向差在 $C_{|h-t|}-C_{h+t}$ 中的系数在所需范围内有正下界，且各项差非负。因此
$$
 \sum_{\substack{y\in Q_{(K+1)R}\\ y_1=t}}G^-(x,y)
  \lesssim_K C_{|h-t|}-C_{h+t}
  \lesssim_K \sqrt E R^\eta
             \min(h,t)\max(h,t)^{-1/2-\eta}.
$$
当 $h,t$ 可比时直接用与 $C_0$ 的差，否则由凸性在较大深度的固定比例处作一次差分。再乘 $g_{2(t-1)}$ 并在 $t=h$ 上下分别求和，得到 $C_K E(R/h)^{2\eta}\lesssim_K E$。这与逐点四阶范数上界及 Minkowski 给出 (2)。

## 六份按先后次序停止

同一普通桥上取六份独立折叠的生存试验。每一份从第一步开始，访问时按该处参数判定生存，至迟到达镜面必失败。按首次失败的步号排序，平手用固定规则。记最先两份为 $a,c$，其余四份参数相乘为前段的 $T$。估计时对所有有序 $a,c$ 求和，所以在给定下标后这些折叠样本仍按未筛选的独立律积分。

最早失败在深度 $\delta R$ 以内的质量至多 $C_K E\sqrt\delta$，由[首次失败](power.md#首次失败)中浅层估计对六份作并集即可。对于深度至少 $\delta R$，最早两份平手的质量为 $o(1)$。事实上平手意味着普通桥访问两份触面点集的交。逐点费用至多为 $C_K A_R$ 乘两份各自的访问概率之积，由[普通单访](erase.md#收尾)。一份访问概率在此深度至多 $C A_R\delta^{-3}$。所以总量至多 $C_K R^3 A_R^3\delta^{-6}=o(1)$，用 $D_R\lesssim E\le Lb$。

深部按二进倍率分层 $d\le x_1<2d$，从 $d=\delta R$ 开始，直至覆盖 $KR$。允许非整数端点。设
$$
                S_d=F_a\cap Q_{KR}\cap\{d\le x_1<2d\},
$$
其中 $F_a$ 是第 $a$ 份真空中的触面访问点集。记 $P_d$ 为最早失败在该层、最先两份编号为 $a,c$ 且严格先后的普通桥质量，已对全部样本平均，取自由盒上极限。写 $\Pi^T$ 为初始图边强 $\sqrt T J\sqrt T$ 上的普通开迹，**端腿包含 $\sqrt T$**。则
$$
             P_d\ \lesssim\
             \overline{\mathbb E}\,
                 \Pi^T_{w_+ V}(\gamma\cap S_d\ne\varnothing).
                                                                    \tag{3}
$$

确实在 $c$ 首次失败的入边 $y\to z$ 切开，因有严格更早的失败，该入边必存在。前段截至 $y$，已访问 $S_d$，且其每次访问均在其余四份试验中生存。保留这两个条件，去掉前段中 $a,c$ 的其它要求。后段从 $z$ 出发，去掉所有要求后其核按窗 $w_-$ 求和至多 $C_K\sqrt{A_R}$，用 Ginibre 恢复至原自由图。第 $c$ 份在 $z$ 的失败概率平均为 $g_{2z_1}$ 的有限盒版本，因前段已不再使用此份，可以直接积分。$z_1\ge0$ 且 $y_1\ge1$，故费用至多 $g_{2(y_1-1)}$。入边只有六种方向，每边强度有固定上界。用[带参数前段逐路放大 (7)](../../sector/fold.md#带参数的-simon-判据)，可把前段各次访问所乘的生存因子全部吸收进图与端腿，保留硬命中要求。于是终端 $y$ 的权正由 $V$ 控制，得到 (3)。

## 独立均衡测度的应用

沿用[深部容量 (7)](power.md#一份真空的深部容量)的 $\mathcal J$，逐层有
$$
          A_R\overline{\mathbb E}C_{\mathcal J}(S_d)
             \lesssim_K
            \frac{P^3 b^4}{L}\, E\sqrt{R/d}.                        \tag{4}
$$
所引证明中只需将 $S^+$ 换成 $\{d/2\le x_1\le3d\}\cap Q_{(K+1)R}$ 内的触面访问点，计数 (6) 右端换成 $C_K E\sqrt{R/d}$。这是因 $d^{-\eta}R^\eta\lesssim1$，所有试验半径都远小于 $d$。其余分段与去偏不变。所引文中 $N+Z$ 的固定幂控制可直接用整个深部点集，故除去概率为 $o(1)$ 的一个事件以后，同时有各 $S_d$ 的 $N+Z\le L^{c_1}$。例外在原始桥上、作 (3) 的放大**以前**去掉，只需支付一次原桥总质量乘例外概率。下文把 $P_d$ 限于非例外情形。

在四份乘积的初始图上，可把最大半径记成一，源改成
$$
           w_T=\sqrt T\left(\frac R d w_++\frac{1}{E}V\right).
$$
由 (2)，在距 $S_d$ 至多 $2^{L/64}+2$ 的点 $x$，写 $J'=\sqrt T J\sqrt T$，则
$$
         \limsup_{\rm box}\left\|\sqrt{T_x}
               \left(G^{J'}w_T\right)_x\right\|_4
                        \lesssim_K\sqrt{A_R}.
$$
源在该邻域中的逐点界由 $g_{2(y_1-1)}\lesssim A_R\delta^{-3}$、$X_R\gtrsim R$ 及 $D_R\lesssim E$ 得到。这些系数除以 $\sqrt{A_R}$ 后均比 $2^{-L/8}$ 小。为在[随机行和 (1)](random.md#结论)中去掉起点的 $\sqrt{T_x}$，将普通桥走第一步再按 Ginibre 恢复余图，有
$$
           (G^{J'}w_T)_x\le (w_T)_x+
                \tfrac{\beta_\chi}2 \sum_{u\sim x}
                               \sqrt{T_u}(G^{J'}w_T)_u .
$$
零步用第一项，非零步略去 $\sqrt{T_x}\le1$。故随机行和假设成立。此处 $S_d$ 来自与这四份均独立的 $a$，在其样本上固定 $S_d$ 后，按[随机图命中 (2)](random.md#结论)计算。由 $w_T$ 同窗展开中的交叉项，(3) 给出
$$
            P_d\lesssim_K \frac{d E}R
                \left(\frac{P^3 b^4}{L}E\sqrt{R/d}+L^{-10}\right)b^3 .
$$
另一个上界是去掉全部顺序要求，直接在原普通桥上用[确定图命中 (8)](shell.md#不需要行的最大值)与 (4)，此时没有 $dE/R$ 前因子。取两者较小者并对层求和。利用
$$
            \sum_d\sqrt{R/d}\min(1,dE/R)\lesssim\sqrt E ,
$$
可知所有深层的总贡献至多 $C_K P^3 b^7 E^{3/2}/L+o(1)$。有序下标对只有固定种。

最后，依[首次失败](power.md#首次失败)的次序，先取 $K$ 充分大使离开远盒代价小，再取 $c_0$ 充分小使浅层代价小，二者之和至多普通桥总质量正下界的一半。故必有
$$
          1\lesssim P^3 b^7 E^{3/2}/L = P^{9/2} b^{17/2}/L.
$$
得到 $P\gtrsim L^{2/9} b^{-17/9}$，再用泡图单调性即为 (1)。
