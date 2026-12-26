# 中心复方向上的固定自旋增益

**条件定理，研究推导待复核。** 同[旋度势的显式家族](../pairsector/legendre.md)。记 $q=2\Delta\in(1,3/2)$，$\sigma=3/2-q>0$。写
$$
            a=\cosh R,\qquad R=u+i\pi/2,\qquad a=i\sinh u
$$
先从 $\Re u>0$ 逼近零，允许 $u$ 在 $|\Im u|\le C\Re u$ 内。这里讨论固定三维自旋的和，未对全自旋在该方向交换极限。

## 固定自旋

任给偶数 $j\ge2$，令 $V_j(a,c)=\sum_d V_{dj}(a,c)$。则有
$$
 \boxed{\qquad
      \lim_{u\to0} V_j(i\sinh u,0)
                =V_j(0+i0,0)\quad\text{绝对逐项可取},
    \qquad V_j(i\sinh u,0)-V_j(0+i0,0)
                           =o_{C,j}(|u|^\sigma).
       \qquad}                                                      \tag{1}
$$
允许对差作任意固定次 $u\partial_u$，仍有相同小量。

确实，[径向函数](../pairsector/legendre.md#显式解)可写为
$$
 \begin{aligned}
       L_d(\cosh R)&=
                2^{d-1} e^{-(d-1)R} H_d(e^{-2R}),\\
       H_d(v)&=
          \frac{\int_0^1 s^{d-2}(1-s)^{-1/2}(1-vs)^{-1/2}\,ds}
                        {\operatorname{Beta}(d-1,1/2)} .
 \end{aligned}                                                       \tag{2}
$$
从 $v=0$ 展开，$H_d$ 的系数为 $(1/2)_n(d-1)_n/[n!(d-1/2)_n]$。代入径向方程
$L_{RR}+\coth R\,L_R=(d-1)(d-2)L$ 给同一递推，无穷远归一也相同，故在 $\Re R>0$ 成立。$v$ 近负一时积分及任意固定阶导数都一致有界。所以对 $|u|$ 充分小、$\Re u\ge0$，
$$
                 |L_d^{(l)}(a)|\lesssim_l
                               2^d d^l e^{-(d-1)\Re u},
$$
撇号在 $a$ 上取。此处 $\sinh R$ 离零。

在[显式解 (1)](../pairsector/legendre.md#显式解)中取 $c=0$ 后，含 $Y'$ 的项消失，$E_1=(D-J+12)a^2-4$，而 $E_2=O_j(d^2)$。所以
$$
             |V_{dj}(a,0)|\lesssim_j
               2^d|A_{dj}|\, (d^{-1}+|u|)^2 e^{-(d-1)\Re u}.
                                                                    \tag{3}
$$
对 $u$ 微分一次，只须把上界中的平方换成一次并乘 $1+d|u|$。用[物理螺旋度首项 (3)](polar.md#结论)，记 $r_{E,j}^2=\sum_{E\le d<E+1}|r_{d,j}|^2$，有
$$
    \sum_{E\le d<E+1}2^d|A_{dj}|\lesssim_j E^q r_{E,j},
                       \qquad \sum_E r_{E,j}^2<\infty .
$$
故在指定角域的闭包，(3) 可按 $C_{C,j} E^{q-2} r_{E,j}$ 逐窗求和。对差再乘 $\min(1,E|u|)$，小参数部分用一次导数。由
$$
       \sum_{E\ge1} E^{2q-4}\min(1,E|u|)^2\lesssim |u|^{3-2q}
$$
及平方和尾，差为所述小量。开半面内用略大角域的 Cauchy 公式即给导数结论。

## 自旋二的一个标量

对 $j=2$ 单独写
$$
   S=a^2-1,\quad T_0=1-c^2,\quad D_0=a^2-c^2,\qquad
   V_2(a,c)=(3a^2-c^2-2)f(a)-\frac{S D_0}{2a}f'(a).
$$
此处 $V_2$ 只含三维自旋二家族。由显式解代 $P_2''=3$、$P_2'=3c$ 得
$$
 \boxed{\quad
        f(a)=\sum_d\frac{6A_{d,2}}{d(d+3)}\, S (L_d-a L_d'),
   \qquad
       f'(a)/a=-6\sum_d A_{d,2}\frac{d-3}{d+3}L_d(a) .
       \quad}                                                       \tag{4}
$$
第二式只须用 Legendre 方程。可先在 $a>1$ 推出，再用 (2) 延拓。第一式在 $u\to0$ 时也满足 (3)，因此
$$
            f(i\sinh u)=f(0+i0)+o_C(|u|^\sigma).
$$
特别是若整个势只由自旋二给出，$f(a)=\mathrm{const}\cdot a^{-2\alpha}$、$\alpha>0$ 的非零模型不可能。这个结论允许 $f'(0+i0)\ne0$ 的正则模型，并未推出 $f$ 为常数。

## 不能直接取消固定自旋限制

举例说明损失。对 $j$ 大时，$|P_j''(0)|\asymp j^{3/2}$，恰会消去[单位窗 (3)](polar.md#结论)中的 $(1+j)^{-3/2}$。同时 $|N_{dj}|\asymp d^3(d-j)$。将 $L=1+E-j$ 代入 (3) 的同一计算后，所得单位窗的界至多
$$
       C_C (E L)^{\Delta-1} r_{E,j}
                             (1+E|u|)^2 e^{-c_C E|u|}.
$$
对 $j$ 再作 Cauchy，因 $2\Delta-2>-1$，系数平方在一份 $E$ 窗内的和至多付 $C E^{4\Delta-3}$ 乘指数截断。于是全和只得 $o_C(|u|^{1-2\Delta})$，仍不能推出 (1) 的全自旋版本。
