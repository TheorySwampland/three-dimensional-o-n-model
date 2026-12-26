# 单份普通桥插入许多对同向磁腿

**原格推导，待复核。** 三维最近邻自由 XY 取 $\beta_\chi$，假设[非零全格距磁场极限 W](../normalization.md)、[标准柱曲率界 H](../../os/vector/twist.md)。下文用的是[命中递推](../kelvin/budget-hit.md)的格盒和时间。用一组有实际配偶的普通磁腿代替在小盒外的指数衰减。小盒必须保持原图，测试本身可以伸入小盒。一次插入的亏损只付当前图的一访。

## 几何和读数

有限原格子图，耦合及平方振幅在 $Q_{Ls}$ 以外可任意削弱。内部完整，$L$ 取足够大的固定常数。$C(P)$ 是当前图的复荷矩，按每个标签带实际振幅，$G(i,j)=C(i-j)$。$\mu$ 是 $x,y$ 间质量 $G(x,y)$ 的普通复桥，端点任取，也可各自按非负权混合。$T_i$ 是实际时间，$\widehat C(P)$ 为读完桥后扣去这些时间所得的图上同一读数。写
$$
 g_s=a_s^2=G_\infty(0,se_1),\qquad
 b_s^2=C_\infty(2\cdot0-2se_1),\qquad
 \Gamma_s=s^3 b_s,\qquad
 H_0=\frac1{\Gamma_s}\int T_{Q_{10s}}\,d\mu .
$$
用 $q=2\Delta$、$\tau=3-D_2$，有 $1<q<D_2<3/2$，见[真二荷指数](../endpoint/coincidence.md)。在[小接线](../smoothing/pin.md)中取 $\gamma>1/2$，减小到 $2\gamma+q<3$。

固定大整数 $K$，取 $r=\lfloor s/K\rfloor$，$s$ 充分大。用[命中递推 (4)](../kelvin/budget-hit.md#同时看许多小盒)中半径 $r$ 的盒 $J$ 覆盖 $Q_{3s}\setminus Q_{2s}$，$10J$ 重数有界，$J^*=L_0 J$。$L_0$ 充分大，固定在 $K$ 以前，使 $10J$ 可用[双窗的反向估计 (1)](../wire/loss.md)。设 $\Lambda(r)$ 是该文献链中[命中界 (2)](../kelvin/budget-hit.md#真实时间与条件)在 $L_0J$ 完整、两点在其外面时的最优常数。$L_0$ 如需增大可先增大后固定。初始 $L$ 也可更大。

在每个 $J$ 选两张概率表 $U,V$，下标 $J$ 暂略。令 $0<\eta<1$ 固定，$d=\lfloor sK^{-\eta}\rfloor$，$\xi_J$ 为盒心。要求
$$
 \begin{aligned}
   \operatorname{supp}U&\subset Q_{B d}(\xi_J), & U_i&\le B/d^3,\\
   \operatorname{supp}V&\subset Q_{10s}\setminus Q_{s}(\xi_J),
          &V_i&\le B/s^3 ,
 \end{aligned}
$$
$B$ 是预定常数，取 $K$ 足够大使第一处支撑也落在 $Q_{10s}$。每次重复概率表都重新求和。记
$$
 P_j=jU-jV,\qquad F_j=C(P_j),\qquad f_j=F_j/(a_d a_s)^j ,
                  \qquad F_0=f_0=1 .
$$
写 $\widehat F_j=\widehat C(P_j)$。选定 $0<A<2\gamma(1-\eta)-\eta\Delta$。允许每个盒选一个不同的整数 $k$，要求 $1\le k\le m$、$m$ 固定，且
$$
        f_k\ge c_* K^{-Am}, \qquad f_{k-1}\le C_* K^A f_k.          \tag{1}
$$
这里及下文取固定 $K$ 后允许 $s$ 足够大。

## 结论

用 $\mathcal A_J=\{\widehat F_k\ge F_k/2\}$，并置
$$
       R_J=\frac1{F_k}\operatorname{Av}_{a,b\in10J}
                            C(a+b-x-y+P_k).
$$
有
$$
 \boxed{\begin{aligned}
   \mu\left(\bigcup_J\mathcal A_J^c\right)&\le C_K H_0,\\
   \int_{\mathcal A_J}T_{10J}\,d\mu&\le C |10J|\,\frac{b_r}{g_r}\, R_J .
 \end{aligned}}                                                    \tag{2}
$$
若 $x,y$ 在所有 $J^*$ 以外，则还有
$$
 \boxed{\quad
 \mu\{\gamma_{\rm path}\cap Q_s\ne\varnothing\}
     \le C_K H_0+\frac{C\Lambda(r)}{K\Gamma_r}
                   \frac{b_r}{g_r}\sum_J |10J|\,R_J .
 \quad}                                                             \tag{3}
$$
$C$ 可依赖 $m,B,c_*,C_*$、固定指数及几何常数，不依赖 $s,K$ 或初始外图。$C_K$ 还可依赖 $K$。这里 $\gamma_{\rm path}$ 只表示桥的步列。

## 亏损与误入

由[全表亏损 (1)](../row/loss.md)，
$$
      \int (F_k-\widehat F_k)\,d\mu
             \le k^2 F_{k-1} C(x+y-U-V).
$$
因 $K$ 固定，右侧最后一项至多 $C_K g_s H_0$，用 $U,V$ 的密度上界及[同号双窗上界 (1)](../wire/pair.md)即可。结合 (1) 并对 $O(K^3)$ 个盒求并得 (2) 第一式。

在初始图或扣时后任何一张余图上，按 $P_k$ 读出实际配偶的 $k$ 条普通桥，所用标签都保留。总质量为相应的 $F_k$ 或 $\widehat F_k$。其中至少一条进入 $J^*$ 的质量至多
$$
                    C k^2 F_{k-1}\,g_d\,(r/d)^{2\gamma}.            \tag{4}
$$
确实指定一对相连的腿先读，全部未用腿放大回初始图。第一路的两腿 $u,v$ 依 $U,V$ 求和。若 $l=|u-\xi_J|_\infty\ge C_0 r$，$C_0$ 充分大，则[一盒访问 (1)](../report/route.md)给出上界 $C g_l(r/l)^{2\gamma}$。这里只取 $l$ 作两端的共同距离下界，允许 $v$ 远得多。该文在一盒时也可直接用[实际触及](../winding/replace.md#实际触及)，继以同汇点次乘性。每枚外腿先给自己半径 $l/10$ 的盒界，付[全正单臂](../crown.md)的 $C a_l$，再把 $J^*$ 的一荷传到距它 $l/4$ 处，付 $C(r/l)^\gamma$。这只要求图可补到全格，并不要求余图完整。$l<C_0 r$ 用 $G_\infty(u,v)\lesssim g_s$。按 $U$ 在二进壳求和，用 $q+2\gamma<3$，即得 (4)。

由 (1)，(4) 除以 $F_k$ 后至多
$$
                C K^{A+\eta\Delta-2\gamma(1-\eta)} .
$$
这里 $\lim_{s\to\infty}a_d/a_s=K^{\eta\Delta}$。故可取 $K$ 足够大使 (4) 至多 $F_k/4$。这是对每份余图的绝对上界，没有给它除以余图自己的配分读数。

## 改换先后次序

令 $\rho$ 是初始图上这 $k$ 条桥的非归一测度，限制到全部避开 $J^*$。写 $\mu'$、$C'$ 为读完它们后的普通桥与荷矩。则对只读 $x,y$ 间普通桥的任意非负 $D$，
$$
                \int_{\mathcal A_J}D\,d\mu
                         \le\frac4{F_k}\int\!\!\int D\,d\mu'\,d\rho .
                                                                    \tag{5}
$$
先给 $x,y$ 间的桥时，$\mathcal A_J$ 上扣掉 (4) 后至少还有 $F_k/4$。反过来先给 $P_k$ 上指定配偶的各路，按[绝对时间密度 (3)](../../os/vector/suffix.md#时间密度)，各步权和最后余图与初始图的配分比都不变。这里 $x,y$ 始终指定相连。

现在 $J^*$ 完整，故[反向估计 (1)](../wire/loss.md)可用于 $\mu'$，
$$
       \int T_{10J}\,d\mu'
                \le C |10J|\frac{b_r}{g_r}
                              \operatorname{Av}_{a,b\in10J} C'(a+b-x-y).
$$
把 $C'$ 对 $\rho$ 积分，放开各路避开 $J^*$ 以及 $P_k$ 的腿只在自身内部配对的限制，得到 $C(a+b-x-y+P_k)$ 的上界。由 (5) 得 (2) 第二式。对命中 $J$ 的指示用 (5)，在右侧先用 $\Lambda(r)$ 乘以余图的 $\Gamma_r^{-1}\int T_{10J}\,d\mu'$，再作同样的估计。每条命中 $Q_s$ 的路都要进入至少 $cK$ 座不同的 $J$。先剔除一次 $\bigcup_J\mathcal A_J^c$ 后再合计，即得 (3)。

## 需要的幂

若对任意弱两端能同时选取 (1) 及
$$
       \frac{b_r}{g_r\Gamma_s}\sum_J |10J|\,R_J
                         \le C K^{-p} H_0,\qquad p>\tau-1,           \tag{6}
$$
且初始 $L=L_0$ 固定，则给定充分大的一个 $K$ 就有 $\Lambda(s)\le C_K+\Lambda(\lfloor s/K\rfloor)/2$。这是用 $\Gamma_s/\Gamma_r\to K^\tau$ 后在 (3) 取上确界。小半径的有限性见[同一递推的起点](../kelvin/budget-hit.md#同时看许多小盒)。只需固定比例选档，不要求随格距增加磁腿数。

[一枚完整远窗](shift.md)给出一个达到 (6) 幂次的情形。触及该窗的远端在读完任意一份探针以后一般不再保持该情形，因此这里还没有无条件迭代 (3)。
