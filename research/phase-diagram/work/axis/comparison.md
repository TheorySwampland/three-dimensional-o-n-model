# 纵横响应的逐键比较

研究推导，待复核。这里把[单向增键定理](../disorder/axis.md)扩展到横向同时变化的一部分方向。比较也量化了各向同性方向的抵消问题。

## 结论

固定 $N=2,3$。有限简单图的度至多 $D$，单点律为单位球面均匀概率。写 $s_i=(X_i,V_i)$，取指数

$$
 \sum_{e=ij}(J_e X_i X_j+K_e V_i\cdot V_j)
       +\sum_i(u_i X_i^2+h_iX_i).
$$

假定 $0<l\le K_e\le J_e\le L$，$0\le u_i,h_i\le L$。对任一单项式 $F=\prod_i X_i^{n_i}$，写

$$
 B_i=\partial_{u_i}\langle F\rangle,\qquad
 A_e=\partial_{J_e}\langle F\rangle,\qquad
 T_e=-\partial_{K_e}\langle F\rangle .
$$

则 $B_i\ge0$，并且对每条边 $e=ij$，

$$
 \boxed{\qquad B_i\asymp B_j\asymp A_e\asymp T_e\ge0,
        \qquad T_e\le(N-1)A_e .\qquad}                         \tag{1}
$$

比较常数只依赖于 $D,l,L,N$，允许等式两端同时为零。特别地，远处的横向反响应确实与纵向正响应同阶。在 $N=2$ 的各向同性点，即使 $T_e\le A_e$，也还要研究 $A_e-T_e$ 的大小。

## 标量比较

令 $a_i\in(0,1)$，先验 $\rho$ 为一个球面坐标绝对值的律。记 $A(a)$ 为符号 Ising 配分，耦合 $p_{ij}a_i a_j$，场 $q_i a_i$，其中 $l\le p_{ij}\le L,0\le q_i\le L$。记符号均值为 $m_S(a)=\langle\prod_{i\in S}\sigma_i\rangle_a$。设

$$
 d\lambda\propto A(a)B(a)\prod_i d\rho(a_i)
$$

且 $B$ 正、光滑、对数超模，每个振幅在给定其余振幅时的密度相对 $\rho$ 在统一的 $[c,C]$ 内。由 Griffiths 不等式，$A$ 亦对数超模，$m_S$ 非负递增。因而有 FKG，各个条件律随固定的振幅随机增加。对任一有界递增 $g(a)$，置 $H_e(a)=a_i a_j m_{\{i,j\}}(a)$，则

$$
 \operatorname{Cov}_\lambda(g,H_e)
                \asymp \operatorname{Cov}_\lambda(g,a_i^2).       \tag{2}
$$

两端可只用一个指定的端点。以下给出证明以便随场使用。

先记一项局部事实。把 $z=a_i$ 换为 $s\in[z/2,z]$，符号均值 $m_S$、任一对符号单项式的协方差在两处一致可比，常数与 $S$ 无关。均值分子展开指数后，按各条边和场的次数分为零、正偶数、奇数三类，权为 $1,\cosh w-1,\sinh w$，每类的自旋和非负。协方差乘配分平方，用两独立样本 $\sigma,\tau$ 的单项式差之积的一半表示。写 $r=(\sigma+\tau)/2,t=(\sigma-\tau)/2$，两差分别是 $r,t$ 的非负系数多项式，两副指数的和为

$$
 2\sum_{xy}p_{xy}a_xa_y(r_xr_y+t_xt_y)+2\sum_x q_x a_x r_x.
$$

逐项求和时每点恰有一类变量为 $\pm1$、另一类为零。固定这些选择后同样按三类分组，每组非负。只动至多 $2D+1$ 个因子，非零因子之比一致可比，配分之比也有相同性质。这证明局部事实。对 $k\ne i$，$\partial_{a_k}m_S$ 是这些协方差的非负线性组合，系数的变化也至多一倍，故有同一比较。

写 $b=a_j$，固定 $z$ 后其余振幅律为 $\lambda_z$，并令 $w=d\lambda_{z/2}/d\lambda_z$。有 $c\le w\le C$，因为 $z$ 的条件密度及边缘密度均与 $\rho$ 可比。对每个 $k\ne i$，

$$
 \begin{aligned}
 -\partial_{a_k}\log w
 &\ge\int_{z/2}^z\partial_{a_k}\partial_s\log A\,ds\\
 &\ge p_{ij}\int_{z/2}^z \partial_{a_k}\big[b\,m_{\{i,j\}}(s,\cdot)\big]ds
 \ge c\,\partial_{a_k}H_e(z,\cdot).
 \end{aligned}                                                     \tag{3}
$$

中间只取 $\partial_s\log A$ 中的一条边，其余项的偏导非负。末步含 $k=j$ 时对显式因子 $b$ 的求导。因此 $C(1-w)-H_e(z,\cdot)$ 递增。置 $G(z)=\lambda_z g(z,\cdot)$，由条件 FKG 及 $g$ 对 $z$ 的单调性，

$$
 \operatorname{Cov}_{\lambda_z}(g,H_e)
 \le C\big[\lambda_z g(z,\cdot)-\lambda_{z/2}g(z,\cdot)\big]
 \le C[G(z)-G(z/2)].
$$

对 $z$ 积分后右边至多为 $C'\operatorname{Cov}(G(z),z^2)$。事实上 $G$ 递增，只需对阈值读数 $\mathbf1_{z>s}$ 验证，此时用

$$
 \Pr(s<z\le 2s)\le C\Pr(z\le s)\Pr(z>s),\qquad
 \mathbb E[z^2\mid z>s]-\mathbb E[z^2\mid z\le s]\ge c.
$$

第一式在 $s\le1/4$ 用零点附近密度界，其余用 $\Pr(z\le s)\ge c$。第二式在 $s\le1/2$ 看 $z\ge3/4$，其余看 $z\le1/4$。相同阈值分解给出 $\operatorname{Cov}(G(z),\lambda_z H_e)\le C\operatorname{Cov}(G(z),z^2)$，因第二个读数在 $[0,1]$。这就得到 (2) 的上界。

下界用 $m_{\{i,j\}}\ge\tanh(p_{ij}zb)\ge c zb$。固定其余变量，把 $z$ 升到 $z'>z$ 后 $H_e$ 至少增加 $c(z'-z)z'b^2$。条件律随 $z$ 随机增加且 $\lambda_z b^2\ge c$，所以 $\lambda_z H_e-c' z^2$ 递增。保留条件均值的协方差即得下界。

还需要同一标量模型带符号的版本。取 $F=\prod_i(a_i\sigma_i)^{n_i}$，$g=\mathbb E[F\mid a]=\prod_i a_i^{n_i}m_S(a)$，其中 $S$ 是奇次点集。$g$ 非负递增。$\operatorname{Cov}(F,a_i\sigma_i a_j\sigma_j)$ 分为 (2) 左边和一个非负的条件协方差平均。后者也至多为 $C\operatorname{Cov}(g,a_i^2)$。确实，固定其余振幅，沿 $[z/2,z]$ 对 $m_S$ 求导，只用 $ij$ 边，再用局部事实得到

$$
 g(z,\cdot)-g(z/2,\cdot)
 \ge c\Big(\prod_k a_k^{n_k}\Big)zb\,
       \operatorname{Cov}_a\Big(\prod_{k\in S}\sigma_k,\sigma_i\sigma_j\Big).
$$

这里显式幂因子取原值，因为 $m_S\ge0$。对其余振幅用随机序，左边的 $\lambda_z$ 平均至多为 $G(z)-G(z/2)$。再用刚才的阈值分解即可。

## 两次投影

第一次取 $a_i=|X_i|$，符号 Ising 部分为 $(J,h)$。$B$ 是 $\prod_i e^{u_i a_i^2}$ 乘横向配分，横向半径 $R_i=\sqrt{1-a_i^2}$。$N=2$ 用 Ising 的 Griffiths 不等式，$N=3$ 用圆周的 Ginibre 不等式，得到横向配分关于 $R$ 的混合对数偏导非负。所有坐标同时反向仍然对数超模。单点条件密度界由有界度和局部指数有界得到。带符号版 (2) 给出 $B_i\ge0$ 和 $A_e\asymp B_i\asymp B_j$。

第二次取 $a_i=|Y_i|$，$Y$ 是 $V$ 中任一坐标。符号 Ising 部分为 $(K,0)$，给定 $a$ 后与剩下的自旋独立。当 $N=3$ 时，补空间是半径 $R_i$ 的圆，写 $X_i=R_i\cos\theta_i$。其指数为

$$
 \begin{aligned}
 &\sum_{ij} R_i R_j\left[
 \frac{J_{ij}+K_{ij}}{2}\cos(\theta_i-\theta_j)
 +\frac{J_{ij}-K_{ij}}{2}\cos(\theta_i+\theta_j)\right]\\
 &\quad+\sum_i\left[\frac{u_iR_i^2}2(1+\cos 2\theta_i)
                          +h_iR_i\cos\theta_i\right].
 \end{aligned}
$$

所有余弦系数非负。圆周 Ginibre 不等式适用于任意整数频率的余弦。可直接把两副角写成 $\theta=\alpha+\gamma,\theta'=\alpha-\gamma$，独立 Haar 仍变为独立 Haar，余弦和变为两个余弦之积的两倍，余弦差变为两个正弦之积的负两倍。展开指数后协方差分子为平方和。均值的非负性由 Fourier 展开得到。$F$ 除显式 $R$ 因子外为非负系数余弦和。因此 $B$ 对数超模，且 $g=\mathbb E[F\mid a]$ 关于 $R$ 递增，关于 $a$ 递减。$N=2$ 时补空间为 Ising，结论相同。

由条件独立及 (2) 应用于 $-g$，

$$
 -\operatorname{Cov}(F,Y_iY_j)
        \asymp-\operatorname{Cov}(F,Y_i^2)=B_i/(N-1).
$$

等式用横向对称性及球面约束。对横向坐标求和得 $T_e\asymp B_i$。最后 $N=3$ 时记补空间的另一坐标为 $Z$。在给定 $a$ 的圆上，$X_iX_j+Z_iZ_j=R_iR_j\cos(\theta_i-\theta_j)$ 与 $F$ 协方差非负。两者的条件均值均随 $a$ 递减，去条件后仍非负。$N=2$ 直接对全圆作此比较。由此得到 $A_e-T_e/(N-1)\ge0$，证毕。

## 斜向有序

回到 $\mathbb Z^3$ 的齐次参数，$m_X$ 为平移不变 Gibbs 态的最大纵向均值。若 $\beta\in\mathcal D_N$，$0<t\le1$，则

$$
 \begin{aligned}
 m_X(\beta+t,\beta+\kappa t,0)&\ge c[1-(N-1)\kappa]t
                  &&(0\le\kappa<1/(N-1)),\\
 m_X(\beta,\beta-t,0)&\ge c t
                  &&(t\le\beta/2).
 \end{aligned}                                                       \tag{4}
$$

常数在 $\beta$ 的正紧区间上一致。对任意有限周期盒及 $0\le h\le1$，将 (1) 用于 $F=X_0$。第一条路径的方向导数至少为 $c[1-(N-1)\kappa]\partial_u\langle F\rangle$，第二条至少为 $c\partial_u\langle F\rangle$。从纯单点易轴量等于相应下界系数乘 $t$ 的模型出发，沿各自路径走 $t$ 并线性降 $u$ 到零，磁化均不减。取小到使初始 $u\le1$ 的常数即可。对 $h$ 积分后取体积极限，再取 $h\downarrow0$ 的压强右导数。该导数等于 $m_X$，因为任一平移不变 Gibbs 态对盒内加场的 Jensen 下界损失至多表面积阶，反向由周期正场的割线及 Gibbs 聚点得到。最后用[单向增键定理](../disorder/axis.md)即得 (4)。

$N=2$ 时任一固定 $\kappa<1$ 均可，常数前的 $1-\kappa$ 在逼近对角线时消失。$N=3$ 时这里仅覆盖到斜率 $1/2$ 以下。两种情形均未得到原问题所需的对角线严格增益。
