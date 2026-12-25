# 两层振幅吸收的熵及给定表后的主模耦合

**研究推导，待复核。** 使用[单层读表定理](read.md#结论)的全部假设与记号，包括 $N=3,4$、四点 Wick 反设和可积二荷纪录。用 $\mathbb P$ 记双层独立原律，$Z=\mathbb E_{\mathbb P}e^W$。$\mathbb Q$ 是实际全耦合律，$\xi$ 是在此律下取两张表 $(a,a')$ 的联合分布，单张边缘记作 $\xi_1$。$\pi_0$ 是原单层零场的表分布。写
$$
   U_b=(P_b M)\cdot(P_b M'),\quad
   C_b(q,s)=\mathbb E_{\mathbb P}
                [e^{q W_b+s U_b}\mid a,a'],\qquad
   m_b=\mathbb E_{\mathbb Q}[\tau W_b\mid a,a'] .
$$
给定两表的条件律是两组独立的角图，块内为实际半径的 Ising 或 XY。$m_b\ge0$。

## 相对熵的分配

在 $\mathbb Q$ 下有以下 $L^1$ 收敛，
$$
 \boxed{\begin{aligned}
       m_b-x_b&\to0,\qquad
              \tau\log C_b(1,0)-x_b\to0,\\
       \tau\log\frac{d\xi_1}{d\pi_0}(a)-S/2&\to0,\qquad
       \tau\log\frac{d\xi}{d(\pi_0\otimes\pi_0)}(a,a')-S\to0 .
 \end{aligned}}                                                       \tag{1}
$$
特别
$$
     \tau I_\xi(a,a')\to0,\qquad
     \tau\int D_{\rm KL}\big(\mathbb Q(\cdot\mid a,a')
                   \Vert\mathbb P(\cdot\mid a,a')\big)\,d\xi\to0 .   \tag{2}
$$
这里 $I_\xi$ 是两张表的互信息。熵相对于 $\tau^{-1}$ 可忽略仍允许表间有强依赖。例如由[重叠读数 (1)](read.md#结论)两表分别都能预测同一个有连续分布极限的量 $S$，所以 $I_\xi(a,a')\to\infty$。确实将该极限按等概率切成任意固定的 $n$ 档，给定两表的各自估计在极限中分档相同且各自均匀。由有限状态熵连续及数据处理取下极限至少 $\log n$。这里用到[两块密度比较](../planes/pressure.md#两块的联合密度比较)保证无原子。

证明 (1)。$x_b$ 有一致小指数矩，见[矩阵极限](../planes/pressure.md#矩阵极限)。由单层预测，$(\tau\log Z_b(1/\eta\mid a))^2$ 与 $x_b$ 之差依概率趋零。先将预测截到固定高度，取上极限后再增大高度，条件期望的最优性给 $m_b-x_b\to0$ 于二阶范数。由条件配分对 $q$ 的对数凸性，
$$
                0\le \tau\log C_b(1,0)\le m_b .
$$

取单层固定向量 $u=u_A e_A+u_B e_B$，$u_b\ge0$，记 $\lambda_u$ 为场 $u\cdot M/\eta$ 所给表相对 $\pi_0$ 的密度。由[两块条件独立](../weight/joint.md)及[读表 (1)](read.md#结论)，
$$
          \tau\log\lambda_u(a)
                  =\sum_b u_b\sqrt{(x_b)_+}-|u|^2/2+o_{\mathbb Q}(1).
$$
令 $L_1=d\xi_1/d\pi_0$。由于 $\mathbb E_{\xi_1}\lambda_u/L_1=1$，取有限网格上最大值再加密，利用 $x_b$ 紧，得
$$
                \tau\log L_1(a)\ge S/2-o_{\mathbb Q}(1)
$$
其中表示负向偏差的正部依概率趋零。该正部也在一阶范数趋零，因为 $S$ 一致可积且
$\int(\log L_1)_-d\xi_1\le1/e$。现在用熵链式法则，
$$
 2\tau D_{\rm KL}(\xi_1\Vert\pi_0)
      +\tau I_\xi(a,a')
      +\sum_b\mathbb E_{\xi}[m_b-\tau\log C_b(1,0)]
       =\tau D_{\rm KL}(\mathbb Q\Vert\mathbb P)
       =\mathbb E_{\mathbb Q} S-\tau\log Z .
$$
因 $Z\asymp\eta^{-N}$，第一项的下界已用尽右侧。其余项非负，故均趋零，也给出了第一项正向偏差的控制。两表密度是 $\prod_b C_b(1,0)/Z$，证完 (1)、(2)。

## 主模在正耦合处的条件压力

给定实际的两张表后，重新在角图上改变耦合。对任意固定 $0\le q<1$、$s\ge0$，于 $\xi$ 概率下
$$
 \boxed{\qquad
       \tau\log C_b(q,s)-(q+s)m_b\to0 .
       \qquad}                                                       \tag{3}
$$
纯 $W_b$ 时也允许 $q=1$。若 $s>0$，按此条件角律再抽样，$\tau U_b-m_b\to0$ 于概率，且条件均值也有同一结论。若 $0<q<1$，对 $\tau W_b$ 有相同结论，包括 $s=0$。由此，在只加主模耦合和加真实竖边时，主阶条件压力一致。主模系数恰为零时对 $U_b$ 的边界导数仍不能直接识别。

证明。对 $s=0$，$\tau\log C_b(q,0)$ 夹在 $q\tau\log C_b(1,0)$ 与 $\tau\log C_b(1,0)-(1-q)m_b$ 之间，由 (1) 即得。

对 $q=0$，令 $r_b=\sqrt{m_b}$。在单张表上，$P_b M$ 的任意单位方向在 $h=z/\eta$ 下的对数配分乘 $\tau$ 均为 $zr_b+o_\xi(1)$，$z>0$，两层均如此。先给两枚独立角图同时加同方向 $z/\eta$ 场。各层的 $\eta P_b M$ 在这个条件场下集中到 $r_b e_b$，由纵向的对数配分前后差及横向旋转即得。具体地，对固定实向量 $h$ 在 $ze_b$ 邻域的有限组点，乘 $\tau$ 后的对数配分为 $|h|r_b+o_\xi(1)$，在各坐标用小固定双侧增量作 Chernoff 界即可，先限 $r_b$ 有界。换回两张零场角图，任意固定 $\delta$ 邻域中两枚向量同时靠近 $r_b e_b$ 的事件，条件概率至少为
$$
        (1-o_\xi(1))\exp\{(-2z\delta-o_\xi(1))/\tau\}.
$$
先固定 $z$ 再送 $\delta\downarrow0$，给出 $\tau\log C_b(0,s)$ 所需下界。

上界用 $\tau U_b\le (|\eta P_b M|^2+|\eta P_b M'|^2)/2$。单层线性化后，
$$
 \mathbb E_0[e^{s|P_bM|^2/2}\mid a]
   =(2\pi s\tau)^{-k_b/2}
       \int_{\mathbb R^{k_b}}
        \exp\big(-|h|^2/(2s\tau)\big)\, Z_b(|h|/\eta\mid a)\,dh
                      \qquad(s>0).
$$
对数乘 $\tau$ 后被积函数的上确界在紧集内由
$\sup_{h}(|h|r_b-|h|^2/(2s))+o_\xi(1)=s m_b/2+o_\xi(1)$ 控制，含原点的一致收敛由凸性与零值补足。为控制无穷远，用单轴条件 Lee–Yang 乘积，$\log Z_b(y/\eta\mid a)/y^2$ 对正 $y$ 不增。先限 $r_b\le L$，取固定 $y_0>4s(L+1)$，则以趋一的表概率，对全部 $y\ge y_0$ 有 $\tau\log Z_b(y/\eta\mid a)\le y^2/(4s)$，足以控制尾积分。再放开 $L$ 即得上界。

最后，Ginibre 或 Griffiths 给
$$
      C_b(q,0) C_b(0,s)\le C_b(q,s)
                \le C_b(1,0)^q C_b(0,s/(1-q))^{1-q}.
$$
左边将两个非负耦合的点积指数展开后逐项比较，右边是 Hölder。以上两种纯情形即证 (3)。在参数内点用双侧固定差商夹住对数导数，再用同样增量作指数尾界，得到条件均值及再抽样的结论。

## 尚缺的端点

以 $0<q<1$ 固定，令 $a_b(q)$ 为只加 $qW_b$ 后的 $\tau U_b$ 条件均值。由 Ginibre，$0\le a_b(q)\le a_b(1)$。从 (3) 取正向差商只给 $a_b(q)\le m_b+o_\xi(1)$。若能对某个固定 $q\in(0,1)$ 证明 $a_b(q)\ge m_b-o_\xi(1)$，对两块都成立，则由单调性及非负性、$m_b$ 的一致可积性，
$$
    \liminf_R\mathbb E_{\mathbb Q}[\tau(U_A+U_B)-S]\ge0.
$$
这就给出[精确极点压力](../planes/pressure.md#只需余迹在极点尺度下消失)。只由 (3) 对 $s>0$ 求导再令 $s\downarrow0$ 有顺序问题。即使一个非负随机量以固定正概率分别取零和一，乘 $\tau$ 的对数矩母函数在 $s/\tau$ 处也会趋于 $s$ 对每个 $s>0$ 成立，零点斜率却小于一。
