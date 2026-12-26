# 只测一张壳的总变差

**原格推导，待复核。** 取[有序两表](ratio.md)的临界三维自由 XY 以及相同的 $t_\pm,u,A,B$。这里令
$$
       E=\|\mu_+|_{\partial Q_s}-\mu_-|_{\partial Q_s}\|_{\rm TV}
                                                 +(t_+-t_-)
$$
为一张格点壳的总变差距离加一次剂量差，总变差距离取事件概率差的上确界。令 $\beta_0<3/4$ 为[全尺度 (3)](full.md#全尺度输入)的上幂，$L=\log(2+E/A)$。

## 结论

无 W。有
$$
         \boxed{\qquad
             A+B\lesssim E,\qquad
             B\lesssim \sqrt{A E}\ L^{5\beta_0/6}.
         \qquad}                                                    \tag{1}
$$
$A=0$ 时 $B=0$。可将 $\partial Q_s$ 换成任一固定倍率的同心壳，常数可依赖倍率。由于[正差分概率 (3)](ratio.md#正的差分概率)，(1) 同样适用于该页的 $D_*$。

若有[纯二次场间断](tangent.md)，则存在 $t_\pm\to0$、$u\to u_0$ 的两表列，$A\to0,\ t_+-t_-=o(A)$，且
$$
      \|\mu_+|_{\partial Q_s}-\mu_-|_{\partial Q_s}\|_{\rm TV}
            \ \gtrsim\,
             \frac{A\log^2(1/A)}
                  {[\log\log(1/A)]^{5\beta_0/3}} .                  \tag{2}
$$
这保留了对数平方，只损一个双重对数幂。尚未取得相反方向的严格改进。

## 任意外角下的尾

设 $S,V$ 分别是一座边长 $r$ 格盒上的一荷、二荷实部均值，除以 $a_r,b_r$。两座盒可以不同，都放在 $Q_{s/4}$，$r\le c_0s$，$c_0$ 充分小。记 $p=3/(2\beta_0)>2$。给定 $\partial Q_s$ 上的任意外角 $\xi$，在两表或其一次场插值下均有
$$
                    E_\xi e^{c(|S|^{2p}+|V|^p)}\lesssim1             \tag{3}
$$
某个固定 $c>0$。

说明[小窗指数矩 (1)](guard.md#局部指数矩)中的剂量依赖。对 $T\ge1$，分别求 $T S,T V$ 的对数指数矩。在无背景全格，两个上界分别为 $C T^{3/(3-\beta_0)}$ 和 $C T^{3/(3-2\beta_0)}$。以 $V$ 为例，按 Ginibre 用齐次场的单点磁化积分。选择 $l\lesssim r$ 使 $1/\Gamma_l\asymp T/\Gamma_r$，若超过格点常数强度则直接用 $W_i\le1$。在前一情形，
$$
       b_l/b_r\lesssim (r/l)^{2\beta_0}
                           \lesssim T^{2\beta_0/(3-2\beta_0)}
$$
由[全尺度输入](full.md#全尺度输入)，故所用单点上界至多为右端乘 $C b_r$。在超过格点强度时同一式右端已足以控制 $1/b_r$。对 $S$ 将上幂换为 $\beta_0$。加硬外壁只增 $O(1)$，已有弱混合背景时，[该指数矩证明](guard.md#局部指数矩)中 Hölder 的第二项仅含背景，固定剂量版已经一致控制，第一项只把 $T$ 放大了固定倍。对给定任意外角仍按全对齐比较。两种符号都可，指数尾优化并应用 Cauchy 即得 (3)。

一次场在整个 $Q_s$ 改变时，插值导数读数 $H_s\sum_{Q_s^\circ}X_i$ 的条件二范数一致有界，见[触壁的一次场层和](guard.md#小窗四荷)。故对任意满足 $|F(v,x)|\le C e^{c(|x|^{2p}+|v|^p)/3}$ 的函数，
$$
                        |\delta F(V,S)|\lesssim E .                  \tag{4}
$$
先在相同外角下积分协方差，再比较同一条件期望在两种外角律中的积分。取边长为 $s$ 固定小比例的两种归一窗，得到 (1) 的首项。特别 $A_r=A a_s/a_r,\ B_r=B b_s/b_r$ 各自也至多为 $C E$。

## 以两种增量为权

在[有序振幅及条件 Ising](ratio.md#保留每种增量的高矩)的耦合下，记 $\Delta V=V_+-V_-$，$\Delta S=E_+ S-E_- S$，两者非负，均值分别为 $B_r,A_r$。取
$$
 \begin{aligned}
   \phi(v)&=2+\arctan v,\quad \psi(v)=\exp[t(1+v^2)^{p/2}],\\
   G(v,x)&=\phi(v)e^{t|x|^{2p}},\\
   F(v,x)&=G(v,x)+\psi(v)x+
                C_t\int_0^v (1+u^2)\exp[5t(1+u^2)^{p/2}]\,du .
 \end{aligned}
$$
$t>0$ 固定充分小。$G$ 对 $x$ 偶凸，对 $v$ 递增。$C_t$ 充分大时 $F$ 也对 $v$ 递增，因为 $|\psi'(v)|\lesssim_t \exp[2t(1+v^2)^{p/2}]$，$|\psi'(v)x|$ 用 $\phi'(v)e^{t|x|^{2p}}$ 及积分项的导数由 Young 上盖。两函数都满足 (4) 的增长要求。

照前引证明先改条件符号图和窗的系数，再改 $V$。取 $G$ 的第二步以及 $F$ 第一步中 $\psi(v)x$ 的部分，得
$$
    \mathbb E\left[\frac{\Delta V}{1+V_+^2+V_-^2}
                  E_+e^{t|S|^{2p}}\right]\lesssim E,\qquad
    \mathbb E[\psi(V_-)\Delta S]\lesssim E .
$$
$\mathbb E$ 只平均两表振幅的耦合。另对 $V+V^3$ 用 (4)，有
$\mathbb E[(1+V_+^2+V_-^2)\Delta V]\lesssim E$。Cauchy 给
$$
                     \mathbb E[\Delta V E_+ e^{t|S|^{2p}/2}]
                                  \lesssim E.
$$
以两种非负增量分别作权，用 Jensen 即得
$$
  0\le \delta(VS)\lesssim
      B_r\log^{\beta_0/3}(2+E/B_r)
               + A_r\log^{2\beta_0/3}(2+E/A_r) .                    \tag{5}
$$
零增量项按零处理。上式只使用两表的条件 Ising 比较与 (4)，有限自由盒上先作耦合，固定格距后送穷竭即可。

## Gram 式与壳的位置

在[四荷近对 (5)–(6)](ratio.md#四荷在近对上的求和)中可把 $D_*$ 换为 $E$。说明两个小盒的外表变化不直接由所测大壳的总变差上盖时的处理。先给定大壳角表，两个小盒的条件均值的积至多 $C a_r b_r^2$，因此对大壳的变化只付总变差。给定相同大壳而改变内部场时，在两座小盒中同时改变作用的直接费用由[小窗四荷及差分 (2)](guard.md#小窗四荷)给出。改变两座小盒外的场时，所需协方差中先积分小盒，仍留下模至多 $C a_r b_r^2$ 的读数。其余场的导数读数条件二范数由大壳层和及两座小盒各自的层和上盖，故多付一次 $t_+-t_-$ 足够。也可以对小盒外边缘直接求导，导数为全场读数的条件均值减去总均值。由此所引近对求和保持原归一。

以 (5) 代入[两表 Gram (8)](ratio.md#分母及-gram-式)。令 $a=a_r/a_s,\ b=b_r/b_s$，$r\le c_0s$ 充分大，得
$$
      B\lesssim
         \sqrt{A E}\ b\sqrt a
         +B\frac a b\log^{\beta_0/3}(2+bE/B)
         +A\log^{2\beta_0/3}(2+aE/A) .                              \tag{6}
$$
若 $A=0$，在格点的两个 Gram 指标取 $x,3x$ 即得 $B=0$。以下可设 $B\ge A>0$。取足够大的固定 $K$，从不超过 $c_0s$ 的首个倍增档往下，第一次达到
$$
                        b/a\ge K L^{\beta_0/3}.
$$
相邻档比值有固定界，首档不满足可由选择 $K$ 保证。由[严格历史 (1)](../aperture/kernel.md#原格的接线谐波与真盒条件密度)有 $a^2\lesssim b$，故 $a\lesssim K L^{\beta_0/3}$，$b\lesssim K^2 L^{2\beta_0/3}$。于是 (6) 的第二项至多 $C K^{-1}(1+\log K)^{\beta_0/3}B$ 可吸收。第一项所付 $b\sqrt a\lesssim_K L^{5\beta_0/6}$，第三项亦在目标内。若一直到格点仍未达到，或初达时 $r$ 有界，则 $a_s/b_s\lesssim K L^{\beta_0/3}$。仍用单点 $x,3x$，其中 $\delta C(3x)\lesssim E$ 由条件二范数的导数界和大壳总变差。所付 $1/(b_s\sqrt{a_s})\lesssim K^{5/2}L^{5\beta_0/6}$ 同样足够。若所测壳为别的固定倍率，先把 $c_0$ 相应缩小，(3) 和各层和只变常数。这证明 (1)。

沿[切向压强的间断列](tangent.md#一个仍缺的充分条件)令 $t_+-t_-=o(A)$，已有 $B\gtrsim A\log(1/A)$。若 $E/A>\log^2(1/A)$ 则 (2) 直接成立，否则 $L\lesssim\log\log(1/A)$，代回 (1) 即证。
