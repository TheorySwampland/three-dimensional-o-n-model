# 平移较远的自由端与八分体内的两点函数

三维最近邻铁磁 XY，所有边都取 $\beta=\beta_\chi$，零场，有限图用自由边界。写 $G_D(x,y)=\langle s_x\cdot s_y\rangle_D$。令 $Q_r=[-r,r]^3\cap\mathbb Z^3$，取充分大的固定整数 $C_0$，置

$$
 Y_r=\sum_{y\in Q_r,\ y_1=0}G_{Q_{C_0r}}(0,y),\qquad
 P_r=\max_{|z|_\infty\ge r}G_\infty(0,z).
$$

$G_\infty$ 是全格自由极限。以下各常数均与整数 $r\ge1$ 无关。记 $D_r=[0,8r]^3\cap\mathbb Z^3$，$O=\mathbb Z_{\ge0}^3$。对 $x,y\in[0,r]^3\cap\mathbb Z^3$，

$$
 \boxed{\quad
 0\le G_{D_{2r}}(x,y)-G_{D_r}(x,y)
 \le C\sqrt r\min\{Y_r/r^2,P_r\}.
 \quad}                                                            \tag{1}
$$

因而八分体自由极限满足

$$
 0\le G_O(x,y)-G_{D_r}(x,y)
 \le C\sum_{j\ge0}\min\{Y_{2^jr}/(2^jr)^{3/2},\sqrt{2^jr}\,P_{2^jr}\}
 \le C r^{-1/2}.                                                    \tag{2}
$$

单次推远三个面时，(1) 中 $Y_r/r^{3/2}$ 与[软截断](transfer.md)里的 $Y_r^2/r^2$ 相差因子 $\sqrt r/Y_r$。两种结论的几何和用途各异。这里始终保留三张最近的面。若只推一张较远的面，还可保留实际横截面积和两个自由端的配分损失，见 (5)。

## 一张面的一步变化

固定任一有限矩形横截面 $B$，侧面自由，$M=|B|$，轴向取 $[0,l]$。用[原时间步的转移](../lee/spectrum.md) $K$，层内指数 $U$ 在两个端点各计一半。写 $b=e^{U/2}$，$\lambda=\|K\|$，$P=K/\lambda$，$\psi$ 为正单位首向量，并记

$$
 Z_l=\langle b,P^l b\rangle,\qquad
 q_l=\log(Z_l/\langle b,\psi\rangle^2),\qquad
 u_n=P^n b/\sqrt{Z_{2n}}.
$$

$Z_l$ 已除去 $\lambda^l$，两个端面都是普通积分层。由正谱矩和[自由端对数配分估计及其无对数版本](../ising-ii/center.md)，$q_l$ 非负、不增、凸，并有 $q_l\le CM/l$。该输入只用固定温度。亦可由[有限延伸的交比](../walsh/finite/route/free.md)保留 $q_l\le CM s_l$，其中 $s_l$ 是[固定两端曲率的单位面积极限](slab.md)。

取 $n\ge2$，插入 $F=\cos(\theta_x-\theta_y)$，两点轴坐标均在 $[0,n-1]$。将 $P^n b$ 的左半柱积分插入 $F$，再除以 $\sqrt{Z_{2n}}$，所得层函数记 $f_n$。令 $g_l=G_{[0,l]\times B}(x,y)$。对中面 $t=n$ 的反射记作 $\vartheta$，拼接给出

$$
 \langle f_n,u_n\rangle=g_{2n},\quad
 \langle f_n,u_{n+1}\rangle=g_{2n+1}\langle u_n,u_{n+1}\rangle,\quad
 \|f_n-g_{2n}u_n\|^2=\langle F\,\vartheta F\rangle_{[0,2n]\times B}-g_{2n}^2 .
$$

设 $p_n$ 是该长 $2n$ 柱中 $\{x,y\}$ 到 $\{\vartheta x,\vartheta y\}$ 的四个点积的最大值。由[复四点 Wick 界](../loop/overlap.md)，右末式至多 $p_n^2$。确实把两个余弦分别展开为两个相反取向，四项各有一种内配对贡献 $g_{2n}^2$，其余都是两个跨面二点的积。这个相减使代价只含跨面的读数。

写 $d_n=q_{2n}+q_{2n+2}-2q_{2n+1}$，则 $\langle u_n,u_{n+1}\rangle=e^{-d_n/2}$。对 $u_{n+1}$ 在 $u_n$ 方向的正交余项用 Cauchy–Schwarz，再用增边得到

$$
 0\le g_{2n+1}-g_{2n}
 \le p_n\sqrt{e^{d_n}-1}.                                           \tag{3}
$$

## 加倍区间

设 $M\le C_1 n_0^2$，$n_0\ge 2$，$x,y$ 的轴坐标在 $[0,n_0/2]$，$C_1$ 为固定常数。用 $t\ge n_0$，凸性给出

$$
 \sum_{n\ge t} d_n
 \le q_{2t}-q_{2t+1}
 \le q_t/t\le CM/t^2\le C C_1.                                     \tag{4}
$$

第一步在二阶差分和中补上所缺的奇数起点，第二步比较 $[t,2t]$ 的平均斜率。因此 (3) 中的平方根至多为 $C\sqrt{d_n}$，常数允许依赖 $C_1$。

为包含另一步 $g_{2n+2}-g_{2n+1}$，也可直接把上述论证中的 $u_{n+1}$ 换为 $u_{n+2}$，一次走两步。此时 $d_n$ 换成 $d'_n=q_{2n}+q_{2n+4}-2q_{2n+2}$，相应的和至多 $q_{2t}-q_{2t+2}\le 2q_t/t$。对 $n_0\le n<2n_0$ 求和并对 $\sqrt{d'_n}$ 用 Cauchy–Schwarz，即得

$$
 \boxed{\quad
 0\le g_{4n_0}-g_{2n_0}
 \le C\Big(\max_{n_0\le n<2n_0}p_n\Big)\sqrt{q_{n_0}}
 \le C\Big(\max_{n_0\le n<2n_0}p_n\Big)\sqrt{M s_{n_0}} .
 \quad}                                                             \tag{5}
$$

还可用 $s_{n_0}\le\beta/n_0$。在同一横截面将右端推至无穷，用增边到全格和 $\beta_\chi$ 的[红外上界](../infrared/scale.md)有 $p_n\le C/n$。分二进区间求和便得

$$
 0\le g_\infty^{B}-g_{2n_0}\le C\sqrt M\,n_0^{-3/2},
$$

这里 $g_\infty^{B}$ 是保留左自由端的半无限柱读数。

## 轮流推三个面

从 $D_r$ 出发，依次把三个正向端从 $8r$ 移至 $16r$。每一步取 $n_0=4r$，另两轴组成的横截面满足 $M\le C_1 n_0^2$。所有反射读数的轴向距离至少 $6r$，故由增边 $p_n\le P_r$。另一方面，按[有限图反射比较](slide.md)，每个反射读数都至多为 $Q_{C_0r}$ 中从零到任意 $\ell^1$ 距离至多 $2r$ 的点积。这里先平移第一点至零，压缩横向坐标再将轴位移反射到所需终点，每一步可增边到含原图及其像的自由图，故只需取足够大的固定 $C_0$。对零层的 $(2r+1)^2$ 个终点平均即有 $p_n\le C Y_r/r^2$。代入 (5) 并相加得 (1)。固定 $r,x,y$，依次令 $D_{2^jr}$ 穷竭 $O$，由 $P_t\le C/t$ 得 (2)。

临界性用于全格点积衰减及最后的可和性。式 (3)–(5) 在有序相仍成立，不能据此把 $P_t$ 当成 $O(t^{-1})$。要比较全格与居中自由盒，还须控制移开最近的面时的变化。若插入落在中面附近，镜像距离可以为零，(3) 中的 $p_n$ 失去上述小因子。故此处没有据 (2) 改动[全尺度能隙指数](scale.md)，也没有得到刚度上界。
