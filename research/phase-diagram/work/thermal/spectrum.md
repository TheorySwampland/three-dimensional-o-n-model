# 有序分支上的横向谱与撤场误差

三维最近邻单位球面铁磁，固定 $2\le N<\infty$。以下取有序集 $\{m_*(\beta)>0\}$ 的一个紧子区间 $J$，不假设有序集连通。记 $T$ 为外场方向，$z$ 为 $N-1$ 维横投影，$Y$ 为其中一个坐标。无量纲齐次场 $hT$ 下以 $M(h)$ 记体磁化，$m=M(0+)$，置

$$
 K_h(x)=\langle Y_0 Y_x\rangle_h,\qquad
 Q_h(k)=\sum_x e^{\mathrm i k\cdot x}K_h(x),\qquad
 \rho(h)=\tfrac12 h^2\sum_x x_1^2 K_h(x),\qquad R=h^{-1/2}.
$$

略去下标 $\beta\in J$。令 $\rho=\rho(0+)>0$ 为[零场体刚度](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md)，$k\in[-\pi,\pi]^3$。以下是依赖原单元研究稿的推导，待复核。

## 结论

对每个 $0<b<1/7$，存在有限 $C=C_{J,N,b}$，使充分小的 $h>0$ 满足

$$
 \boxed{\quad
 |\rho(h)-\rho|\le C R^{-b},\qquad
 \left|Q_h(k)-\frac{m^2}{mh+\rho|k|^2}\right|
           \le C R^{2-b}(1+R|k|)^{-12/7}.
 \quad}                                                            \tag{1}
$$

后一个估计在高频只给绝对误差。与[变温横向谱](../../../ising-to-o-n/work/continuity/thermal-limit.md)相比，低频收敛有幂次误差，且衰减因子足以把这个幂次传入整个平方积分。关键是在稍大于 $R$ 的周期盒内写场微分，按要读的频率选择横向平方的块长。下一页给[实际变温的推论](temperature.md)。

## 有限图输入与块平方

取 $0<\delta<1/40$，边长为二次幂且 $L\asymp R^{1+\delta}$ 的周期立方体，$V=L^3$。有限图的磁化、协方差谱加下标 $L$，例如 $M_L=M_{h,L}$。用 $\mu$ 表当前律，$[F]=F-\mu F$，$T_\Sigma=\sum_i T_i$。下文的常数可依赖 $\delta$ 和边长比较中的常数。由[有序紧集的一致性](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/invariant.md#三体极限和温度的一致性)和[小正场环面的选向](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#一零频的选择)，$M_L\ge c_J>0$。这里 $hV\ge L$ 对充分小的 $h$ 成立。

用 $Y(k)=\sum_x e^{\mathrm i k\cdot x}Y_x$，$p=R|k|$。对偶格频率上有

$$
 Q_{h,L}(k)=V^{-1}\mu|Y(k)|^2\le C R^2(1+p)^{-2},
 \qquad V^{-1}\||Y(k)|^2\|_2\le C R^2(1+p)^{-2}.                  \tag{2}
$$

非零频率用[周期高斯支配](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#二块与全图之差)分别控制实虚部。低频另用横向符号的零场铁磁性，任意模至多一的实系数线性和的偶矩不超过全一系数的偶矩。后者由整体转动 $h\mu Y(0)^{2k}=(2k-1)\mu(T_\Sigma Y(0)^{2k-2})$ 控制。另有对任意四个实或复系数表 $\|f_i\|_\infty\le1$ 及任意横向分量 $Y^i$ 的统一界

$$
 \left|\kappa_4\big(Y^1(f_1),Y^2(f_2),Y^3(f_3),Y^4(f_4)\big)\right|
                                                  \le C V R^6.       \tag{3}
$$

这里 $Y^i(f)=\sum_x f(x)Y_x^i$。在指数中加 $h\sum_{i=1}^4 w_iY^i(f_i)$，由[球面锥管无零性](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)，$\sum_i|w_i|<1/2$ 时配分比的对数可取零点值为零的解析分支。实部至多 $hV/2$，在缩小的球中由圆盘实部界控制模长，再用 Cauchy 估计即得 (3)。同样可用任意固定个纵横向读数，缩小参数球即可。

设 $n$ 是满足 $R^{5/7}/2\le n\le R$ 的二次幂。取边长 $n$ 的不交立方块铺砌，对其所有平移等权平均记作 $\mathrm{Av}$。写

$$
 \begin{aligned}
 G_n&=-\frac1{2M_L}\,\mathrm{Av}\sum_B \frac{|z(B)|^2}{|B|}
      =-\frac1{2M_L V}\sum_k W_n(k)\sum_{\alpha=1}^{N-1}|Y^\alpha(k)|^2,\\
 W_n(k)&=\left|n^{-3}\sum_{u\in[0,n)^3\cap\mathbb Z^3}
                         e^{\mathrm i k\cdot u}\right|^2 .
 \end{aligned}
$$

$z(B)$ 表示块内的向量和。由 Parseval 及两点间距有

$$
 0\le W_n\le1,\quad V^{-1}\sum_k W_n(k)=n^{-3},\qquad
                1-W_n(k)\le C\min(1,n^2 |k|^2).
$$

需要的是以下同时取尺寸和场的版本

$$
                     \|[T_\Sigma-G_n]\|_2\le C\sqrt{V n}.            \tag{4}
$$

给出从[小块扣除](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/coefficient.md#一在每个小块扣掉横向平方)到本式的细节，避免把固定比例之后取上极限的结论直接用于 $n/R\to0$。先固定一种铺砌，取以此为一级的嵌套二进铺砌。在投影律中令 $F=\mu(T_\Sigma\mid z)$，$m_i=\mu(T_i\mid z)$，$b_i=m_i\partial_{z_i} F$。由[纵向力 (1)、(2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/force.md)，任一所需固定 $q$ 阶有

$$
 \|b_i/m_i\|_q\le C_q,\qquad \|b(C)+z(C)\|_q\le C_q l^2
$$

于边长 $l\le n$ 的块 $C$，且 $\|T_\Sigma-F\|_2\le C\sqrt V$，后者用同页条件符号尾。另有 $\|z(C)\|_q\le C_q l^{5/2}$ 和 $\|m(C)-M_L|C|\|_q\le C_q l^{5/2}$，$m(C)=\sum_C m_i$。第二式先用条件 Jensen 换成纵向自旋和，两式扣去各自的全图均值后用周期高斯支配和块 Green 能量 $O(l^5)$。对于全图均值的中心化矩，(3) 的同一圆盘估计给 $j\ge2$ 阶总和累积量至多 $C_j V h^{1-j}$。因 $hV\ge1$，中心化全图均值的各固定阶范数至多 $C_q(hV)^{-1/2}\le C_q L^{-1/2}$。

扣除这一铺砌的平方后，$F$ 的系数改为 $b_i^*=b_i+m_i z(B)/(M_L |B|)$。故 $\|b_i^*/m_i\|_q\le C_q$，在 $l\le n$ 上 $\|b^*(C)\|_q\le C_q l^{5/2}$，在 $l=n$ 上由
$$
 b^*(B)=b(B)+z(B)+\left(\frac{m(B)}{M_L |B|}-1\right)z(B)
$$
有更好的 $\|b^*(B)\|_q\le C_q n^2$。大块 $l>n$ 直接合并得 $C_q l^3/n$。代入[带权分部 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/weighted.md#结论)，按二次幂求和，范数至多

$$
 C\sqrt V \left(1+\sqrt n+L/n+R/n\right) \le C'\sqrt{V n}.
$$

最后用了 $L\le C n^{3/2}$。加回条件误差并平均铺砌即得 (4)。

## 场微分

下文求导时只微分真实自旋期望。以 $G_n$ 替换所得协方差中的 $T_\Sigma$，由 (2)、(4) 得

$$
 \left|\partial_h Q_{h,L}(k)-V^{-1}
             \operatorname{Cov}_\mu(|Y(k)|^2,G_n)\right|
                    \le C R^2 (1+p)^{-2}\sqrt{V n}.
$$

协方差展开，两份交叉配对只留被测分量和频率 $\pm k$，合计为 $-W_n(k)Q_{h,L}(k)^2/M_L$，包含 $k=-k$ 的情形。余下四阶累积量由 (3) 和 $W_n$ 的和控制。于是

$$
 \left|\partial_h Q_{h,L}(k)+\frac{Q_{h,L}(k)^2}{M_L}\right|
 \le C\left[
 \frac{R^2\sqrt{V n}}{(1+p)^2}+\frac{R^6}{n^3}
     +\frac{R^4}{(1+p)^4}\min(1,n^2 p^2/R^2)\right].               \tag{5}
$$

在 $0\le p\le 2\sqrt R$，取 $n$ 为最接近 $R^{5/7}(1+p)^{4/7}$ 的较小二次幂，并截在不超过 $R$ 的最大二次幂。则 $n$ 仍与该表达式可比，右端至多
$$
                  C R^{4-1/7+3\delta/2}(1+p)^{-12/7}.
$$
第三项只用 $\min(1,n^2p^2/R^2)\le n^2p^2/R^2$ 和 $(1+p)^{6/7}\le C R^{3/7}$。这一步保留 (2) 的频率衰减，使平方积分不再损失一半的幂次。

## 从有限周期传到体谱

对下文任一 $P>0$，有

$$
 \sup_{h\le u\le2h}\left[
 |M_{u,L}-M(u)|+\max_{k\in\Lambda^*}|Q_{u,L}(k)-Q_u(k)|\right]
                                                    \le C_P L^{-P}. \tag{6}
$$

说明取极限的范围。由[有序热迹 (2)、(3) 的证明](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/thermal.md#一小正场下的远端)，在从该立方盒起逐个方向加倍的每一步，设当前最短边 $l$，有

$$
 u^2\sum_{|x|_\infty\ge r}|x|_\infty^2 K_{u,\Lambda}(x)
         \le C\exp[-c\log^2(2+\sqrt u\,r)] .
$$

使用最短周期位移。该证明只需长宽比有界和 $\sqrt l\le u|\Lambda|$，小场上界固定。沿有序紧集，所用符号尾、有限温度紧集上的旋转估计以及局部插入常数一致，参见[一致性说明](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/invariant.md#三体极限和温度的一致性)。因 $\sqrt u\,l\ge c l^{\delta/(1+\delta)}$，两相对层互信息的证明在每步都给 $H(a)=\log\operatorname{Tr}(T/\|T\|)^a\le C_P l^{-P}$，其中 $a$ 为待加倍方向边长，$T$ 为该方向转移。具体地，互信息被两层外邻间的横向二点之和乘固定常数控制，层距为 $a/2-O(1)$，故任意固定多项式均由上式支付。这里不需要把该文 (3) 中的起始小场区间固定到后续盒长。

把 $T/\|T\|$ 记为 $D$，首投影为 $\Pi$。任取长度 $a/2$ 的层段，周期 $a$ 与周期 $2a$ 的段内路径律分别含有段外核 $D^{a/2},D^{3a/2}$。以 $\Pi$ 替换它们得到同一概率，因 $\operatorname{Tr}(D^{a/2}\Pi)=1$。未归一化的总变差误差分别至多
$$
      \|D^{a/2}\|_{\rm HS}\,\|D^{b}-\Pi\|_{\rm HS},
                          \qquad b=a/2,\ 3a/2 .
$$
这是先积段内路径再对两端用 Cauchy。因 $D$ 半正定，右边至多 $e^{H(a)/2}(e^{H(a)}-1)^{1/2}$，归一化也只多付同阶误差。逐方向、逐尺度求和，使原盒内 $|x|_\infty\le L/4$ 的二点和单点均值得到任意幂次逼近，正场极限唯一。其它位置由上述尾界处理，体极限用非负性和 Fatou。于是得到 (6)。同一尾界与 $Q_u(0)=M(u)/u$ 还给出

$$
                \sum_x (1+|x|/R)^j K_u(x)\le C_j R^2
                   \qquad(h\le u\le2h,\ j\ge0).                     \tag{7}
$$

任选 $0<b<a<1/7$，将 $\delta$ 取到 $1/7-3\delta/2>a$。在 (5) 的区间内保持 $L,k$ 不变，块长可依赖 $u$。由 (6) 和[纵向场估计 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/goldstone.md)可将 $M_{u,L}$ 换成 $m$，误差在所列量级内。积分后对 $h\le v\le2h$ 得

$$
 \left|Q_v(k)-Q_h(k)+m^{-1}\int_h^v Q_u(k)^2\,du\right|
                   \le C R^{2-a}(1+R|k|)^{-12/7}.                   \tag{8}
$$

这里 (8) 也适用于连续频率。事实上按 (7)，左边绝对值内的函数以 $Rk$ 作变量，除以 $R^2$ 后任意固定阶偏导有界。格距为 $2\pi R/L\lesssim R^{-\delta}$，在 $R|k|\le\sqrt R$ 时沿各坐标用相邻 $j$ 个格点作 Lagrange 插值，系数有界，误差至多 $C_j R^{-j\delta}$。只须 $j\delta>2$ 即可。高于此范围用 $Q_u(k)\le C|k|^{-2}$ 直接得 (8)，该界由周期红外界、(6) 或固定正场极限给出。

## 由倒数的二阶系数确定刚度

令 $P$ 为实向量，$|P|\le c_0$，取 $c_0>0$ 足够小。由 (7) 及 $M(h)\ge m$，可定义
$$
 B_h(P)=\big[h Q_h(\sqrt h P)\big]^{-1},
 \qquad B_h(0)=1/M(h),\qquad
             D^2 B_h(0)=2\rho(h) I/M(h)^2 .
$$
这些函数的任意固定阶导数一致有界。在 (8) 取 $k=\sqrt h P$，以 $t=v/h$ 作变量，$q(t)=h Q_{th}(k)$ 满足
$$
             q(t)=q(1)-m^{-1}\int_1^t q(s)^2\,ds+O(R^{-a}).
$$
与初值相同的精确解比较，由 Gronwall 不等式在 $[1,2]$ 上误差仍为 $O(R^{-a})$。因而

$$
       E_h(P):= B_h(P)-2 B_{2h}(P/\sqrt2)+1/m=O(R^{-a}).
$$

缩小一次 $c_0$ 后，右方在四阶以内的导数也都是 $O(R^{-b})$。确实取高阶 $j$，步长 $R^{-a/j}$，用 Taylor 插值对次数 $l\le4$ 的导数给出 $C_j R^{-a(1-l/j)}$ 界。取 $j$ 足够大即可。二阶导数给 $\rho(h)/M(h)^2$ 在相邻两档之间的差至多 $C R^{-b}$。向小场求和并用[刚度撤场极限](../../../ising-to-o-n/work/continuity/thermal-limit.md#二有序相的两个矩)，再用 $M(h)-m=O(R^{-1})$，得到 (1) 第一式。

再令 $D_h$ 为 $B_h$ 减去它在零点的三阶 Taylor 多项式。所有奇次项为零。故
$$
     |D_h(P)-2D_{2h}(P/\sqrt2)|\le C R^{-b}|P|^4.
$$
向较大场迭代至固定小场，因 $2^j\cdot2^{-2j}\cdot 2^{jb/2}$ 可和且末项为 $O(R^{-2}|P|^4)$，得 $|D_h(P)|\le C R^{-b}|P|^4$。因此 $R|k|\le c_0$ 上已有 (1)。

## 从低频到整个基本盒

写 $Q^*_u(k)=m^2/(mu+\rho |k|^2)$。它满足 (8) 中的精确积分式。若 $c_0<R|k|\le \sqrt R$，从场 $v_*=|k|^2/c_0^2$ 向下比较到 $h$。此时 $v_*\to0$，起始误差至多 $C v_*^{-1+b/2}$。在 $[h,v_*]$ 两谱之和的积分至多 $C v_*/|k|^2\le C'$，因此逐段反向使用 Gronwall 时全部放大因子之积有界。用 $u=2^j h$，$R_j=u^{-1/2}$，在每段应用 (8) 并将 $a$ 降为 $b$，全部误差之和至多
$$
  C\sum_j R_j^{2-b}(1+R_j |k|)^{-12/7}
                 \le C' R^{2-b}(1+R|k|)^{-12/7},
$$
因为 $2-b>12/7$。起始误差也在这个界内。$R|k|>\sqrt R$ 时两谱的 $C|k|^{-2}$ 上界已足够。这证明 (1)。
