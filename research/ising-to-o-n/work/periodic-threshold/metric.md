# 同时改动实场和铁磁边的两图比较

## 两端横向核

取 $N\ge3$。在同一有限点集上比较两个各向同性单位球面模型
$$
 \exp\left(\sum_{i<j}J_{ij}^{(q)}s_i\cdot s_j+
                 \sum_i H_i^{(q)}\cdot s_i\right),\qquad q=1,2 ,
$$
允许补孤立点。要求 $J_{ij}^{(q)}\ge0$，两组实场在同一个子空间 $E$ 内，$\dim E\le\max(1,N-3)$。记
$$
 m_a^{(q)}=\langle s_a\rangle_q,\qquad K_{ai}^{(q)}=\langle Z_a Z_i\rangle_q,
 \qquad Z_i=Z\cdot s_i
$$
其中 $Z$ 是垂直于 $E$ 的单位向量。记 $\Delta H,\Delta J$ 为第二组减第一组。则有
$$
 \boxed{\begin{aligned}
 |m_a^{(2)}-m_a^{(1)}|
 &\le \sum_i |\Delta H_i|
                \sqrt{K_{ai}^{(1)}K_{ai}^{(2)}}\\
 &\quad+C_N\sum_{i<j}|\Delta J_{ij}|
       \sqrt{(K_{ai}^{(1)}+K_{aj}^{(1)})(K_{ai}^{(2)}+K_{aj}^{(2)})}.
 \end{aligned}}                                                       \tag{1}
$$
不需约束场的符号，也不需限制改动的数量和大小。场项常数与[只改场的半圆插值](../ising-ii/semicircle.md#两个不同背景的点态比较)相同。以下为证明和若干推论。

## 双曲路径

另取单位向量 $e\perp(E+\mathbb R Z)$。允许路径中的场为 $L_i=X_i+y_i e$，其中 $X_i\in E$，$y_i\ge0$。记途中的根均值为 $M_a$，$Y_a=e\cdot M_a$，$K_{ai}$ 为同一 $Z$ 轴的横向核。在 $e,Z$ 平面旋转给
$$
 Y_a=\sum_i K_{ai} y_i,\qquad K_{ai}\ge0 .
$$
任意可微的场和铁磁边曲线满足
$$
 |\dot M_a|\le \sum_i K_{ai}|\dot L_i|
       +B_N\sum_{i<j}(K_{ai}+K_{aj})|\dot J_{ij}| .                   \tag{2}
$$
确实，场的微分是自旋协方差，边的微分是 $\operatorname{Cov}(s_a,s_i\cdot s_j)$。当 $N\ge4$，第一项用[算子范数支配](../ising-ii/lorentz.md#共同余维二时的全矩阵上界)，第二项将点积拆成 $N$ 项，用[任意读数方向的两窗估计](factor.md)取总次数三。当 $N=3$，途中的所有场都在平面内，分别用[平面场二态矩阵的式 (1) 和 (12)](../dimer-hit/cubic/planar-qubit.md)。

时间用 $t\in\mathbb R$。给每个场改动和每个键改动各自选一个实数中心 $\tau_i,\tau_{ij}$。取
$$
 X_i(t)=H_i^{(1)}+\tfrac12(1+\tanh(t-\tau_i))\Delta H_i,
 \qquad y_i^0(t)=\frac{|\Delta H_i|}{2\cosh(t-\tau_i)} .
$$
于是 $\left|(\dot X_i,\dot y_i^0)\right|=y_i^0$。键 $ij$ 从第一种耦合线性插到第二种耦合，只在 $|t-\tau_{ij}|\le1$ 内移动，其余时间保持端值。给它的两个端点各加一份高度
$$
 y_{ij}(t)=\tfrac{B_N}2 |\Delta J_{ij}|\,
                  e^{-(|t-\tau_{ij}|-1)_+}.
$$
于是几乎处处 $|\dot y_{ij}|+B_N|\dot J_{ij}|=y_{ij}$。用总高度
$$
 y_i=y_i^0+\sum_{j\ne i}y_{ij}+\epsilon/(2\cosh t),\qquad\epsilon>0 ,
$$
由三角不等式及 (2) 得 $|\dot M_a|\le Y_a$，且 $Y_a>0$。

对 $t_0<t_1$，上半空间路径长度至多 $t_1-t_0$，从而
$$
 |M_a(t_1)-M_a(t_0)|^2
 \le 2 Y_a(t_1)Y_a(t_0)(\cosh(t_1-t_0)-1).
$$
例如直接固定 $M_a(t_0)=x_0+y_0 e$，在 $x+y e$ 处取
$D=1+(|x-x_0|^2+(y-y_0)^2)/(2y y_0)$。微分得 $y^2|\nabla D|^2=D^2-1$，故 $\operatorname{arcosh}D$ 沿路径的增速至多一，起点处可先对 $D+\eta$ 积分再送 $\eta\downarrow0$。

取 $t_0=-T,t_1=T$，送 $T\to\infty$。有限图期望随参数连续，右端趋于 $A_1 A_2$，其中 $\sigma_1=-1,\sigma_2=1$，
$$
 \begin{aligned}
 A_q={}&\sum_i K_{ai}^{(q)}
                 (|\Delta H_i|e^{\sigma_q\tau_i}+\epsilon)\\
 &+\tfrac{\exp(1)}2 B_N\sum_{i<j}(K_{ai}^{(q)}+K_{aj}^{(q)})
                   |\Delta J_{ij}|e^{\sigma_q\tau_{ij}} .
 \end{aligned}
$$
这是分别取 $e^T Y_a(-T)$ 和 $e^T Y_a(T)$ 的极限。先令 $\epsilon\downarrow0$，再对所有中心取下确界。用
$$
 \inf_{\tau}\left(\sum_l a_l e^{-\tau_l}\right)
             \left(\sum_l b_l e^{\tau_l}\right)
       =\left(\sum_l\sqrt{a_l b_l}\right)^2
$$
即得 (1)，零系数以连续逼近处理。

## 共同内区

设两图有相同的内区 $D$，其内部场和两端都在 $D$ 的边全同。将两套外部作不交并，保留双方所有外部作用。第一图只把第一套外部接到 $D$，第二图只把第二套外部接到 $D$。须仍满足两套场的共同维数条件。对 $a\in D$，有
$$
 \begin{aligned}
 |m_a^{(2)}-m_a^{(1)}|
 \le C_N\sum_{q=1}^2\sum_{i\in D,j\notin D}
 J_{ij}^{(q)}\sqrt{(K_{ai}^{(q)}+K_{aj}^{(q)})K_{ai}^{(3-q)}} .
 \end{aligned}                                                       \tag{3}
$$
因为未接入的外部在 $Z$ 轴上的均值为零，与根独立。右端各个出现的非零核都在原来两张图上测量。

例如两图在根 $a$ 周围半径 $R$ 内与同一有根加权图相同，取普通图距离，所有距离 $<R$ 的边邻接资料及距离 $\le R$ 的场相同。在此范围内每点耦合度 $\sum_jJ_{ij}\le D_0$，$R\ge4$。记
$$
 B_q=\sum_{R/2\le d(a,i)\le R}K_{ai}^{(q)} .
$$
对 $D$ 依次取半径从 $\lceil R/2\rceil$ 到 $R-1$ 的球，跨边每次只计一次。用 Cauchy–Schwarz 得
$$
 |m_a^{(2)}-m_a^{(1)}|\le \frac{C_N D_0}{R}\sqrt{B_1B_2}.             \tag{4}
$$
同理适用于逐层最远只跨一步的任意整数层函数，如格点的最大范数。

### 零场

若原来两图零场，记 $g^{(q)}_{ab}=\langle s_a\cdot s_b\rangle_q$。对任一共同内点 $b$ 加一个单位场，根均值成为 $c_N g^{(q)}_{ab}$ 乘场方向，其中 $c_N>0$ 是孤立点的单位场磁化。这由固定 $s_b$ 后的旋转对称性得到。新核 $K_{ai}^{(q)}\le \exp(2)g_{ai}^{(q)}/N$，因为给定除 $Z$ 外的投影，$Z$ 符号的条件二点非负，而加场只改变投影权。故在 (4) 的几何下对 $d(a,b)<R/2$，
$$
 |g^{(2)}_{ab}-g^{(1)}_{ab}|
 \le \frac{C_N D_0}{R}
 \sqrt{\left(\sum_{R/2\le d(a,i)\le R}g^{(1)}_{ai}\right)
       \left(\sum_{R/2\le d(a,i)\le R}g^{(2)}_{ai}\right)} .           \tag{5}
$$
在 (3) 中也可把场只加到第一套外部的某个点，两图都保留这套外部场。此时第二图的根均值为零，给出第一图从根到该外点的二点上界。

### 有正场的内区

若两图全图上的场对某个共同轴 $X\in E$ 的投影非负，在共同半径 $R$ 的内区投影至少为 $h>0$，记 $M_q=X\cdot m_a^{(q)}$。则
$$
 \boxed{\qquad
 \frac{|m_a^{(2)}-m_a^{(1)}|}{\sqrt{M_1M_2}}
 \le \frac{C_N D_0}{hR}
       \exp\left[-\frac R2\log(1+h/(2D_0))\right].
 \qquad}                                                             \tag{6}
$$
$D_0=0$ 时直接用独立性。对 $X,Z$ 平面的[加权旋转](../ising-ii/positive.md#加权旋转)取 $f_i=\exp(\lambda\min(d(a,i),R))$，$\lambda=\log(1+h/(2D_0))$。其余场分量在该旋转下不变，边项绝对值仍由 $|f_i-f_j|J_{ij}(K_{ai}+K_{aj})$ 控制。保留源项 $f_a M_q$ 并吸收边项，得到
$$
 h\sum_{d(a,i)\le R} f_i K_{ai}^{(q)}\le2M_q .
$$
故 (4) 给出 (6)。该估计无需外部场严格为正。特别地，在紧逆温区间上，内区有共同均匀正场且 $hR\to\infty$ 时，相对误差一致趋零，允许两个根均值均趋于零。
