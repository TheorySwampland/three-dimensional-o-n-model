# 完全切缝过程的整窗响应与电荷凸对偶

取[完全切开估计](partition.md)中三维临界方柱，$T=\mathcal T_R$ 创历史纪录。每层选定一条横贯直缝，将穿缝边同时置为 $J\in[0,\beta_\chi]$，其余保持原强度，沿时间重复。也可同时选固定数目的缝。记 $E_p(J)$ 为相对扇区能量，$d_p=E_p-E_{p-1}$，$\gamma_p=d_{p+1}-d_p$。在 $J>0$ 处写
$$
 B_p(J)=-\partial_J E_p(J)=J^{-1}\sum_{e\ \mathrm{穿缝}} b_e(p;J)\ge0 ,
$$
其中 $b_e=-\partial_{\log J_e}E_p$ 是[逐边响应](../lee/density.md)。$J=0$ 时能量由算子范数连续延拓。

## 结论

取任意 $\epsilon>0$，写 $w(p)=(1+\log p)^{1+\epsilon}$。给定 $0<\eta<1$，存在同一个可测集 $\mathcal G_R\subset(0,\beta_\chi)$，长度至少 $(1-\eta)\beta_\chi$，使对每个 $J\in\mathcal G_R$、全部 $1\le p\le\lfloor T\rfloor$ 以及每个 $0\le J'\le\beta_\chi$ 都有
$$
 \boxed{\quad
 \frac R p |E_p(J')-E_p(J)|
 \le C_{\epsilon,\eta}
 \min\left\{1,\ u^{2/3},\
          \frac{u}{p^{-1}+R\gamma_p(\min\{J,J'\})}\right\},
 \qquad u=w(p)|J'-J| .\quad}                                            \tag{1}
$$
同一集合上还同时有
$$
 \boxed{\quad
 \sum_{P\le p<2P}\frac{R B_p(J)}p
             \left(\frac1p+R\gamma_p(J)\right)
 \le C_{\epsilon,\eta} w(P)
 \qquad (P=2^k\le T).\quad}                                              \tag{2}
$$
因此每段 $[P,2P)$ 中除至多 $\theta P$ 个例外荷，均有 $B_p(J)\le C_{\epsilon,\eta}\theta^{-1} p\,w(p)/R$。对任一个别荷，(2) 另给 $B_p(J)\le C_{\epsilon,\eta} p\,w(p)/[R(p^{-1}+R\gamma_p(J))]$。常数允许依赖固定缝数，对缝的位置、半径及荷数一致。这里的 $2/3$ 次方控制逐个荷在有限强度区间的变化，并未给全部荷同时的线性模。

## 两种面积

对每个所列二进 $P$，在 $x=p/P$ 处置 $f_J(x)=R E_p(J)/P$，在 $[0,2]$ 上作分段线性插值。由[完全切开 (3)](partition.md)，即使将整个窗口扩大至 $4T$，也有 $R E_p(J)\le C p$。扩大时可直接用该文 (1)，或用 $E_{4p}\le 16 E_p$。由整数凸性得 $R d_{2P}\le R E_{4P}/(2P)\le C$。所以 $f_J$ 凸，斜率在统一的 $[0,L]$ 内，$L\ge1$，且随 $J$ 增加逐点不增。

取限制在 $[0,2]$ 的共轭函数
$$
 f_J^*(s)=\max_{0\le x\le2}\{s x-f_J(x)\},\qquad
 A_P(J)=\int_0^2 f_J(x)\,dx-\int_{-2L}^{2L} f_J^*(s)\,ds .
$$
第一项是电荷能量曲线下的面积，第二项读取相同荷窗的化学势压强。$A_P$ 连续不增，总变差至多 $C$。对 $J_0<J_1$ 记 $\Delta A=A_P(J_0)-A_P(J_1)$，简记 $f_i=f_{J_i}$。有
$$
 \begin{aligned}
 \Delta A&\ge c\max_{1\le x\le2}(f_0(x)-f_1(x))^{3/2},\\
 \Delta A&\ge \sum_{P\le p<2P}
 \left(\frac1P+R\gamma_p(J_0)\right)
              (f_0(p/P)-f_1(p/P)).
 \end{aligned}                                                           \tag{3}
$$

第二式的第一部分直接在网格作梯形积分。对偶部分用互不重叠内点的区间 $[R d_p(J_0),R d_{p+1}(J_0)]$。在每个这样的区间上，$p/P$ 是旧曲线的最优点，将其代入新曲线的最大值，得到共轭函数的增量至少为 $f_0(p/P)-f_1(p/P)$。

证明第一式。固定 $x\in[1,2]$ 及 $\alpha=f_0(x)-f_1(x)>0$。取 $f_0$ 在 $x$ 的斜率 $s_0\in[0,L]$ 的支撑直线 $\ell$，端点用单侧斜率即可。令
$$
 I=\{y\in[0,2]: f_1(y)\le\ell(y)-\alpha/2\},\qquad b=|I|.
$$
$I$ 是包含 $x$ 的区间。$f_1-\ell$ 为 $2L$-Lipschitz，且 $\alpha\le 2L$，故只计 $x$ 左边已有 $b\ge\alpha/(4L)$。原面积至少下降 $\alpha b/2$。

再取 $|\delta|\le\alpha/(8b)$。若 $|y-x|\le2b$，则 $\delta(y-x)-(f_0(y)-\ell(y))\le\alpha/4$。若 $|y-x|>2b$，从 $x$ 到 $y$ 必经过 $I$ 的一个端点，距离至多为 $b$。由 $f_1-\ell$ 的凸性，
$$
 f_0(y)-\ell(y)\ge f_1(y)-\ell(y)
 \ge -\alpha+\frac{\alpha}{2b}|y-x|.
$$
因此这时也有 $\delta(y-x)-(f_0(y)-\ell(y))\le\alpha/4$。取最大值得
$$
 f_0^*(s_0+\delta)\le (s_0+\delta)x-f_0(x)+\alpha/4 .
$$
而 $f_1^*(s_0+\delta)\ge(s_0+\delta)x-f_1(x)$，故在这个长 $\alpha/(4b)$、包含于 $[-2L,2L]$ 的区间内，对偶函数至少上升 $3\alpha/4$。两种面积合计至少 $\alpha b/2+3\alpha^2/(16b)\ge c\alpha^{3/2}$。这证明 (3)。

## 所有荷段只去掉一次例外集

将 $A_P$ 在端点外作常值延拓。取有限非负测度
$$
 \nu=\sum_{2^k\le T}(1+k)^{-1-\epsilon}(-dA_{2^k}),\qquad k\ge0 .
$$
其总质量至多 $C_\epsilon$，且无原子。由一维极大不等式，可删去长度至多 $\eta\beta_\chi$ 的集合，使余下每个 $J$ 及含有 $J$ 的任意区间 $I$ 均满足 $\nu(I)\le C_{\epsilon,\eta}|I|$。具体地，从密度超过阈值的区间族中选不交子族，用三倍扩大覆盖原族的有限子族，再由内正则性取极限即可。故在余集内有
$$
 |A_P(J)-A_P(J')|\le C_{\epsilon,\eta} w(P)|J-J'|.
$$
对 $P\le p<2P$ 用 (3) 及原能量界即得 (1)。取 $J_0=J$ 并令 $J_1\downarrow J$，第二式逐项求极限即得 (2)。这里不必先要求 $A_P$ 可微，各能量的可微性来自正耦合时首特征值单重。先在每个固定截面读出全部扇区能量，随后选择共同的 $J$ 集合。

## 由有限幅度回到导数

把例外集预算的一半留给右端长度 $\eta\beta_\chi/2$ 的区间，在余集还能同时得到
$$
 B_p(J)\le C_{\epsilon,\eta} p^{3/4}R^{-1/2}
                     w(p)^{1/2}\log^{1/4}(2R),\qquad 1\le p\le T .        \tag{4}
$$
事实上，对 $0<t\le\eta\beta_\chi/2$ 用[整段插值 (3)](finite.md)沿增边方向取切线，得到
$$
 E_p(J+t)-E_p(J)\le-tB_p(J)+C R\log(2R)t^2 .
$$
该文的对数范数凸性对两个方向都成立。中性曲率上界只用沿途耦合不超过 $\beta_\chi$，一条直缝上对每个端点求和的平方核至多 $C\sum_{j=0}^{8R}(1+j)^{-1}$，固定多条缝只改常数。用 (1) 的第二项控制有限差，得
$$
 B_p(J)\le C_{\epsilon,\eta}(p/R) w(p)^{2/3}t^{-1/3}
                              +C R\log(2R)t .
$$
取 $t=[p\,w(p)^{2/3}/(R^2\log(2R))]^{3/4}$ 即可，因 $p\le T\le C R$，充分大 $R$ 时所取步长统一可用。有限多个小半径直接用 (2)，这些半径的能量常数也可由仅保留独立时间链得到。

## 边际能隙单调性的障碍

若所有 $d_p$ 都随 $J$ 不增，则 $B_p$ 随 $p$ 不减，(2) 对一整个相邻荷段求和即可把线性模推广到每个 $p$。但这种单调性即使在镜像自由柱上也会失败。

取两个相同的自由方柱，以相邻壁上一组不空的镜像对应边连接，强度均为 $J$。记总荷 $i$ 的传递首值为 $\Lambda_i(J)$，单柱首值为 $\lambda_i$。当 $J=0$ 时，荷一有两种最优分配 $(1,0),(0,1)$。由[镜像柱试向量 (3)](split.md)的同一计算，
$$
 \Lambda_1(J)\ge\lambda_1\lambda_0(1+c J),\qquad
 c=\tfrac12\sum_{w}\big|\langle\psi_1,z_w\psi_0\rangle\big|^2>0 .
$$
而荷二在 $J=0$ 时只有 $(1,1)$ 最优，由[有限图严格荷凸性](../embedding/charge.md)及整数凸性。故 $\Lambda_2(0)=\lambda_1^2$ 单重。连接作用的每项都使两个分量的荷各改变一单位，其对角矩阵元为零。由单重本征值微分及局部解析性，$\Lambda_2(J)=\lambda_1^2+O(J^2)$。于是
$$
 d_2(J)-d_2(0)=
 \log\frac{\Lambda_1(J)}{\Lambda_1(0)}-
 \log\frac{\Lambda_2(J)}{\Lambda_2(0)}
 \ge c J+O(J^2)>0
$$
对充分小的 $J>0$ 成立。这给出自由矩形截面上的反例，未对原奇数边长方盒的每种具体缝断言同一现象。

一个仍足够的弱化条件是
$$
 \sum_{p=1}^{2P}\int_0^{\beta_\chi}|\partial_J d_p(J)|\,dJ
 \le C P/R \qquad(P=2^k\le T).
$$
确实 $B_j\le\sum_{p\le2P}|\partial_J d_p|$ 对 $j\le 2P$ 成立，可再按 $(1+k)^{-1-\epsilon}$ 对各段的 $R/P$ 倍加权后用一次 Markov 不等式。这个总变差估计以及由此期望的全部荷同时的 $B_p\lesssim p\,w(p)/R$，本篇均未证明。
