# 在双角展开中固定场腿总数

研究推导，待复核。有限零场圆周图，单位角 $\omega_i$，固定 $0\le c_i\le1$，$z_i=\sqrt{c_i}\omega_i$，角耦合 $J_e\ge0$ 一致有界。取非负窗 $w$，记
$$
 V=\langle |z_w|^2\rangle,\quad U_i(k)=\langle z_i^k\bar z_w^k\rangle,\quad
 B_{ij}(k)=\langle z_i^k z_j^k\bar z_w^{2k}\rangle
                        \langle z_i^k\bar z_j^k\rangle .
$$
$k\ge1$ 为固定整数。给定键集 $E$，写 $e_f=\cos(\theta_x-\theta_y)$，$f=xy$，
$$
 K=1+\|\operatorname{Cov}((e_f)_{f\in E})\|_{\rm op},\quad
                 D_f=J_f\partial_{J_f}.
$$
这里固定 $c$ 与窗，只改角耦合。对任意 $q>1$、实系数表 $v$ 都有
$$
 \boxed{\quad
    \sum_{f\in E}\left|\sum_i v_i D_f U_i(k)^2\right|^2
      \ \le\ C_{k,q}\,K^{1-1/q}(1+|E|)^{1/q} V^k\,
                             \sum_{i,j}v_i v_j B_{ij}(k).
       \quad}                                                       \tag{1}
$$
$B(k)$ 半正定。可另取点集 $S$ 作平方半径的同时变化，要求 $S$ 处所有关联键均在 $E$ 内且角耦合随平方半径按 $J_{xy}=\beta_{xy}\sqrt{c_xc_y}$ 变化。更准确地说，若度有界，左边换成对 $l\in S$ 求和，$D_f$ 换成 $c_l\partial_{c_l}$，则 (1) 在常数调整并按下文 (4) 增补对角项后仍成立，窗和插入物中的半径都随之改变。$S$ 不需与读数的位置分开。

## 有限系数的 Gram 式

沿用[双角矩阵的展开](fisher.md#角响应的矩阵比较)，在两份中各加 $2t\operatorname{Re}z_w$，角为 $\alpha+\delta,\alpha-\delta$。取配分平方中 $t^{2k}$ 的系数，并除以零场配分平方。由两份角各自的转动不变性，总质量为
$$
   D=\sum_{r=0}^k
      \frac{\langle |z_w|^{2r}\rangle
                         \langle |z_w|^{2(k-r)}\rangle}{(r!(k-r)!)^2}
                                    \asymp_k V^k .
$$
下界用 Jensen，上界由[平衡两荷源](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)取同窗的 Lee–Yang 乘积，给出 $\langle |z_w|^{2r}\rangle\le r!V^r$。$V=0$ 时结论直接成立。记该未归一正测度为 $\mu$，以 $m_f$ 记普通角键的总次数，另有总数恰为 $2k$ 的场腿。

在同一份次数表上用双角展开中的 $T_i=c_i^k B_m(2k\delta_i)/B_m(0)$，此处 $\delta_i$ 为点质量，$B_m$ 为单层余弦幂积分。则有
$$
   \mu(T_i)=\frac{U_i(k)^2}{(k!)^2},\qquad
   \mu(T_iT_j)=\frac{B_{ij}(k)}{(2k)!}.                               \tag{2}
$$
第一式在 $\alpha$ 层增加 $2k$ 荷，回到原角后两份各在 $i$ 增加 $k$，所以各取 $k$ 枚异号场腿。第二式在 $\delta$ 层再在 $j$ 增加 $2k$ 荷，原角第一份需全部 $2k$ 枚异号腿，第二份已经平衡。奇度表仍为零，欧拉定向保证偶度表分母为正。这证明 (2)，不需在小正场取导数极限。

## 次数表的二次型

记 $n_f=m_f-2J_f\langle e_f\rangle$，减去的是真空均值。对任意 $E$ 上单位实向量 $h$ 有
$$
       \mu((h\cdot n)^2)
                  \le C_{k,q}\,V^k K^{1-1/q}(1+|E|)^{1/q}.         \tag{3}
$$
在分子中给键强乘 $\exp(sh_f)$，另乘以按 $n$ 平移的确定指数，再在 $s=0$ 求两次导数。将两份场腿按 $2r,2(k-r)$ 分配，恰为两个独立零场圆周上按
$|z_w|^{2r}|z'_w|^{2(k-r)}/(r!(k-r)!)^2$ 加权后读出
$$
    \left[\sum_{f\in E} h_f J_f(e_f+e'_f-2\langle e_f\rangle)\right]^2
           +\sum_{f\in E} h_f^2 J_f(e_f+e'_f).
$$
后一项有界。前一项无权均值至多 $C K$，上确界至多 $C|E|$，窗权的 $L^q$ 范数至多 $C_{k,q}V^k$。故由 Hölder 得 (3)。

因 $D_f\mu(T_i)=\mu(T_i n_f)$，在 (2) 中对 $\sum v_i T_i$ 及 $h\cdot n$ 使用 Cauchy 即得 (1)。对平方半径方向，关联键贡献的系数为 $(h_x+h_y)/2$，场腿的贡献按表固定为至多 $k\|h\|_\infty$，均满足同一界。还要计入 $T_i$ 自带的 $c_i^k$，对应向量各项 $k v_i\mu(T_i)$。其二范数平方至多
$k^2D\sum_i v_i^2\mu(T_i^2)$，对有号 $v$ 还须与完整二次型比较。由于
$T_i$ 的显式半径也随插入物变化，这一项宜单独保留，故半径版本的右侧用
$$
            v^\mathsf T B(k)v+\sum_i v_i^2 B_{ii}(k)                \tag{4}
$$
代替最后一项。对非负 $v$ 或单点测试可直接吸收到常数中。

## 真桥上的相对导数

在[桥迹的角图热响应](tube.md#走桥前后任意削弱表)的条件下，特别 $N\ge3,\ p<6/5$，除去该页的任意负幂联合质量，任给 $\epsilon>0$，同时对 $0\le c\le a$、所有非负窗 $w$ 和所有 $i$ 有
$$
 \boxed{\quad
    \sum_{l\in S}|c_l\partial_{c_l}\log U_i(k)|^2
      +\sum_{f\in E}|D_f\log U_i(k)|^2
           \le R^\epsilon\,\frac{c_i^k V^k U_i(2k)}{U_i(k)^4}
       \qquad (U_i(k)>0).
       \quad}                                                       \tag{5}
$$
这里 $S$ 是已读迹的固定宽度邻域，$E$ 为关联键集。只需用 (1)、(4) 及 $B_{ii}=c_i^k U_i(2k)$，先取充分大而固定的 $q$。例如当 $V\le R^{o(1)}$ 且 $H_i=U_i(2)\le R^{o(1)}U_i(1)^4$，整个已读迹上 $\log L_i$ 的导数平方和至多 $R^{o(1)}$，不损失 $L_i$ 的负幂。若沿全条插值路线保留这个条件，积分费用至多为对数半径改变量的二范数长度乘 $R^{o(1)}$。此处没有给出沿路线一直保留条件的保证，亦未将对数导数读成对平方半径的普通导数。
