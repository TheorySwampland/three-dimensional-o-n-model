# 增强易轴后条件磁化的任意幂上尾

研究推导，待复核。有限简单图，最大度数有统一上界。单位球面 $N=4$，$X_i,Y_i,Z_i,W_i$ 为四个坐标，令 $a_i=X_i^2+Y_i^2$。普通边强 $\beta_{ij}$ 在给定的正紧区间。用 $\lambda_{s,q}$ 表示
$$
  \sum_{ij}\left[\beta_{ij}(X_iX_j+Y_iY_j)
                  +(\beta_{ij}-q)(Z_iZ_j+W_iW_j)\right]+s\sum_i X_i^2
$$
下的平面半径平方律，不加纵场。给定 $a$ 后，活动平面是普通边强 $\beta_{ij}\sqrt{a_i a_j}$ 的圆周。允许把条件模型的单点项另改为 $z a_i\cos^2\theta_i$，再加纵场 $h_i\sqrt{a_i}\cos\theta_i$。固定一处 $o$，记
$$
       m(a)=\langle\cos\theta_o\rangle_{a,z,h},\qquad
       g(a)=\sqrt{a_o}\,m(a).
$$
假定 $z,s,q,h_i$ 非负有统一上界，沿比较的整段 $\beta_{ij}-q$ 有正下界。下文先取 $h_i>0$。

## 结论

给定 $\delta>0,B>0$，存在 $\epsilon>0$ 及 $R_0<\infty$，只再依赖上述参数范围与度数，使 $R\ge R_0$ 时
$$
     \boxed{\qquad
       \lambda_{s+\delta,q+\delta}(g)\le R^{-1}
          \quad\Longrightarrow\quad
                 \lambda_{s,q}\{m\ge R^{-\epsilon}\}\le R^{-B}.
       \qquad}                                                      \tag{1}
$$
场表、活动平面的 $z$、图的大小和 $o$ 都不影响常数。平均假设也可在活动平面强度 $z'\ge z$ 下核对，由 Ginibre 即得。与[条件矩比较](../axis/power.md)不同，这里尾概率中允许**任意指定的幂次**，代价为判定大值时的指数可能很小。需要同时略减另一平面的耦合。

## 辅助的径向权

写 $\ell(r)=1-\log r$，$\phi(r)=-\ell(r)^3$。在 $\lambda_{s,q}$ 的密度中乘
$$
             \exp\left(v\sum_i\phi(a_i)\right)
$$
再归一，记为 $\lambda_{s,q,v}$，其中 $0\le v\le1$。此律关于 $a$ 满足 FKG 格条件，且随 $s,q,v$ 随机增加。确实两块条件圆周的配分关于各自半径平方对数超模，后一块取 $1-a$ 是同时反向。又
$$
     \partial_s \log Z_{\rm act}(a;s,0)
        =\sum_i a_i\langle\cos^2\theta_i\rangle_{a,s,0},
     \qquad \partial_q\log Z_{\rm pas}(a;q)=-\sum_e H_e(a),
$$
其中 $H_{ij}$ 是给定半径时 $Z_i Z_j+W_i W_j$ 的均值。前一式各被加数减去 $a_i/2$ 后仍递增，后一式各 $H_e$ 递减。这些都只用圆周 Ginibre，见[半径平方](../axis/power.md#半径平方)。每个坐标的条件密度相对
$$
             d\rho_v(r)\ \propto\ e^{v\phi(r)}dr,\qquad 0<r<1
$$
一致在两个正常数之间，因为只改动有界项数的局部指数。每个固定大小的点集亦然。$\rho_v$ 的各固定阶对数矩一致有界，且每个内区间的概率有统一正下界。

有常数 $C$ 使
$$
          \partial_v\lambda_{s,q,v}(g)
             \le C\,(\partial_s+\partial_q)\lambda_{s,q,v}(g).
                                                                    \tag{2}
$$
这里 $g$ 固定，不随 $s,q,v$ 改变。为证此，先只取一个坐标 $r=a_i$，以 $w$ 表示其余坐标，$P_r$ 为其条件律，$f(r)=P_r g(r,\cdot)$。记活动块和另一块的角配分对数分别为 $L_A,L_B$。在内区间有
$$
 f'(r)= P_r\partial_r g+
        \operatorname{Cov}_{P_r}(g,\partial_r L_A)
        +\sum_{e\ni i}\frac{\beta_e-q}{2(1-r)}
                              \operatorname{Cov}_{P_r}(g,-H_e).
                                                                    \tag{3}
$$
各项非负。这些式子在有限图上先限在紧内区间即可微分，最后对 $r$ 积分用单调收敛。

对 $0<r\le1/4$ 及 $1/3\le b\le1/2$ 有
$$
  0\le\partial_r g(r,w)\le C\partial_b g(b,w),\qquad
  0\le\partial_{w_j}\partial_r L_A(r,w)
                         \le C\partial_{w_j}\partial_b L_A(b,w).
                                                                    \tag{4}
$$
确实余弦单项式均值的分子及两余弦的协方差乘配分平方，都对非负作用参数有非负 Taylor 系数，前者直接展开，后者用两份角的和差积分平方。参数为普通键、$X$ 场及单点平方，亦可先拆成各个余弦。对 $\sqrt r$ 微分时显式的半径幂和这些协方差给出非负项；对 $\log Z$ 混合微分时还可有普通边项的一阶均值。将 $\partial_r$ 写成对 $\sqrt r$ 微分再除 $2\sqrt r$，在乘该块配分平方后，只得到非负整数次 $r$ 的幂级数。确实原配分及带 $g$ 的分子都关于 $\sqrt r$ 为偶函数，由该点角平移 $\pi$ 得到，$o=i$ 时 $g$ 的显式 $\sqrt r$ 在这里是必要的。对数混合微分的分子同样逐点为偶函数。最后用局部配分比有界得到 (4)。这一比较只用于活动块从小半径升至中间值。

由 (4) 及 $g$ 单调，
$$
 P_r\partial_r g\le C P_r[g(1/2,\cdot)-g(r,\cdot)]
                        \le C[f(1/2)-f(r)].
$$
对第二项，置 $D=dP_{1/2}/dP_r$，因局部权有界而有 $D\ge c>0$。对每个其余坐标，
$$
       \partial_{w_j}\log D
            \ge\int_{1/3}^{1/2}\partial_{w_j}\partial_b L_A(b,w)\,db
            \ge c\,\partial_{w_j}\partial_r L_A(r,w).
$$
故 $C D-\partial_r L_A$ 递增，条件 FKG 给
$$
       \operatorname{Cov}_{P_r}(g,\partial_r L_A)
               \le C[P_{1/2}g(r,\cdot)-P_r g(r,\cdot)]
               \le C[f(1/2)-f(r)].
$$

把 $\lambda=\lambda_{s,q,v}$ 在 $a_i$ 的边缘记作 $\xi$，置
$k_\psi(r)=\operatorname{Cov}_\xi(\mathbf1_{\{a_i>r\}},\psi(a_i))$，$k_1$ 特指 $\psi(a_i)=a_i$。则
$$
   \operatorname{Cov}_\lambda(g,\phi(a_i))
                   =\int_0^1 f'(r)k_\phi(r)\,dr .
$$
在 $r\ge1/4$ 时有 $k_\phi\le C k_1$。这是因为上下段的 $\phi$ 条件均值差有界，而坐标本身的条件均值差有统一正下界。在 $r\le1/4$ 时有 $k_\phi(r)\le C\,d\xi/dr$，因为
$$
        \int_0^r \ell(t)^3 e^{v\phi(t)}dt
             \le C r \ell(r)^3 e^{v\phi(r)}\le C'e^{v\phi(r)} .
$$
由 (3) 及上述两个比较，前两项在小半径的贡献至多
$C\int_0^{1/4}[f(1/2)-f(r)]\,d\xi(r)\le C'\operatorname{Cov}_\lambda(g,a_i)$，最后一步在独立双份协方差中让另一份的 $a_i$ 取到 $3/4$ 以上即可。各个 $H_e$ 项的贡献至多 $C\operatorname{Cov}_{\lambda}(g,-H_e)$，因为给定 $r$ 后的条件均值都随 $r$ 递增。于是
$$
      \operatorname{Cov}_\lambda(g,\phi(a_i))
         \le C\operatorname{Cov}_\lambda(g,a_i)
                         + C\sum_{e\ni i}\operatorname{Cov}_\lambda(g,-H_e).
$$
求和得到 (2)。沿直线降低 $v$ 同时增大 $s,q$，故存在只依赖参数范围及 $\delta$ 的 $v_*>0$，使
$$
      \lambda_{s,q,v}(g)\le\lambda_{s+\delta,q+\delta}(g)
                                    \qquad (0\le v\le v_*).
                                                                    \tag{5}
$$

## 两处对数的乘积

下文取任意递增事件 $E$。仍记 $\lambda=\lambda_{s,q,v}$，写 $\ell_i=\ell(a_i)$。对不同点 $i,j$ 有
$$
   \operatorname{Cov}_\lambda(\mathbf1_E,-\ell_i\ell_j^2)
       \le C\sum_{l=i,j}\operatorname{Cov}_\lambda(\mathbf1_E,-\ell_l^3).
                                                                    \tag{6}
$$
确实给定 $a_i,a_j$ 后 $\mathbf1_E$ 的均值 $F$ 递增，两点边缘 $\mu$ 满足格条件，且与 $\rho_v\otimes\rho_v=\pi$ 密度在固定正数之间。由层分解只需考虑 $F=\mathbf1_A$ 为两变量递增事件。

首先，$\mu$ 与单坐标的协方差
$\operatorname{Cov}_\mu(\mathbf1_A,-\ell_l^3)$
至少是 $\pi$ 相应协方差的固定正倍。给定另一坐标，保留条件协方差，用两份条件样本的有序差乘积及密度下界，再平均另一坐标即可。又
$$
    \pi(A)\pi(A^c)\le C\sum_{l=i,j}
                     \operatorname{Cov}_\pi(\mathbf1_A,-\ell_l^3).
$$
这是乘积测度的方差张量化，单变量阈值的上下段条件均值差有统一正下界。

最后左边的 $\mu$ 协方差至多
$C\pi(A)\pi(\mathbf1_{A^c}\ell_i\ell_j^2)$。
若 $\pi(A)\le1/2$，直接用固定阶矩。否则用 $\ell_i\ell_j^2\le\ell_i^3+\ell_j^3$，并写
$$
 \pi(\mathbf1_{A^c}\ell_l^3)
    = \pi(A^c)\pi(\ell_l^3)
                    +\operatorname{Cov}_\pi(\mathbf1_A,-\ell_l^3).
$$
即得 (6)。

## 条件于大磁化

设 $E=\{m\ge R^{-\epsilon}\}$，它因 Ginibre 递增。若 $\lambda_{s,q}(E)>R^{-B}$，则由 $v$ 方向的单调性及积分，可选 $0\le v\le v_*$ 使
$$
    \sum_i\frac{\operatorname{Cov}_\lambda(\mathbf1_E,-\ell_i^3)}
                      {\lambda(E)}
         =\frac{d}{dv}\log\lambda_{s,q,v}(E)
                          \le (B/v_*)\log R .                       \tag{7}
$$
用 FKG 及随机序耦合，取 $a\sim\lambda$、$b\sim\lambda(\cdot\mid E)$，逐点有 $a_i\le b_i$。在这两张半径图上用相同的 $z,h$ 构造活动平面参数。记 $d_i=\ell(a_i)-\ell(b_i)$。因
$$
   1-\sqrt{a_i/b_i}\le d_i,\qquad
   1-\sqrt{a_i a_j/(b_i b_j)}\le d_i+d_j ,
$$
[磁化水平带](band.md#结论)的代价 $S_*$ 至多为
$$
       C\sum_i d_i\ell(a_i)^2+
             C\sum_{i,j\colon i\sim j}d_i\ell(a_j)^2 .              \tag{8}
$$
场边所用的是相对场强的对数，不含 $|\log h_i|$。第一项中每项至多为 $\ell(a_i)^3-\ell(b_i)^3$，第二项中每项至多为
$\ell(a_i)\ell(a_j)^2-\ell(b_i)\ell(b_j)^2$。故 (6)、(7) 给
$\mathbb E S_*\le C(B/v_*)\log R$。

另一方面，$\lambda(m)\le C\lambda(g)\le C/R$，第一步用 FKG 和 $\lambda(\sqrt{a_o})\ge c$，第二步用 (5)。所以充分大的 $R$ 下有正概率同时满足
$$
         m(a)\le R^{-1/2},\qquad S_*\le C'\log R .
$$
常数都与 $\epsilon$ 无关。由[水平带 (1)](band.md#结论)，必有 $m(b)\le R^{-c/2}$，其中 $c>0$ 只依赖 $C'$ 及参数界。先取 $\epsilon<c/2$ 就与 $b\in E$ 矛盾。这证明了 (1)。有零场坐标时，可以对全图加任意小的常数正场，把平均上界暂放宽一倍，再按单调连续性取回原场，调整 $\epsilon$ 及 $R_0$ 即可。
