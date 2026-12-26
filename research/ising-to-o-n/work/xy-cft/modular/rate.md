# 条带率由一对固定矩形读取

**原格双侧比较改为单侧。** 因[长条分割 (3) 的符号错误](partition.md#分成保留段)，(2) 第一行和 (1) 中 $R\,i(zR)\le J/D^2+O_z(D^{\rho-1}V^\sharp_{\ell(R)})$ 的方向尚未建立。故末节的极限识别 (3) 及[平带恢复 (8)](../armmotion/line.md#仍需从原格验证的一向)的充分性暂时都要另加该方向。仍可用 (2) 第二行和 (1) 的 $J/D^2\le R\,i(zR)+O_z(D^{\rho-1}V^\sharp_{\ell(R)})$。另有独立的[磁平带率](../armmotion/rate.md)及[轴向物理平带率](../armmotion/physical.md)。

以下保留原推导，固定自由 XY 的 $\beta_\chi$。在[长条分割](partition.md)的转动平移平均下，两块矩形只需一个正间隙，取格点时两块始终同向同位移。目标是 Ising II [固定矩形到条带率](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Model/Strip.lean)的定量版本，允许逐尺度的真压强代价。

## 一对长矩形

用 $J(G,L,w)$ 表深 $G$、长 $L$、间隙 $w$ 的矩形互信息，见[分割 (1)](partition.md#定量式)。令
$$
             i(w)=s_*-s(w)
$$
为方向平均条带率的缺额。$V_j,W_j$ 沿用分割的代价，允许将固定相邻尺度的代价加进去。记 $\ell(R)=\max(0,\lfloor\log_2R\rfloor)$，取 $\sigma<\rho<1$，置
$$
           V^\sharp_j=\sum_{k\ge0}2^{-\rho|j-k|} V_k .
$$
于是 $\sum_{j=0}^n V^\sharp_j\lesssim P_n$，因为向大的尺度移位 $k$ 时代价至多付 $C2^{\sigma k}$。不要求压强均值条件。对任意固定物理间隙 $z>0$，$R\ge1,\ zR\ge4$，$D\ge 100(1+z)$，有
$$
      \boxed{\qquad
       \left| R\, i(z R)-\frac{J(DR,D^2R,zR)}{D^2}\right|
             \ \lesssim_z \ D^{\rho-1}V^\sharp_{\ell(R)} .
      \qquad}                                                      \tag{1}
$$
常数对 $z$ 在任意固定紧正区间内可一致取。这里 $R$ 和三个实际边长都可为实数。

## 先让条数趋于无穷

沿用[分割中的参数](partition.md#定量式)，$T_n=nL+(n-1)G$，$w\le G=2^g$。有
$$
 \begin{split}
      i(w)&\le
         \frac{J(2G,L+14G,w)}{L+G}
               +C\left(\frac{V_g}{G}+\frac{G W_j}{w L}\right),\\
      \frac{J(G,L,w)}{L+G}&\le i(w)+ C V_g/G .
 \end{split}                                                        \tag{2}
$$
此处 $j=\ell(w/4)$。

确实，令 $O$ 为两块长 $T$ 矩形及其间隙 $C$ 的整个外接矩形，$Z$ 为 $O$ 的纯化系统。对任一有限 $T$ 有
$$
       J(G,T,w)=2S(T,G)-S(T,2G+w)-S(T,w)+ I(C:Z).
$$
若 $T=T_n$，可将间隙沿横向两端各缩短 $G$，付至多 $4Gw$ 乘单点熵。其余部分到外框各边至少 $G$，故
$$
                I(C:Z)\lesssim (T/G)V_g+G w .
$$
具体可在纵向以间隙中线为中心扩至深 $G$，上下各仍至少留 $G/2$。对扩出的长矩形用[三种局部操作](partition.md#三种局部操作)，格长 $G/4$，从一格起步铺完四排。这样包括整个纯化系统。固定 $G,L,w$，除以 $T_n$ 令 $n\to\infty$，三个矩形项之和趋于
$$
              2s(G)-s(2G+w)-s(w)=i(w)-2i(G)+i(2G+w).
$$
由[条带率估计](mean.md#共同的尺度代价)及单调性，$0\le i(2G+w)\le i(G)\le V_g/G$。因此 $J(G,T_n,w)/T_n$ 的上下极限都与 $i(w)$ 相差至多 $C V_g/G$。代入分割上界即得 (2) 第一行。

反方向，在 $T_n$ 长条的两块中各保留 $n$ 个长 $L$ 的对齐段，相邻保留段之间留 $G$。每侧的总相关熵至多 $C n(L/G)V_g$，按任意顺序用长矩形对整个外部的互信息展开即可。对配成的矩形对用次可加性，得到
$$
           J(G,T_n,w)\ge n J(G,L,w)-C n(L/G)V_g .
$$
同样除以 $T_n$ 送 $n\to\infty$，得 (2) 第二行。

## 固定物理尺寸

先取 $w=zR$，$G$ 为不超过 $DR/2$ 的最大二进幂，$L=G(\lfloor D^2 R/G\rfloor-14)$。此时 $2G\le DR$ 且 $L+14G\le D^2R$，故 (2) 第一行中的矩形可扩大到 (1) 所列的矩形。反向取 $G$ 为不小于 $DR$ 的最小二进幂，$L=G\lceil D^2R/G\rceil$，在 (2) 第二行中可以缩至 (1) 的矩形。两次都满足
$$
     \frac{L+G}{R}=D^2+O(D),\qquad
     W_j\lesssim_z V^\sharp_{\ell(R)},\qquad
     V_g\lesssim D^\rho V^\sharp_{\ell(R)}.
$$
又有 $R i(w)\lesssim_z V^\sharp_{\ell(R)}$，用 $s(w)$ 的单调性及相邻二进尺度即得。将 (2) 乘上 $(L+G)/D^2$，再将 $O(1/D)$ 的相对偏差按此上界吸收，即得 (1)。

## 取极限时的量词

令 $R_i\to\infty$，满足 $V^\sharp_{\ell(R_i)}$ 一致有界。若每个固定 $D$ 及 $z>0$ 的上式矩形互信息都有极限 $\mathcal J(D,D^2,z)$，则
$$
     \lim_i R_i\,i(z R_i)
                 =\lim_{D\to\infty}D^{-2}\mathcal J(D,D^2,z)          \tag{3}
$$
两端都存在。事实上 (1) 先给左边上极限与下极限的差为零，再给右边的定量收敛。只须一列 $D\to\infty$ 和稠密的正 $z$ 即可恢复左边对所有 $z>0$ 的极限，且左边关于 $z$ 局部一致收敛。因为非负递减凸函数 $R_i i(zR_i)$ 在每个紧正区间略向左扩大后仍一致有界。若只沿一列 $D$ 验证，则 (3) 右边也沿相同的列。特别地，同一批矩形读数只能给出同一条带率轮廓。

还允许给矩形取极限时略微改动间隙。例如对每个小 $\delta>0$，下极限用 $\mathcal J(D,D^2,z+\delta)$ 从下比较，上极限用 $\mathcal J(D,D^2,z-\delta)$ 从上比较。将这个假设分别用于 $z-\delta,z+\delta$，就把 $D^{-2}\mathcal J(D,D^2,z)$ 夹在两个邻近间隙的上、下极限之间，另有 (1) 的误差。仍先按 $D\to\infty$ 再按 $\delta\downarrow0$，由上述凸性得同一结论。若同时略改深度、长度，可在 (2) 中为扩大与缩小各预留任意固定的小相对余量，最后令余量趋零。

对[非高斯复返场的共同选取](selection.md#真实磁场取列)，假设压强前缀均值下极限有限时，可把 $V^\sharp_j$ 同时加在该页 $Z$ 的每段里。它有同一前缀界，因而所选格距上满足上述一致有界条件。若要处理所有格距，(1) 自身仍保留该序列的实际 $V^\sharp$ 代价，并没有证明这个代价全列有界。
