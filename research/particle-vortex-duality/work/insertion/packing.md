# 截到中尺度的分散支撑与二荷占据

**研究推导，待复核。** 在[避盒重抽](bypass.md)的三维磁极限和参数下工作。实际长路只需在半径 $D$ 以上有分散的支撑，$D$ 可以随窗口按显式正幂增长。得到该类路的未归一上界和带时间尺度的下尾。以下分散性只要求某一段上有足够多可供选择的点，允许整条路的其余部分任意拥挤。

## 未归一估计

取[穿越小盒](rejoin.md#穿越一座小盒)的 $N,w,s,r,U_*$ 和实际支撑 $S$、场路测度 $\mu$。也可以取[两端都在窗外的普通桥](arrival.md#两端都在窗外)，此时 $U_*$ 换成该文的 $V$。前者各场端都在大盒外，后者两端距中心至少 $100r$。记
$$
 \begin{gathered}
       1<d<D_2,\qquad
       0<\eta<\frac{(d-\Delta)q}{d(1+\chi/D_2)+\tau/2},\qquad
                         D=\max(2,\lfloor r^\eta\rfloor),\\
       \mathcal C_{d,D}(S)=
       \inf\left\{\sum_i(l_i/r)^d:
                  S\cap Q_r\subset\bigcup_i Q_{l_i}(x_i),\
                                      D\le l_i\le r\right\},\\
       V_{r,D}=\frac{(r/D)^d}{b_D},\qquad N_r=|S\cap Q_{2r}|.
 \end{gathered}
$$
$\Delta,D_2$ 为一、二荷维数，$q,\tau,\chi$ 是[避盒参数](bypass.md#参数和结论)。对每个固定 $c>0$，存在 $C,C'$，使
$$
 \boxed{\qquad
   \int_{\{\mathcal C_{d,D}(S)\ge c\}}
              \exp(-C N_r/V_{r,D})\,d\mu\le C' U_*/b_r .
 \qquad}                                                           \tag{1}
$$
特别
$$
 \boxed{\quad
       \mu\{\mathcal C_{d,D}(S)\ge c\}
          \le C_c U_*\,r^{3-d}D^d b_D .
 \quad}                                                             \tag{2}
$$
确实在 $N_r\le V_{r,D}$ 用 (1)，其余用 $\int N_r\,d\mu\lesssim r^3 U_*$，见[两个确定的误差 (4)](rejoin.md#两个确定的误差)，普通桥有同样的一访式。$d<D_2\le3/2$ 使 $V_{r,D}\lesssim r^3 b_r$。仅由给定的覆盖条件和支撑连通性，按互离 $D$ 盒计点通常只给 $(r/D)^d D$ 个格点，较 $V_{r,D}$ 小一个增长因子。

例如若在可比尺度上 $w\lesssim a_r$ 且 $s\asymp r$，(2) 右侧至多
$$
               C_c r^{\,3-2D_2+(1-\eta)(D_2-d)+o(1)} .
$$
对每个固定的正余量，可令 $d$ 足够近于 $D_2$。若 $D_2=3/2$ 且此类路径有固定正比例，便给这份穿越质量任意小的幂次上盖。这里没有假定真实硬端在每个半径都有此比例。若 $d$ 靠近 $D_2$，覆盖条件本身也更强。

## 给定支撑后控制势

从 $\mathcal C_{d,D}(S)\ge c$ 取得支于 $S\cap Q_r$ 的概率 $\nu$，使
$$
             \nu(Q_t(z))\le C_c(t/r)^d,\qquad D\le t\le r .
$$
可在[分配覆盖代价](../../../ising-to-o-n/work/xy-cft/amplitude/content.md#回到接合事件)的树上截到边长可比于 $D$ 的层，每个非空底盒的量全放到其中一个支撑点。记抽路后的余振幅为 $p$，给定 $S$ 有 $\mathbb E[-\log p_i\mid S]\lesssim1$ 于每个访问点，仍用[保留支撑的比较](../../../ising-to-o-n/work/xy-cft/channel/potential.md#保留边支撑的两次删除)。令
$$
        U(z)=\sum_{i\in S\cap Q_{2r}}(-\log p_i)
                    b_{\min(r,\max(D,|i-z|_\infty))}.
$$
因为 $d<D_2$，对每个 $i$ 积分 $\nu(dz)$ 后的核至多 $C_c(D/r)^d b_D$。在 $N_r\le M V_{r,D}$，$M\ge1$ 时，至少一半的条件质量有 $\int U\,d\nu\le C_c M$。对这些记录，再把 $\nu$ 限到 $U\le2C_cM$ 后归一，仍有同一增长界，常数加倍。以下用这份新 $\nu$。

## 同时选择多座小窗

固定 $1<d'<d$，使 $\eta$ 的严格限制对 $d'$ 仍成立。令 $n\ge2$ 为充分大的整数。只须处理 $n\le r^\delta$，其中 $\delta$ 是下文所需的充分小常数。取足够大且固定的 $C_0$，先将 $Q_r$ 切成边长与 $r/(C_0 n)$ 可比的二进盒，允许向外补齐。丢弃质量小于 $n^{-4}$ 的盒，剩下至少一半。可找到互不相交的子盒 $B_j$，边长 $l_j$，以及各自承载的子测度 $\nu_j\le\nu$，质量 $p_j^*>0$，满足
$$
 \begin{gathered}
     c' r n^{-C_1}\le l_j\le 2r/(C_0 n),\qquad
      \sum_j p_j^*\ge c' n^{-1/8},\\
     \bar\nu_j=\nu_j/p_j^*,\qquad
       \bar\nu_j(Q_t(z))\le C'(t/l_j)^{d'}\qquad(D\le t\le l_j).
                                                                    \tag{3}
 \end{gathered}
$$
说明取法。沿树处理当前的盒 $B$，若仍需分割，列出全部极大真后代 $E$ 使
$$
          \nu(E)/l_E^{d'}\ge A\,\nu(B)/l_B^{d'} ,
$$
只读到半径 $D$ 左右，$A$ 充分大固定。若它们总质量不超过一半，在剩下的部分停止并保留这份子测度。因所有未丢弃的子盒密度都受控，归一后满足 (3) 的增长界。否则只进入这些后代继续，每次保留至少一半。沿每条下降链，初始密度至少 $n^{-4}/(C r^{d'})$，最高密度不超过 $C_c/r^{d'}$。所以步数至多 $\log_A(C_c n^4)+1$，取 $A$ 足够大给第二个结论。每个到达的盒由 $d$ 次增长界还有 $l_j/r\ge c'n^{-4/(d-d')}$，可固定 $C_1$；$\delta$ 小时停止盒都远大于 $D$。一般位置的格盒可由固定多个同级树盒覆盖。

以每座 $B_j$ 为体窗，原均匀概率为 $F_j$。选择 $C_0$ 使各窗所用的任一固定倍外扩仍在 $Q_{2r}$ 中。写
$$
           P_j=a_{l_j}^{-1}\mathbb E\left[
                      \sum_{y\in A}F_j(y)|Y_y|\mid\text{路和余振幅}\right]
$$
其中 $A$ 是原图含所抽路的横向 FK 簇。在[开边增量 (1)、(2)](rejoin.md#任意有限图)中取
$\bar F=\sum_j p_j^* F_j/a_{l_j}$。沿用[好记录](rejoin.md#两个确定的误差)，将其中的阈值改成 $\epsilon n^{-C_2}g_r$ 及 $\epsilon n^{-C_2}$，常数 $C_2$ 只需足够大。坏记录质量至多 $C n^{C_2}U_*/b_r$。因各个 $F_j$ 对大体窗的密度比至多 $C n^{3C_1}$，好记录使每个小窗都有体窗裁剪条件，并且 $J_\omega(\bar F,\bar F)\lesssim n^{-1}$。还成立
$$
          K_{p,h}(\bar F,\bar F)\lesssim n^{-1},
                \qquad \sum_j p_j^* P_j\lesssim n^{-1/2}.           \tag{4}
$$
确实任意两窗口的核除以 $a_{l_i} a_{l_j}$ 后有一致上界，由[同一比较](rejoin.md#给定支撑后选择小窗)及体积行和即可。把两个权 $p_i^*,p_j^*$ 按 $\nu_i,\nu_j$ 分配到窗内点 $x,y$。若 $|x-y|_\infty>C r/n$，还可用 $C(r/(n|x-y|_\infty))$，因 $2\Delta>1$，且 $w^2\lesssim g_r$。对 $\nu$ 两次积分，用 $d>1$ 即得第一式。由 (2) 的簇质量平方界得到 (4) 后式。普通桥取自由耗尽图，证明相同。

## 每座小窗内随机取互离的候选点

固定停止盒，以下省下标，写 $l=l_j$。取
$$
 \eta<q\lambda,\qquad \lambda(1+\chi/D_2)<\sigma,\qquad
             d'\sigma+\lambda\tau/2<d'-\Delta .
$$
令 $L=r^\lambda,\ B=r^\sigma$。取 $\delta$ 足够小，使 $l\ge c' r^{1-C_1\delta}$ 时所有后用的严格幂次仍成立。对每枚候选中心 $z$ 用其 $D$ 邻域的均匀概率 $f_z$，以 $\ell=\int f_z\,d\bar\nu_j(z)$ 表摊开的权。对 $D$ 以下的半径用均匀摊开，故其 $d'$ 次增长上界在全部尺度成立。

独立按 $\bar\nu_j$ 抽 $m=\lfloor c_2(l/B)^{d'}\rfloor$ 个中心，$c_2>0$ 固定充分小。舍掉距另一枚不足 $B$ 的中心。还要求每个保留的 $z$ 满足
$$
       \frac{A(4L)}{b_{4L}}
           \sum_{z':\,|z'-z|_\infty\ge B}
                 b_{\min(l,|z'-z|_\infty)}
                                \le \epsilon_1                     \tag{5}
$$
其中求和遍历其余的所有抽样标号。给定 $z$ 后，第一项舍弃概率至多 $C c_2$。由 $d'<D_2$，(5) 左端的条件均值至多
$$
    C c_2 A(4L)b_{\lceil B\rceil}/b_{4L}=o(1).
$$
所以保留数的均值至少 $m/2$。

以裁剪后的 $F'$ 和保留中心构造[避盒输入量 $Z$](bypass.md#同一批至多一盒成功)，这些中心视为同一批，求和的分母仍为 $m$。每个中心附近必有投影跨 $D$ 层的路，因为有一段通向远端的步列。由 (5)，从 $F'$ 到每个保留中心 $z$ 附近的原测试桥可先避开其余全部 $4L$ 盒，$\epsilon_1$ 取足够小即可。近根和离盒损失同[普通桥留域](bypass.md#普通桥先避盒再用二荷势)。本地 Jensen 的势至多 $C(1+M)$，因为所有中心的 $U(z)\le C M$。
这里对 $|i-z|>l$ 的本地势仍只需原来的 $U(z)$ 乘常数，本地所读范围是固定倍 $l$。因此在候选点上平均得到
$$
                       \mathbb E_{\rm 候选} Z\ge c g_l e^{-C M}.    \tag{6}
$$

上界重复所引文的 (5)，有两处调整。已经触及目标的输入，先放开全部中心的保留条件，在候选点上平均得到确定的 $\ell$，根只取距相应中心至少 $c_0 l$ 的部分。目标可统一用全部可能中心的盒内邻点之并。此时[有远端的单簇估计](bypass.md#同一批至多一盒成功)仍有 $k$ 阶上界 $C_k g_l a_l^{k-1}$。确实对每个固定根，按[测度型分格](../../../ising-to-o-n/work/xy-cft/amplitude/content.md#测度型的单簇高矩)分开 $k$ 枚标签，$k$ 取大奇数。分离项保留一条根腿 $C g_l$，其余 $k-1$ 腿付当前小盒边长 $u$ 的 $a_u^{k-1}$。同级盒的权的 $k$ 次幂之和至多 $C(u/l)^{d'(k-1)}$，所以取足够大的分格倍数后可求和。未触及部分仍逐中心用同文 (6) 的第二式，成功事件逐份互斥。于是[避盒上界 (5)](bypass.md#同一批至多一盒成功)中的 $B/l$ 改为 $1/m$，$P$ 至多为 $C a_l P_j$。所得为
$$
    \mathbb E_{\rm 候选} Z/g_l\le C_k P_j^{1-1/k}
             \left[1+\frac1{\pi_r}
                         \left(\frac{a_D}{m a_l}\right)^{1-1/k}\right],
           \qquad \pi_r=a_D r^{-\lambda\tau/2-\varepsilon}.
$$
取充分小的 $\varepsilon$ 和充分大的 $k$，方括号一致有界，由上述 $d'\sigma+\lambda\tau/2<d'-\Delta$ 即得。这里局部接通只用有限尺度的柱纪录估计，并未先取 $\tau=0$。

合并 (6) 得每座小窗的 $P_j\ge c e^{-C M}$。由 (3)、(4)，好记录必须满足
$c n^{-1/8} e^{-C M}\le C n^{-1/2}$。选 $n=\lceil e^{C_3 M}\rceil$，$C_3$ 足够大，便不可能。若 $n>r^\delta$，则与[避盒证明末段](bypass.md#普通桥先避盒再用二荷势)一样，直接用同点界付 $n$ 的一个固定幂。于是
$$
   \mu\{\mathcal C_{d,D}\ge c,\ N_r\le M V_{r,D}\}
                                 \lesssim e^{C M} U_*/b_r .
$$
还原最初给定支撑时的因子二，按 $M$ 的整数档求和，得到 (1)。
