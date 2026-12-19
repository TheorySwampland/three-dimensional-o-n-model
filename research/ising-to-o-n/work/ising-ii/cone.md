# 三、四分量的端角最大值原理

在任意有限无自环铁磁图上取单位球面 $O(N)$ 自旋，$N=3,4$，边强 $J_{xy}\ge0$。令 $X,Y$ 为两个正交分量。实向量 $h,t$ 表示外场项 $\sum_i(h_i X_i+t_i Y_i)$，配分函数为 $Z(h,t)$。特别记 $m_i^Y(h,t)=\langle Y_i\rangle_{h,t}$。本页把 [XY 端角比较](../embedding/cone.md)的全部最大值原理推广到这两个维数。

## 场的比较

取任意 $h,H\ge0$，令 $R_H(h,t)=Z(h+H,t)/Z(h,t)$。则
$$
 \begin{aligned}
 0\le m_i^Y(h+H,t)&\le m_i^Y(h,t) &&(t\ge0),\\
 R_H(h',t')&\ge R_H(h,t) &&(h'\ge h\ge0,\quad0\le t'\le t),\\
 R_H(h,t)&\ge R_H(h,|t|) &&(t\text{ 可逐点变号}).
 \end{aligned}                                                       \tag{1}
$$
特别地 $t\ge0$ 时增加 $H$ 只会增大 $X$ 磁化，减小 $Y$ 磁化。

**分块。** 写
$$
 s_i=(\sqrt{1-r_i}\,\xi_i,\sqrt{r_i}\,\eta_i),\qquad
 \xi_i\in S^{N-3},\quad\eta_i\in S^1,\qquad
 X_i=\sqrt{1-r_i}\,\xi_i^1,\quad Y_i=\sqrt{r_i}\,\eta_i^1.
$$
此处 $X,Y$ 必须分到不同块。先验的 $r_i$ 独立服从 $\mathrm{Beta}(1,(N-2)/2)$，两个方向独立。记 $a_i=\sqrt{1-r_i}$，$b_i=\sqrt{r_i}$。给定振幅后有两个独立的方向模型。第一块为 Ising 或 XY，耦合 $J_{ij}a_i a_j$，场 $h_i a_i$，记配分函数为 $Z_X(a;h)$。第二块为 XY，耦合 $J_{ij}b_i b_j$，场 $t_i b_i$，记为 $Z_Y(b;t)$。振幅律 $\nu_{h,t}$ 相对于先验的密度正比于
$$
 Z_X(a;h)Z_Y(b;t).
$$

**非负场。** 当 $h,t\ge0$，两块对数配分函数关于各自耦合和场的一阶、二阶偏导数均非负。第一块只有一个轴时是 Griffiths 不等式，两个轴时把同向的场接到共同标签，使用 XY 余弦谐波的 Ginibre 不等式。故关于不同 $r_i$ 的交叉二阶偏导数非负，第一块的两次负号抵消，第二块直接非负。边耦合本身关于两端振幅变量的混合二阶导数也非负。由开立方体内的积分及连续性得格条件，故 $\nu_{h,t}$ 满足 FKG。参见[两方向块的振幅分解](../os/vector/cluster.md#振幅单调差与正链权)。

进一步，增加 $h$ 时密度比随 $r$ 递减，因为对场的对数导数 $a_i\langle\xi_i^1\rangle_{a;h}$ 随 $a$ 递增。增加 $t$ 时相应密度比递增。故按 FKG 有
$$
 \nu_{h+H,t}\preceq\nu_{h,t},\qquad
 \nu_{h,t'}\preceq\nu_{h,t}\quad(0\le t'\le t).
$$
条件磁化 $b_i\langle\eta_i^1\rangle_{b;t}$ 随 $r$ 递增，与 $h$ 无直接关系。平均即证 (1) 第一行。条件磁化 $a_i\langle\xi_i^1\rangle_{a;h}$ 随 $h$ 递增，随 $r$ 递减，故 $m_i^X$ 也随 $h$ 递增。两项分别用于 $\partial_{t_i}\log R_H$ 与 $\partial_{h_i}\log R_H$，得第二行。

**任意符号。** 只在正场振幅律下取平均，置
$$
 U_t(r)=\frac{Z_Y(b;t)}{Z_Y(b;|t|)}.
$$
它随 $r$ 逐项递减。确实，第二块的有符号场可以用非负标签场 $|t_i|b_i$ 实现，负号处将标签角固定偏移 $\pi$。随着 $r$ 增加，内边和标签边的强度同时不减，偏移固定，由 [XY 任意相位 Rayleigh 单调性](../lee/phase/rayleigh.md)知 $-\log U_t$ 不减。于是
$$
 \frac{R_H(h,t)}{R_H(h,|t|)}
 =\frac{\mathbb E_{\nu_{h+H,|t|}}U_t}
        {\mathbb E_{\nu_{h,|t|}}U_t}\ge1 ,
$$
给出 (1) 末行。整个证明还允许两个方向块使用不同的非负耦合，无须对有符号振幅律断言 FKG。

## 端点分别转动

回到各向同性模型。给端点组 $A$ 的各点指定 $XY$ 平面内的角 $\theta_i$。另一组不交端点 $B$ 在 $P$ 下固定角零，在 $F$ 下自由积分。允许额外非负 $X$ 场。也可把 $A,B$ 作为场腿的角标签，$F$ 时直接撤去 $B$ 的腿。定义
$$
 F_B(\theta)=\log\frac{Z_P(0)Z_F(\theta)}
                         {Z_F(0)Z_P(\theta)}.
$$
若 $|\theta_i|\le\varepsilon_i\le\pi/2$，则
$$
 \boxed{\quad 0\le F_B(\theta)\le F_B(\varepsilon).\quad}               \tag{2}
$$
对于固定物理端点，先从积分图删去 $A$，其向其余各点施加
$$
 h_j(\theta)=h_j^0+\sum_{i\in A}J_{ij}\cos\theta_i,\qquad
 t_j(\theta)=\sum_{i\in A}J_{ij}\sin\theta_i .
$$
只涉及 $A$ 的因子在 $P/F$ 比中相消。给 $B$ 加强度 $H$ 的场，暂时保留这些点的积分。因为
$h(\theta)\ge h(\varepsilon)\ge0$ 且 $|t(\theta)|\le t(\varepsilon)$，用 (1) 给出所需的上界。取场趋于无穷时，先除去每个受场点单独的场归一化因子，参考测度集中到正向，故比较成立。场腿版本只需直接使用 (1)。下界来自[源场 Rayleigh 比较](vector.md#对源强的-rayleigh-比较)，其中将旋转局限于 $XY$ 平面，增加零角 $B$ 场，再按需取锁定极限。这里使用的是将 $X,Y$ 放到同一个 XY 块的另一种分解。

没有额外场时，对共同角 $\varepsilon$，$Z_F$ 保持不变。若 $T$ 为全对齐时两端相对转角曲率，则由[实角二次夹逼](vector.md#对源强的-rayleigh-比较)得
$$
 F_B(\theta)\le\tfrac12 T\|\theta\|_\infty^2\qquad
 (\|\theta\|_\infty\le\pi/2).
$$
若存在额外零角场，可将其视为 $A$ 中的额外零角标签，同时在 $T$ 中计入。这里控制的是全部端点的共同角，逐点加权的力矩比较还需要额外论证。
