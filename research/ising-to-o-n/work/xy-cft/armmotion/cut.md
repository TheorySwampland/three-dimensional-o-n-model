# 成对切分只在最后一格多付方环闭口

**原格定理，研究推导待复核。** 三维自由 XY 在 $\beta_\chi$，用[长条分割](../modular/partition.md)的共同转角、格胞平移和几何平均。这里修正该文 (3) 的符号问题。先把上下两条都切穿，再把每一对保留段当成一个系统。这样要估的总相关熵是两条共同的；全部估计在未测量的原格量子态中。所得上界比原来撤回的方向多一份[方环闭口信息](../secant/ring.md#方环只剩闭口)。

## 三种常规费用与一个特殊格

$h=2^j$。用 $V_j$ 同时控制[矩形、端格及阶梯](../modular/mean.md#共同的尺度代价)、[平直起步的两种格](../action/start.md#结论)、固定比例相离矩形的普通互信息及固定次邻级费用。允许固定倍数增大 $V$，仍有
$$
           \sum_{j=0}^n V_j\lesssim P_n,\qquad
           W_j=\sum_{i\ge0}2^{-i}V_{j+i},
           \qquad \sum_{j=0}^n W_j\lesssim P_n .
$$
以 $G_h(D)$ 表九格中中央格 $T$ 与整个九格纯化系统给定 $D$ 的条件互信息。已有 $O(V_j)$ 的三类为单邻格、平直的一整行或连续的两个底格、[阶梯](../entropy/turn.md#一类不需要任意背景的条件)，都允许用其余邻格作互补条件。在相同约定下给定两个**相反**邻格 $P,Q$（西与东），则
$$
               \boxed{\qquad G_h(P Q)\le N(h)+C V_j .\qquad}         \tag{1}
$$
这里 $N(h)$ 是边长 $h$ 的[方环两道横梁给定两条竖臂](../secant/ring.md#方环只剩闭口)的条件互信息。与给定单个邻格不同，尚未把这笔费用控制在 $V_j$ 内。

记 $U,V$ 为九格的北、南两整行，$c=h s_*$，$g=2c-S(h,h)$，$J$ 为[同一直角的两臂](../action/elbow.md#格形) $J_1(h)$ 的转动平均。按固定比例的矩形和 L 形比较，
$$
       S(T\mid PQ)=S(3h,h)-2S(h,h)+I(P:Q)=g+O(V_j).
$$
$UT$ 是 T 形，写成左右两张二乘二缺角图的并，交重部分是高二格的矩形。由次模性
$$
       S(UT)\le 2(4c-g-J)-(3c-g)+O(V_j)=5c-g-2J+O(V_j).
$$
所以 $S(T\mid U),S(T\mid V)\le c-2J+O(V_j)$，再由
$$
 S(T\mid UV)=S(T\mid U)+S(T\mid V)-S(T)+I(U:V)-I(U:V\mid T)
$$
及 $I(U:V)\lesssim V_j$，得 $G_h(PQ)\le 2g-4J+O(V_j)$。由[方环恒等式 (5)](../secant/ring.md#方环只剩闭口)，$2g-4J\le N(h)+2M(h)+O(V_j)$。只给单根横梁的两臂 $M(h)$ 在[平直起步 (1)](../action/start.md#结论)中已计入 $V_j$，于是得 (1)。

## 在同一位置切穿两条

取 $w\ge4$，$m=2^j\le w/4<2m$，$G=2^g\ge w$，$L\ge 8G$ 且 $L/G$ 为整数。$J(G,L,w)$ 为长 $L$、深 $G$、间隙 $w$ 的对齐两矩形的平均互信息，本节起 $J$ 不再表示上一节的角量。令
$$
                       T_n=nL+(n-1)3m .
$$
则对每个正整数 $n$，
$$
 \boxed{\quad
   J(G,T_n,w)\le n J(G,L,w)+2(n-1) N(m)
                    + C n\left(\frac Gm W_j+\frac L G V_g\right).
      \quad}                                                        \tag{2}
$$
与[Ising 的四项切分](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Partition/Sum.lean#L59)相比，本页把通道改成直接舍弃。保留段之间始终空出 $3m$，即使 $G$ 远大于 $m$。广义格点取整都用同一图形先划分再投到原格，界线上平移例外为零测。

上下两条均在相同的 $n-1$ 个横区间内切去长 $3m$ 的整段。先切上条，再切下条，每次删除一个边长 $m$ 的格。若当前删去 $T$，其余同侧为 $D$，对侧为 $Y$，损失恰为 $I(T:Y\mid D)$。所有步骤中 $Y$ 都在该格的九格之外。由[纯化比较](../entropy/turn.md#单调阶梯上的条件互信息)，只须确定九格中 $D$ 的形状。

从面对间隙的一行开始，逐行向外。每行三格，先移走中格，再移走两侧。取间隙朝南。

* 除最后一行外，中格给定正西、正东和完整北行，南行为空。用互补的平直起步。再移左格，西、北和西北给定，东、南和东南为空，正是阶梯。右格镜像同样。
* 最后一行的中格只给西、东两格，恰用 (1)。接着左格只给西和西南，右格只给东和东南，均用平直起步的两邻格版本。

因此每条的每道切口所付至多为 $N(m)+C(G/m)V_j$。从对侧已经删去的若干格不影响这个上界。用 $A_i,B_i$ 记两侧保留段，
$$
       J(G,T_n,w)\le I\left(\bigcup_i A_i:\bigcup_i B_i\right)
                         +2(n-1)N(m)+C n(G/m)V_j .
$$

## 同时分开成对的保留段

令 $Z_i=A_i B_i$。上式右侧的普通互信息满足
$$
  I\left(\bigcup_i A_i:\bigcup_i B_i\right)
       \le\sum_i I(A_i:B_i)+\sum_{i>1}I(Z_i:Z_{<i}).
$$
这是两侧各自的熵用次可加，联合熵按 $Z_i$ 的次序展开。上界保留了**整对**与此前各对的互信息。以下只处理普通互信息。

取当前段横坐标为 $[0,L)$，以 $Y=Z_{<i}$，故 $Y$ 在 $x\le-3m$。将 $Z_i$ 放大到横长 $L$、纵深 $4G$ 的单一矩形，其中间已包含间隙。可以在同一纵深上按下列顺序加格，所有九格始终不碰 $Y$。

1. 第一列宽 $m$，首格用正离普通信息，其余每格均只给一邻格，共付 $C(G/m)V_j$。
2. 对 $a=m,2m,\ldots,G/2$，在 $[a,2a)$ 加一列边长 $a$ 的格。此前整块 $[0,a)$ 已给定。首格选在纵深中段，用整行起步。由此向上向下各用阶梯格，至上下端仍有西和朝内的纵邻格及相应内角。每列只付 $C(G/a)V_{\ell(a)}$。
3. 最后 $[G,L)$ 逐列加 $G$ 格，每列四格，同上共付 $C(L/G)V_g$。

链式相加，$I(Z_i:Y)\le C[(G/m)W_j+(L/G)V_g]$。此证对 $Y$ 的实际长度无限制。合并上节得 (2)。

## 回到条带率

用[条带率的记号](../modular/rate.md#一对长矩形) $i(w)=s_*-s(w)$，令 $V^\sharp$ 按该页对本页费用加权，$\sigma<\rho<1$。先在 (2) 送 $n\to\infty$。将两矩形、间隙并成外框，对间隙和外框的纯化系统只用互信息非负，得
$$
         \liminf_n J(G,T_n,w)/T_n
                \ge 2s(G)-s(2G+w)-s(w)\ge i(w)-2 V_g/G .
$$
所以
$$
        i(w)\le\frac{J(G,L,w)+2 N(m)}{L+3m}
                         +C\left(\frac{V_g}G+\frac{G W_j}{m L}\right).
                                                                        \tag{3}
$$

固定 $z>0$，$R\ge1,\ zR\ge4$，令 $m$ 为不超过 $zR/4$ 的最大二进格长。对 $D\ge100(1+z)$，上盖中取 $w=zR$、$G\le DR<2G$、$L=G\lfloor D^2R/G\rfloor$。用保留的[反向比较 (2) 第二行](../modular/rate.md#先让条数趋于无穷)，有
$$
 \boxed{\quad
    \left| R\,i(zR)-D^{-2} J(DR,D^2R,zR)\right|
         \le C_z\left[D^{\rho-1} V^\sharp_{\ell(R)}
                           +\frac{N(m)}{D^2}\right] .
       \quad}                                                       \tag{4}
$$
确实 $L=D^2R+O(DR)$，$W_j\lesssim_z V^\sharp_{\ell(R)}$，$V_g\lesssim_z D^\rho V^\sharp_{\ell(R)}$，且 $R\,i(zR)\lesssim_z V^\sharp_{\ell(R)}$。在 (3) 先乘 $L+3m$，再用矩形包含单调，最后除以 $D^2$ 即得正向，故没有把含 $N$ 的项并进尺度余量。常数对紧正间隙上一致。

特别在同一格距列上，若 $V^\sharp_{\ell(R)}$ 和原格 $N(m)$ 一致有界，先取格距再送 $D$ 就恢复[两矩形的完整极限识别](../modular/rate.md#取极限时的量词)。更弱地，可沿所用共同子列使用 $N(m)$ 的有限上盖。若只知 $N(m)=o(\log m)$，则 (4) 没有给这一次序下的识别。
