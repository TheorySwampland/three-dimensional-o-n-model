# 闭半圆外角下中性二点差的无损上界

**格点推导，待复核。** 取任意有限铁磁 XY 图，外部各点固定角 $\eta_b$，只保留至少一端在内部的边，一点可以接多个固定点。假设外角落在同一**闭半圆**，容许相反方向同时出现。以 $+$ 表同一图中保持所有边强而把外角全部固定到零。写
$$
 \begin{aligned}
   z_i &=e^{\mathrm i\theta_i},\quad
            X_i=\cos\theta_i,\quad Y_i=\sin\theta_i,\quad
             m_i=E_+ X_i,\\
   G_{ij}&=E_+(s_i\cdot s_j),\qquad
              g_{ij}=E_\eta(s_i\cdot s_j),\\
   M_{ij}&=E_+ z_i z_j,\qquad K_{ij}=E_+Y_iY_j .
 \end{aligned}
$$
则
$$
     \boxed{\qquad
             0\le G_{ij}-g_{ij}\le 2 M_{ij}\le 2m_i m_j .
            \qquad}                                                 \tag{1}
$$
不付角距、曲率、点数或分离距离的损失。这个结论加强[路径的对数估计](arc.md)，也处理任意多种闭半圆内的角。只用固定外部的铁磁系综，未假设把物理的任意实向场协方差压在无场二点以下。后者在[镜反向外场](stagger.md)已出现反例。

## 一个投影的全部磁矩

先共同旋转实际外角使其 $X$ 投影非负。对任意有重复的内部点表 $i_1,\ldots,i_k$，
$$
      \boxed{\quad
        E_\eta\prod_{\nu=1}^k X_{i_\nu}
                 \ge E_+\prod_{\nu=1}^k Y_{i_\nu}\ge0 .
           \quad}                                                   \tag{2}
$$
这里比较的右边也就是把所有外角旋转到 $Y$ 轴正向之后的 $X$ 矩。可以把任一个测试点换成非负权重的实磁窗，按多线性相加即可。

令 $d_i=X_i^2$，$a_i=\sqrt{d_i}$，$b_i=\sqrt{1-d_i}$。每个内点收到的实际两分量场为 $(u_i,v_i)$，全部外场边强的和为 $h_i$。于是 $u_i\ge0,\ |v_i|\le h_i$。给定 $d$，两轴符号为独立 Ising 系统，边强分别为 $J_{ij}a_i a_j$ 与 $J_{ij}b_i b_j$，场分别为 $u_i a_i,v_i b_i$。以 $Z_c(k)$ 记耦合 $J_{ij}c_i c_j$、场为 $k_i c_i$ 的符号配分。实际 $d$ 律相对于外角全指向 $Y$ 轴的参考 $d$ 律，密度正比于
$$
                  \frac{Z_a(u)}{Z_a(0)}\,
                  \frac{Z_b(v)}{Z_b(h)} .                          \tag{3}
$$
两因子都逐个 $d_i$ 不减。

第一因子由铁磁 Ising 的非负场增边、增场单调性。第二因子对 $b_i$ 的对数导数为
$$
 \sum_j J_{ij} b_j
     \left(E_v\tau_i\tau_j-E_h\tau_i\tau_j\right)
                         +v_i E_v\tau_i-h_i E_h\tau_i ,
$$
$\tau$ 为 $Y$ 轴的符号。每一项都非正。确实在铁磁 Ising 上，任意实场的符号矩绝对值至多全取场绝对值的同一符号矩，再增到 $h$ 只会更大。为见第一步，在两个独立副本上分别用场 $|v_i|b_i,v_i b_i$，符号写成 $\sigma=r+t,\sigma'=r-t$。每点的 $(r,t)$ 在四个带号坐标单位向量上，联合边作用为 $2J_{ij} b_i b_j(r_i r_j+t_i t_j)$，两组场系数都是非负。两副本符号词的和或差也都是非负系数多项式，展开后逐项积分非负。故 (3) 的单调性成立。

参考 $d$ 律满足 FKG 格条件。一轴配分无场，另一轴带非负场。任两点的对数混合偏导中，参数的二阶混合项非负，两份一阶参数导数同号，协方差由 Griffiths 非负。乘独立的 Beta$(1/2,1/2)$ 律即得，参见[振幅比较](../../os/vector/cluster.md#振幅单调差与正链权)。故实际 $d$ 律随机大于参考律。给定 $d$，实际 $X$ 轴的任一磁词均值又至少为参考的零场符号矩乘各 $a_i$，后一函数非负且随 $d$ 递增。这就给出 (2)。

## 只减一枚同号荷

由[任意角度与全对齐比较 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，
$$
       g_{ij}\le G_{ij},\qquad
                 |E_\eta z_i z_j|\le M_{ij}.
$$
而 $M_{ij}\le m_i m_j$ 可将全部外角合并到一枚幽灵点，按[访问概率 (1)](../../infrared/charged.md#条件下界)或[开迹经过幽灵点](../../infrared/sharpness/single.md#没有经过鬼点的前段)得到。若某点所在分支没有外角，右边和 $M$ 同为零。对 (2) 取两点，便有
$$
   g_{ij}=2E_\eta X_i X_j-\Re E_\eta z_i z_j
                        \ge 2K_{ij}-M_{ij}=G_{ij}-2M_{ij} .
$$
这证明 (1)。常数二在两个内点各只连接一个固定点、所连两点分别取相反方向时达到。

## 高阶中性词

对长度 $2k$ 的点表和符号列 $\epsilon\in\{-1,1\}^{2k}$，写
$$
        C_\epsilon=E_+\prod_{\nu=1}^{2k} z_{i_\nu}^{\epsilon_\nu},
       \qquad
        D_\epsilon=C_\epsilon-
                      \Re E_\eta\prod_{\nu=1}^{2k} z_{i_\nu}^{\epsilon_\nu}
                                \ge0 .
$$
实际外角仍按 (2) 选取整体方向。展开 (2)，得
$$
          \sum_\epsilon D_\epsilon
              \le 2\!\sum_{\epsilon:\ \sum_\nu\epsilon_\nu
                                      \equiv2\ {\rm mod}\ 4}
                                C_\epsilon .
$$
这是因为把参考外角从 $X$ 轴转到 $Y$ 轴时，每项多因子 $\mathrm i^{\sum_\nu\epsilon_\nu}$。于是当 $\sum_\nu\epsilon_\nu=0$，$k\ge1$ 时，不再要求实际外角的整体朝向，
$$
       \boxed{\quad
           0\le D_\epsilon\le
                 \sum_{\delta:\ \sum_\nu\delta_\nu
                                      \equiv2\ {\rm mod}\ 4}
                                C_\delta .
           \quad}                                                   \tag{4}
$$
确实 $D_{-\epsilon}=D_\epsilon$。右边只含净荷绝对值至少二的对齐磁词。这一步不要求把高阶中性矩逐项按 Wick 律拆开。

## 端角报告

在[反向端角的熵估计](../charge/antipode.md)中，两类端角总在一张闭半圆内。由 (1) 可以直接用 $G_{ij}-g_{ij}\le2m_i m_j$，不需要在小距离再截断。于是 [局部匹配计算](../charge/local.md#参考的构造)中的误差仍只付 $C a_r^2\,\Xi(r)$，因为其两端磁化各有 $C a_r\sqrt{\Xi(r)}$ 的上界。相应地，[半圆上的报告估计 (2)](../charge/cone.md#角度不同的端场)对所有角距包括 $\pi$ 去掉 $q^{-1/2}$；[两端反向估计 (1)](../charge/antipode.md#结论)可以在两种维数 $d=2,3$ 都直接取 $\delta_d=\delta$。其余关于原格角报告的先决条件保持，仍未由此得到柱曲率有界。
