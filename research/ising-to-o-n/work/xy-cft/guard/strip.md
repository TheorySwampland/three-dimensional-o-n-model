# 每个固定方向都能用一对矩形读取完整条带率

**原格定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。按[固定方向的定义](../armmotion/direction.md)在切向 $\nu$ 上取两座长 $T$、深 $H$、间隙 $w$ 的对齐矩形，记其量子互信息的格胞平移平均为 $J_\nu(H,T,w)$，条带缺额为 $i_\nu(w)=\sigma_\nu-\sigma_\nu(w)$。下式对方向一致，也可作方向平均，$z$ 在紧正区间内，
$$
 \boxed{\begin{aligned}
   0\le i_\nu(w)&\le C/w && (w\ge1),\\
   \left|R i_\nu(zR)-D^{-2}J_\nu(DR,D^2R,zR)\right|
               &\le C_z/D &&(zR\ge 2,\ D\ge100(1+z)).
 \end{aligned}}                                                     \tag{1}
$$
不要求 W、$V^\sharp$ 有界或方环闭口上界。由此补上[原先撤回的一向](../modular/rate.md)并去掉其中的尺度费用。方法沿用 Ising II 的[带保护及共同读数的四项切分](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Partition/Sum.lean#L59)。把贯穿切口改成两端收窄的图形，可用[尖端分离](cone.md)降低间隙损失。

## 长矩形的三项熵

本页省去 $\nu$。由[条带率存在性和有限性](../modular/mean.md#先做原坐标和外部)，$i$ 非负、递减、凸，趋于零。在同一次格胞平移下，用 $C_0$ 表示间隙，$Z_0$ 表示整个外接矩形的纯化系统。纯性给
$$
       J(G,T,w)=2S(T,G)-S(T,2G+w)-S(T,w)+I(C_0:Z_0).
$$
对于固定 $G\ge w\ge1$ 送 $T\to\infty$，前三项除以 $T$ 趋于 $i(w)-2i(G)+i(2G+w)$。由[矩形分离 (1)](square.md)，$J(G,T,w)\le C(1+T/w)$ 于 $T\ge G$。用最后一项非负，先送 $T$ 再送 $G$，得到 (1) 第一行。另将间隙的两端各裁掉长 $G$，裁去处只付 $O((1+w)(1+G))$ 的单点熵。余下部分到外部间隙至少 $G$，故最后一项至多为 $C(1+T/G)+O((1+w)(1+G))$。因此
$$
        i(w)-C/G\le\liminf_{T\to\infty}J(G,T,w)/T
       \le\limsup_{T\to\infty}J(G,T,w)/T\le i(w)+C/G.              \tag{2}
$$

反向复制时，在两条长 $nT+(n-1)H$、深 $H$ 的矩形中，各留 $n$ 个长 $T$ 的对齐段，相邻相隔 $H$。同侧各段按次序与前段的互信息至多 $C(1+T/H)$，两侧共同熵用次可加。按 (2) 送 $n$ 得
$$
          \frac{J(H,T,w)}{T+H}\le i(w)+C/H
                             \qquad(T\ge H\ge w\ge1).              \tag{3}
$$

## 读外侧保护片，再读贯穿切口

取 $0<d\le w/8$，$1\le w\le G$，$L\ge 8G$。先固定 $n$，在充分大的时间对称自由盒中取两条长 $nL$、深 $G$、缝宽 $w$ 的矩形 $A,B$。同一刚性放置后按格点读，边界约定只改零测平移。欲证
$$
          J(G,nL,w)\le nJ(G+2d,L+2G,w-2d)
                           + C n [1+\log(L/d)].                    \tag{4}
$$
每条上的坐标为 $0<x<nL$，$0<h<G$，深度 $h$ 从面向间隙的一边起算。对 $j=1,\ldots,n-1$，在每条放置外侧保护片 $D_j$ 及贯穿切口 $E_j$，
$$
 \begin{aligned}
      D_j&=\{|x-jL|<2d,\quad h\in(-d,0)\cup(G,G+d)\},\\
      E_j&=\{0<h<G,\quad |x-jL|<(d+\min(h,G-h))/4\}.
 \end{aligned}                                                     \tag{5}
$$
用 $Z$ 记已经测过真角的点，$I_Z$ 是逐结果平均量子信息，$S_Z$ 为相应平均熵。各当前量子系统都已扣除 $Z$ 中的点。测一片 $E$ 时，记
$$
        b(F)=S_Z(F)-S_{Z\cup E}(F)=I_Z(F:\text{测量结果}).
$$
这是此前各结果下的经典与量子互信息再平均，故 $0\le b(F)\le I_Z(F:E)$，并对 $F$ 单调。连续测量可按[纯态和熵的实现](../../ising-ii/plane.md)用波函数截面及经典条件积分，不用测量结果本身的 Shannon 熵。

先测两条的全部外侧保护片。测 $A$ 旁的 $D_j$，由 $b(A)\le b(AB)$，原信息减测后信息至多 $b(B)$。$D_j$ 两部分可依次测，各与 $B$ 相距至少 $w-d$，故由[矩形分离](square.md)各只付常数。$d<1$ 时也可用点数。对 $B$ 旁同理。

再测两条的全部贯穿切口。测 $A$ 上的 $E_j$ 时，设 $A'$ 是当前 $A$ 余下未测的部分去掉 $E_j$，$B'$ 是对条尚未测的部分，$F$ 为测完后整面中 $A'$ 以外的所有未测点。测前及逐结果测后的纯性给出[切口恒等式](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Partition/Measurement.lean#L68)
$$
 I_Z(A'E_j:B')-I_{Z\cup E_j}(A':B')
             =b(B')+b(F)-b(F\setminus B')\le2 I_Z(E_j:F).
$$
$F$ 在整条 $A$ 和保护片 $D_j$ 外。以 $(jL,0),(jL,G)$ 为尖端，$a=(x,h)\in E_j$ 到 $F$ 的距离至少为 $c[d+\min(h,G-h)]$。确实离两端深度超过 $d$ 时直接用深度，余处由相应保护片的横向和纵向余量给出，条的左右边界至少还隔 $L-G$。这一下界控制 $d$ 加 $a$ 到最近尖端的距离，故[尖端分离 (1)](cone.md)给每次费用至多 $C[1+\log(G/d)]$。对另一条相同。

## 保留整对再分块

用 $Z$ 表全部已测点。在第 $i$ 个横向周期内，两条未测部分为 $A_i,B_i$，合记 $W_i$。在给定同一记录后的每个结果上，两侧各用次可加，联合熵按整对展开，得到
$$
 I_Z\left(\bigcup A_i:\bigcup B_i\right)
          \le\sum_i I_Z(A_i:B_i)+\sum_{i\ge2}I_Z(W_i:W_{<i}).
                                                                    \tag{6}
$$
第二项保留两侧合读。取当前周期左边界上两条的四个端点为尖端。$W_i$ 中一点离左边界的横向距离 $u$ 至少为 $(d+\min(h,G-h))/4$，故 $u$ 控制 $d$ 加该点到最近尖端的距离。此前所有点都在左边界外，所以第二项每段用[尖端分离](cone.md)至多付 $C[1+\log(L/d)]$。

令 $P_i,Q_i$ 为该周期两条原矩形各向左右外扩 $G$，向前后外扩 $d$ 的矩形。两者隔 $w-2d$。以 $Z_i=Z\cap(P_i\cup Q_i)$，$F_i=Z\setminus Z_i$。相邻两道缝上的全部测量均含于 $Z_i$，故 $F_i$ 距 $W_i$ 的外接矩形至少 $L-G$。由[矩形分离](square.md)及先测近处再测远处的熵差，
$$
        I_Z(A_i:B_i)\le I_{Z_i}(A_i:B_i)+I_{Z_i}(W_i:F_i)
                       \le I_\varnothing(P_i:Q_i)+C.              \tag{7}
$$
其中首步用 $b(W_i)-b(A_i)-b(B_i)\le b(W_i)$。第二步把近处两份测量分别作为 $P_i,Q_i$ 的本地通道，各留相应经典结果，最后保留链式展开中给定这两份结果的那一项即可。测量结果的联合律与原测量次序相同。

合并各步后不再有测量记录。固定几何取自由盒穷竭，再作格胞平移平均，各段右侧扩大矩形的平均相同，得 (4)。

## 固定物理矩形

给定 $z,R,D$ 如 (1)，置 $w=zR,\ H=DR,\ T=D^2R$。在 (4) 中改用原间隙 $w+2d$，取 $G=H/2$，$L=T-2G$，$d=w/(4D)$。右侧矩形深度至多 $H$，横长为 $T$，间隙恰为 $w$。由 (2) 和包含关系，
$$
       i(w+2d)\le\frac{J(H,T,w)}{L}
                   +C\left(\frac1G+\frac{1+\log(L/d)}L\right).
$$
由凸性和 (1) 第一行，$0\le i(w)-i(w+2d)\le 4d\,i(w/2)/w\lesssim d/w^2$。又 $T/L=1+O(1/D)$，$J(H,T,w)\lesssim1+T/w$，$L/d\le 4D^3/z$。乘上 $R$ 即得 (1) 的上盖，反向用 (3)。

因此[固定矩形的极限识别](../modular/rate.md#取极限时的量词)无需 $V^\sharp$ 的子列前提。在任意 $N_j\to\infty$ 和固定自由超滤 $\mathscr U$ 上，还得到
$$
   \lim_{\mathscr U} N_j i_\nu(zN_j)
       =\lim_{D\to\infty}D^{-2}\lim_{\mathscr U}
                         J_\nu(DN_j,D^2N_j,zN_j).
$$
坐标方向上由[物理平带率 (1)–(2)](../armmotion/physical.md#两种读数)和[一致周期压强](../cofinal/bound.md)知右侧正是 $Z_{\rm p}(z)$。坐标矩形的格胞平移只改动原格边缘有界层数，可用固定小物理改动及凸性夹逼。由此补上[原格轴向缺额](../armmotion/slope.md#坐标轴上的极限次序)的一向，仍需分清物理空间与磁空间的熵率。
