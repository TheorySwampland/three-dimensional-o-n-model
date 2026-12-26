# 一次平台抬升保持带帽通道的对偶

**研究推导，待复核。** 用[两轨重接](seam.md)的 $a,L,i=(g,k),U,V,Z,D$。在物理 Lorentz 网中，对任一满足同样条件的 $j=(g+f,k)$，写 $U_1,D_1$ 为新上外部和新带帽代数，$Y=V\vee Z$ 不动。以下证明的步骤对应 [Ising 的一次抬升](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Terrace.lean#L78)，在费用处只用一份固定宽高比的平面口。所有量均对同一聚点和超滤定义。

设 $0\le f\le\beta$，$\operatorname{supp} f$ 紧含于 $(0,L)\cap\operatorname{int}\{g=c\}$，两轨间隙的共同下界为 $\delta>0$，且 $1024\beta\le\delta$，$\beta>0$。则
$$
                         \boxed{\quad
          D'=U\vee Y\quad\Longrightarrow\quad D_1'=U_1\vee Y .
                         \quad}                                     \tag{1}
$$
同理，交换上下两轨可将 $k$ 降低。若支撑为空是平凡情形。若支撑触及多个平坦区间，由正余量只涉及有限个分支，逐一完成即可。每次把增量限到相应分支，其余置零，因有正余量仍为 Lipschitz。中间间隙下界不低于最末间隙。因此以下只需一个区间。

## 平面框的任意固定比例

给定开区间 $I\Subset J$ 及 $0<d<H$，置 $P=J\times(0,H)$，$P^-=J\times(-H,0)$，$G=I\times(0,d)$。均有界。则
$$
                   c(\mathcal R(P^-),\mathcal R(P)';\mathcal R(G))
                                      <\infty .                     \tag{2}
$$
这里只要求每份固定几何的有限性。按[物理薄口 (1)](physical.md#先选原格放置再在同一物理空间回转)，单次压缩落在对应闭支撑的物理外代数中，矩形上即为开内部代数，见[曲边和折线区域的精确对偶 (2)](../cofinal/exact.md#所有边界位置的对偶)。所以只需把[原格扫掠式 (2)](../armmotion/window.md#一次给定任意远区)的三角形改为梯形。在 $J$ 内取紧含 $\overline I$ 的稍大有界开区间 $I_1$，用非负连续折线 $u(x)$，在 $\overline I$ 等于一，在 $\overline I_1$ 外为零，中间线性。依次加入 $0<z<s\,u(x)$，$0\le s\le d$。以 $P^-$ 为第一条件，其在 $P\cup P^-$ 中的其余部分作逆序的另一条件，水平公共边按格胞平移的零测例外处理。两个熵增量之和在末端上盖原格 $I(G:(P\cup P^-)^c\mid P^-)$。对根先积分格胞平移，再对每段累加双方读数，权重 $u(x)\,ds\,dx$，即为所引公式。

外框各边、梯形四个折点和三段中点的相对间隔有固定正下界，活动图形的两侧角均在 $(0,2\pi)$ 的固定紧区间内，允许 $s\downarrow0$ 时趋向平角。按[凹凸角的双侧局部式 (2)](../secant/corner.md#局部式)，各半段向相应无限角的替换误差按原格弧长积分后是 $O(1/N)$，$N$ 为逆格距。这里用[每档费用一致上界 (11)](../selection/bootstrap.md#闭口与局部求和)，常数可依赖本段全部固定宽高。两无限角读数逐点相消，竖向总位移为 $Nd$，故均角费用有界。按物理薄口的逐格选角、超滤极限角回转及有限输出二次式即得 (2)。更准确地，固定 $I,J,H$ 及 $0<d_0<H$ 后，对每个 $0<d\le d_0$，(2) 左边至多为 $C(I,J,H,d_0)d$，因同一角度紧区间、边长与相合半径下界可在整个 $[0,d_0]$ 内使用。不要求 $H$ 也趋于零时有同一个常数。

## 一块完全在平面内的开口

取 $\operatorname{supp} f\subset I\Subset J\Subset(0,L)\cap\operatorname{int}\{g=c\}$。用变换
$$
      F_\rho(q,x,v)=(\rho q,x,c+v/\rho),\qquad
               d=2\rho\beta,\qquad H=4\rho\beta
$$
及上节 $P,P^-,G$。以下把 $F_\rho$ 所送的平面代数仍写作 $R_\rho(S)=\mathcal F(F_\rho\operatorname{dev} S)$。置
$$
    X=R_\rho(G),\qquad T=R_\rho(P),\qquad
    C=R_\rho(P\setminus\overline G),\qquad
    O=\mathcal F\big(\mathcal D_j\cap
                 F_\rho\operatorname{dev}((\overline G)^c)\big),
$$
$\mathcal D_i,\mathcal D_j$ 是两份实际带帽区域。对充分小的固定 $\rho>0$，有
$$
 \begin{gathered}
    R_\rho(P^-)\subset U,\quad T\subset D,\quad
    C\subset O\subset D_1,\quad [O,X]=0,\quad
    C\vee X=T,\qquad C=T\cap X',\\
                     O\vee X=D,\qquad U_1\subset U\vee X .          \tag{3}
 \end{gathered}
$$

先验几何。倾斜正片 $F_\rho(\{0\}\times P)$ 上有 $q=\rho z$、$v=c+z/\rho$，其中 $0<z<4\rho\beta$。该片在上内侧，因为 $g$ 在 $\overline J$ 的固定邻域内为 $c$，其余横坐标的正距平方除以 $q$ 趋于无穷。负片同样在上外部。正片还在下内侧，且与整个时间零闭尾严格类空。事实上在 $q=0$、$x\in\overline J$、$c\le v\le c+4\beta$ 上，前者有间隙 $\delta-4\beta$。后一项用[尾点平方不等式](seam.md#几何与三个等式)，当尾点高度为 $z_0>0$ 时类空间隔平方至少 $z_0(\delta-4\beta)$。在 $z_0=0$ 时因 $\overline J$ 离开端点，水平距离仍有正下界。排除足够远的点后按紧性得一致严格余量。故小 $q$ 保持两项。整份正片在 $\mathcal D_i$ 内。由协变的水平投影和开邻域包含，$R_\rho(P^-)\subset U,T\subset D$。

实际还可在 $F_\rho\operatorname{dev}P$ 内取同样的包含。其点的两光坐标在变换前均属于 $(0,4\rho\beta)$，横坐标在 $J$ 内，上段原样成立。每一个改变的轨点 $(0,x,g(x)+f(x))$ 在 $F_\rho$ 前的时间零影盘，中心 $(x,\rho f(x)/2)$，半径 $\rho f(x)/2$。故闭影盘在 $\overline G$ 内，除去 $z=0$ 的点后全在 $G$ 中。这里用到了支撑距 $I^c$ 的严格余量。于是上内侧中、在 $F_\rho\operatorname{dev}((\overline G)^c)$ 的点仍在新上内侧。确实它同所有改动后轨点严格类空，因两份时间零闭影盘不交，而原有的其它轨点没有变动。由 $q>0$、剖面有界及严格不等式得出。故 $C\subset O\subset D_1$，且 $[O,X]=0$。

由三条矩形边的去缝，$C\vee X=T$。同时
$$
       \mathcal R((\overline{P\setminus\overline G})^c)
                       =\mathcal R((\overline P)^c)\vee\mathcal R(G)
$$
也是去直缝，左边括号指 $P\setminus\overline G$ 的闭包之补。对两个有限折线片的[精确对偶](../cofinal/exact.md#所有边界位置的对偶)和协变性给 $C=T\cap X'$。这里只用了开矩形与去掉触底开口后的连通折线片。

## 两次图传播

取一张类空图 $\Sigma$ 同时包含旧两轨、时间零闭尾及 $F_\rho$ 送来的闭片 $\overline G$。在[通过两轨及尾部的图](seam.md#一张通过轨和尾的图)中再作一次同样的 Lipschitz 延拓即可。补充核对新增片。它本身在类空平面中，同下轨和尾部由刚才的紧性有一致严格余量。与上轨在平台处的比较，若横向距离为 $x-y$，平面高度为 $z$，间隔平方为
$$
                           (x-y)^2+z^2 .
$$
同时纵坐标之差为 $z(\rho+\rho^{-1})/2$，故对每个固定 $\rho>0$ 有严格小于一的共同时间斜率。与平台以外的上轨因正距和小 $q$ 也有一致余量。这验证了全图的存在。

图上任一点，若不是所添闭片的点，就在 $F_\rho\operatorname{dev}((\overline G)^c)$ 内。否则其撤去 $F_\rho$ 后的时间零影盘同 $\overline G$ 有交，违反同一严格类空图的两点分离。对 $\mathcal D_i$ 中任一点，其在图上的所有因果影仍在 $\mathcal D_i$ 中。轨道一项见[通道重接](seam.md#一张通过轨和尾的图)，闭尾上的点也不能与它因果相连，因为 $\mathcal D_i$ 在开类空补的内部。因此各个影点要么在 $O$ 的定义区域，要么在所添闭片且 $q>0$，后者在 $F_\rho$ 的开片 $P$ 内。因此 $D\subset O\vee T=O\vee X$。反向包含已知。

对新上外部中任一点，考察同一图上的因果影。若 $q<0$，就在旧上外部。若 $q>0$，影点在旧上内侧却不在新上内侧，所以必与至少一个改动后的轨点因果相连。由上段，它只能在所添闭片上。由新轨点的影盘除底边外严格落入 $G$，此处就在开口中。若 $q=0$，影点为旧上轨上被改动的一点，原位置在倾斜平面内。取该点的一只小平面盘，上半在 $G$ 内，下半在旧上外部，按[直缝删除](../cofinal/exact.md#切开任意有限条直线)即可补出点的邻域。整图传播给 $U_1\subset U\vee X$。这完成 (3)，对应 [Ising 的倾斜平台几何](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Pulse/NotchPatch.lean#L68)。

## 两次相对闭性传递

记 $d_X(A)=(A\vee X)'$。$C\vee X=T$ 且 $C=T\cap X'$，故 $d_X^2(C)=C$。由 (2)、(3) 得
$$
          c(d_X(O),d_X(C);X)
              =c(D',T';X)\le c(U,T';X)<\infty .
$$
这里 $U\subset D'$，$D'\subset T'$；最后的有限性用 $R_\rho(P^-)\subset U$。因此用[闭性传递 (5)](complement.md#有限费用传递相对闭性)于 $C\subset O$，得
$$
           O=(D'\vee X)'=(U\vee X\vee Y)'=d_Y(U\vee X).
$$
这里用了旧对偶。故 $d_Y^2(O)=O$，因为 $U\vee X$ 与 $Y$ 对易，而且对任意与 $Y$ 对易的 $A$ 有 $d_Y^3(A)=d_Y(A)$。由[两轨重接 (1)](seam.md#几何与三个等式)还知 $D_1\vee Y=U_1'$。

再用[单向对偶 (2)](complement.md#从辅助槽返回原测试代数)及[对易端对称性](../fixed/matrix.md#定义与结论)，
$$
 \begin{aligned}
   c(O,D_1;Y)
       &\le c(d_Y(U\vee X),d_Y(U_1);Y)\\
       &\le c(U_1,U\vee X;Y)\le c(U,U\vee X;Y)\\
       &=c(U,U\vee Y;X)\le c(U,T';X)<\infty .
 \end{aligned}
$$
最后 $U\vee Y=D'\subset T'$。因而 $c(d_Y(D_1),d_Y(O);Y)$ 也有限。再次用闭性传递，得 $D_1=d_Y^2(D_1)=(U_1\vee Y)'$，即 (1)。所需循环性来自每个测试开集和 $C$ 内都有非空开盒，有限矩阵逼近见[物理共同输出](physical.md#开区中的共同有限输出)。全过程先固定变化，再选一次足够小的 $\rho$，没有要求 (2) 的上盖对 $\rho\downarrow0$ 一致。
