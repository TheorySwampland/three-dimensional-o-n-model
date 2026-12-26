# 二荷实场下的局部比较与低频替换

**有限图定理，研究推导待复核。** 取单位圆铁磁 XY，记 $z_x=e^{\mathrm i\theta_x}$、$Z_x=\cos2\theta_x$。作用可另含 $\sum_i h_i \cos\theta_i+\sum_i t_i Z_i$，$h_i\ge0$，$t_i$ 任意实数。设 $U$ 是含 $x$ 的连通局部点集，大小和度数有固定上界，存在一棵各边强有正下界的内部生成树。$U$ 各点的 $|t_i|$、$h_i$、相接总键强有固定上界。令 $F$ 只读 $U$，实且模至多一，对 $U$ 同时反号不变。对
$$
        H=\sum_{i,j} w_{ij}\cos(\theta_i+\theta_j),
                    \qquad w_{ij}\ge0 ,
$$
容许 $i=j$。有
$$
       \boxed{\qquad
             |\operatorname{Cov}(F,H)|
                          \le C\operatorname{Cov}(Z_x,H).
              \qquad}                                               \tag{1}
$$
右侧自动非负。常数只依赖上述局部范围和强度界。

事实上按[正背景下的两层移位](positive.md#两层局部移位)，记 $\theta=\alpha+\delta,\theta'=\alpha-\delta$。新增的二荷场在两层作用中是 $2\sum_i t_i\cos(2\alpha_i)\cos(2\delta_i)$，给定两层的正余弦绝对值后与符号无关。给定符号次数表时，$H$ 所用的半差为
$$
         \frac{H(\theta')-H(\theta)}2
           =\sum_{i,j}w_{ij}
                 \sin(\alpha_i+\alpha_j)\sin(\delta_i+\delta_j).
$$
将每个正弦按和角公式展开，符号单项式的系数都非负。每项只有四个绝对值因子，所以 $U$ 内的幅度限制只付固定倍数。将 $F$ 的半差次数表移到 $x$，保留 $H$ 每一项，就得到 (1)。反射奇部仍由共同角反射消去。

## 允许模大而条件平均小

现在先不加一荷场，二荷场取 $t\mathbf1_D$，$0\le t\le1$，期望记为 $E_t$。$x\in D$。令 $R_x$ 是固定范围、实、有界、同时反号偶的局部函数。假设有一只固定范围的内区 $I$，使
$$
         r_t=E_t[R_x\mid s_{I^c}],\qquad
             \|r_t\|_\infty+\|\partial_t r_t\|_\infty\le\delta .     \tag{2}
$$
要求 $r_t$ 所读点与 $x$ 一起可放在符合 (1) 条件的同一局部点集中。则
$$
            |(E_t-E_0)R_x|\le C\delta\, E_t Z_x .                  \tag{3}
$$
确实 $r_t$ 是同时反号偶的，故按 (1) 有
$$
   \left|\frac d{dt} E_t r_t\right|
                \le \delta+C\delta\frac d{dt} E_t Z_x .
$$
对 $t$ 积分，$E_0 Z_x=0$。又 $E_t Z_x\ge c t$，因为对整荷余弦用 Ginibre 可撤去所有相互作用及其它场，只留 $t Z_x$。这给 (3)。若 $H$ 的支撑不碰 $I$，由 (1) 还有
$$
             |\operatorname{Cov}_t(R_x,H)|
                         \le C\delta\operatorname{Cov}_t(Z_x,H).   \tag{4}
$$
条件 (2) 在 $I$ 取空、$R_x$ 一致模小的情形也适用。

以下给两种可用于 (2) 的具体估计。内部键强及外来总作用在所用固定范围内均一致有界。

* 若 $I$ 包住 $R_x$ 的全部支撑，$R_x$ 对支撑上独立 Haar 的一阶绝对矩至多 $\eta$，则可取 $\delta=C\eta$。因为条件角密度一致有界，求导只多出固定范围内的有界中心化二荷和。
* 若 $I=\{x\}$，$R_x=A(s_{x^c})g(\theta_x)\cos(k\theta_x)$，$A$ 是固定范围的模一读数，$g$ 有固定的一阶连续导数界及模界，$k$ 为正整数，则可取 $\delta=C/k$。对唯一的角变量分部积分一次即可，给定其它角的单点密度及其 $t$ 导数都有一致的一阶角导数界。

这些比较允许在自由盒穷竭后使用，只须 $t$ 场及测试支撑有限。对局部作用是三角多项式的情形，有限图的每项矩直接按整荷 Ginibre 收敛。
