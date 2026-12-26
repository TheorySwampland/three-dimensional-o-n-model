# 在原格固定能带上实现单位角荷的交换子

**原格推导，待复核。** 三维零场最近邻自由 XY，任意 $0<b_R\le\beta_\chi$。本页不需要柱曲率有界，也不要求已有场论极限。时间为一根格轴，先以格步为单位，$T=e^{-H}$ 是整层转移，$P_\lambda=\mathbf1_{\{H\le\lambda\}}$。记 $\alpha_t(Y)=e^{itH}Y e^{-itH}$。$T$ [无零空间](../../../ising-to-o-n/work/xy-cft/action/transfer.md#原整层一步无零空间)。

取实 $\chi\in C_c^\infty(\mathbb R^2)$ 在某开盒中为一。$\chi_x=\chi(x/R)$。$A$ 是零层的任意有界角乘子，支在该开盒内留固定正余隙的小方块，且每个角同时增大 $s$ 时乘子变为 $e^{i q s}A$，$q\in\mathbb Z$。要求该小方块的边长是它到 $\operatorname{supp}\nabla\chi$ 距离的足够小固定比例；单点或物理直径趋零的支撑总可以使用。$A$ 在 $\chi=0$ 的远方小方块同样适用，右端改零。

## 结论与谱约定

令 $B=B_\chi=\sum_x\chi_x B_t(x)$，$B_t=b_R(M_1 T M_2-M_2 T M_1)$ 为[跨时间键的实角流](band.md)，$M_a$ 是所在位置的第 $a$ 色乘子。因此 $B^*=-B$。定义自伴格点算子
$$
      Q=-\frac i2 P_2(T^{-1}B+B T^{-1})P_2 .                         \tag{1}
$$
逆仅在截断的这一侧作用。对任意光滑紧支实偶 $\psi$，在零附近等于一，写
$$
    \psi(\omega)=\int k_\psi(s)e^{i s\omega}\,ds,\qquad
       Y_\psi=\int k_\psi(s)\alpha_s(Y)\,ds .
$$
存在与格距和温度无关的 $\lambda>0$、$c>0$，使对于一份预先固定、支在 $(-1,1)$ 内的 $\phi$，在任意 $N<\infty$ 有
$$
        \boxed{\quad
          \sup_{|t|\le cR}
            \|P_\lambda([\alpha_t(Q_\phi),A]-q A)P_\lambda\|
                   \le C_N R^{-N}\|A\| .
             \quad}                                                 \tag{2}
$$
更进一步，任取 $\psi,\zeta$ 支在 $(-\lambda/16,\lambda/16)$，各自在零附近为一，有
$$
        \boxed{\quad
          \sup_{|t|\le cR/3}
             \|([\alpha_t(Q_\psi),A_\zeta]-q A_\zeta)P_{\lambda/2}\|
                   \le C_{N,\psi,\zeta} R^{-N}\|A\| .
             \quad}                                                 \tag{3}
$$
可取 $\lambda$ 足够小，使 $\phi=1$ 于 $[-2\lambda,2\lambda]$。式 (3) 只限制输入。实时间演化用真正的 $H$，没有在传播中截平所有高频。时间段的固定比例不在这里优化。

## 当层的精确恒等式

令 $C=C_\chi$ 为空间键的零层实乘子
$$
          C=\sum_{x,i=1,2}(\chi_{x+e_i}-\chi_x)
                   b_R\sin(\theta_{x+e_i}-\theta_x).
$$
时间方向另记 $t$。$\|B\|\le C'R^2,\ \|C\|\le C'R$。对光滑 $A$，记 $\delta_\chi A=\sum_x\chi_x\partial_{\theta_x}A$。在时间零对 Gibbs 密度积分分部，给前后整层各一份任意有界乘子，得到
$$
           T(\delta_\chi A)T+T A B-B A T-T A C T=0 .                \tag{4}
$$
时间键符号按从先到后为正；空间正向键的两端相加给 $-\nabla\chi$。由整层 Markov 性和稠密性，(4) 是算子恒等式。取 $A=1$，有 $T B-B T=T C T$。在有限能量两端因此有
$$
          D=\tfrac12(T^{-1}B+B T^{-1})
             =T^{-1}B+C/2=B T^{-1}-C/2.                            \tag{5}
$$
第一种非对称表达可只限制左端，最后一种只限制右端，两者在双侧有限能量时相同。用此约定在 (4) 两端撤格步，得到
$$
                   P_\lambda(D A-A D)P_\lambda
                         =P_\lambda(\delta_\chi A)P_\lambda .
                                                                    \tag{6}
$$
$A$ 与 $C$ 是乘子故交换。本页的 $\delta_\chi A=i q A$。一般有界的定荷乘子按有限个角同时作平滑，保荷和上确界，强收敛后 (6) 仍成立。不需要在全层上给 $D$ 指定自伴扩张。

## 只剩远处的梯度流

令 $\omega$ 表矩阵元左能量减右能量。由 (5)，$C$ 是 $B$ 乘 $e^{E_{\rm right}}-e^{E_{\rm left}}$。在任意有界能带上先作双侧谱运算，有
$$
         \alpha_t(Q_\phi)-(-iD)
                 = m_t(\operatorname{ad}_H) C,\qquad
          m_t(\omega)=\frac i2\big(e^{i t\omega}\phi(\omega)-1\big)
                                             \coth(\omega/2) .       \tag{7}
$$
这里的等式用于**至少一端**能量不超过 $\lambda<1/4$。若两端都在 $[0,2]$ 直接按谱乘子相乘，零处用可去值，未除掉零转移的对角块。如果一端在 $[0,\lambda]$、另一端高于二，$\phi$ 消失，故同式仍成立。可先用任意大的有限能量上限，最后按 (5) 的单侧有界表达及下段的一致乘子逼近取极限。没有把无界的 $e^H$ 施在未经限制的中间态上。

说明如何把 (7) 插在 $A$ 的两边。左外能量 $a\le\lambda$、中间能量 $b$ 时，$\omega=a-b$，取 $x=e^{a-b}$，对应函数为
$$
        p_t(x)=m_t(\log x)\quad(0<x\le e^r).
$$
在另一顺序取右外能量 $a$，同一 $x$ 对应 $q_t(x)=m_t(-\log x)$。$r>0$ 固定充分小。两个函数在零附近均是光滑有理函数，在一处有相同的相反对数解析芽。对充分大 $m$、$|t|\le c_1m$，存在次数 $\le3m$、系数绝对值和 $\le C^m$ 的多项式 $P,Q'$，在 $[0,e^r]$ 对 $p_t,q_t$ 连同一阶导数的误差均为 $O_N(m^{-N})$，且
$$
                P(e^{-z})-Q'(e^z)=O(z^{\lfloor c_2m\rfloor+1}).
                                                                    \tag{8}
$$
这是[全区间和 Taylor 拼接](../../../ising-to-o-n/work/ising-iii/cutoff.md#兼顾全谱误差及低能-taylor-系数的多项式)的直接版本。为处理 $x=1$ 的商，在该点附近用
$$
       \frac{e^{it\omega}-1}{\omega}
                            =it\int_0^1 e^{i s t\omega}\,ds
$$
乘解析的 $\omega\coth(\omega/2)$。在紧支截止过渡带用光滑振幅乘 $e^{\pm it\log x}$，其余频率端用不含振荡的有理函数。Chebyshev 非驻相误差至多多付 $1+|t|$，任意幂精度不变。局部 Taylor 芽在固定小复盘的上界为 $C(1+|t|)e^{C|t|}$。按同一拼接在一处精确匹配，便得 (8)。近似误差 $E(x)$ 在双谱上的范数代价由
$$
      E(e^{a-b})=E(e^{-b})+
              \int_0^\lambda \mathbf1_{a\ge s}
                            e^{s-b}E'(e^{s-b})\,ds
$$
给出，每项分成外投影和中能量乘子。故上述 $C^1$ 误差足以控制单侧算子范数。

## 在整层撤去外能量

把 $C$ 展开成与 $A$ 空间分离固定正比例 $R$ 的逐键乘子。对每项用[有号小盒消去 (3)–(5)](../../../ising-to-o-n/work/ising-iii/tile.md#带符号小盒的传播)及[固定格点能量带](../../../ising-to-o-n/work/ising-iii/band.md#固定能量带)。其两组多项式正是 (8)，因为第一顺序中幂 $x^l$ 代表 $T^{-l} C T^l A$，第二顺序代表 $A T^l C T^{-l}$，逆均在外端。取 $m$ 为距离的小固定倍。带有首尾留白时 (8) 给 $e^{-c_3 R}$ 的几何误差，左右均压在充分小固定 $\lambda<r$ 时撤去留白，仍保留正指数率。其余近似误差先限制外端再用上段的谱公式，故无撤留白的指数损失。最后按系数绝对值和 $O(R)$ 求和，仍可保持任意幂。

说明这里对移动的 $b_R$ 一致的依据。小盒消去使用有限比例周期形状的热迹余量 $o(R)$，由[零磁化扭转](../../../ising-to-o-n/work/continuity/onset.md)在 $\beta_\chi$ 的 $\mathcal T_r=o(r)$、[双盖和锁端分片](../../../ising-to-o-n/work/ising-iii/cone.md#正交与对角周期的热迹)以及对上端的增边单调性，在所有 $b_R\le\beta_\chi$ 一致成立。立方压强余量同样按[三边加倍](../../../ising-to-o-n/work/continuity/winding.md)二进求和取得。每个格距先取热力学极限时只要求各自的[平移不变态唯一性](../../../ising-to-o-n/work/continuity/state.md)。其余解析图和多项式常数只用正转移、几何与上确界。联合 (6)–(8) 即得 (2)。

最后在 (2) 中分别按两个固定 Schwartz 核在两件算子上再作实时间卷积。相对时间超过所用区间的尾可用 $\|Q_\phi\|\le C R^2$ 和 (6) 的压缩，或对 $q A$ 先利用 (6) 给的压缩上界 $O(R^2)\|A\|$。核积分为一。因 $\phi\psi=\psi$，所得就是 (3) 的双端压缩。每个滤波使能量转移不超过 $\lambda/16$，故输入在 $P_{\lambda/2}$ 的全部输出都在 $P_\lambda$，得 (3)。
