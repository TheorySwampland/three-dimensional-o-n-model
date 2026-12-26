# 只给一根实轴加层间边的反平均值比较

**研究推导，待复核。** [内区的平均值比较](../interior/trial.md#一条相反方向的平均值不等式)在 XY 上用双副本开迹。这里在一般球面上给一个按内盒磁核平方和计费的版本。比较的是每一张实际改图上的外臂，不要求该外端有可观的响应。若平方和相对于主模有界，朝一个有间隙的小盒不损幂。全程不需要 W。

## 有限图结论

取有限零场铁磁球面图，整数 $N\ge2$，允许边强与半径不齐。取一根实轴 $X$，保留实际半径，记 $G(w,y)=\langle X_w X_y\rangle$。$X$ 可以统一乘一个常数。$w,y$ 为非负磁窗，$f_i$ 为单点腿，允许乘任意非负数。置
$$
       A_{ij}=G(f_i,f_j),\qquad r_i=G(w,f_i),\qquad l_i=G(y,f_i),
        \qquad H=\|A\|_{\rm HS}.
$$
若 $A l\le D l$ 逐项成立，$D+H>0$，则有绝对常数 $c>0$ 使
$$
        \boxed{\qquad G(w,y)\ge c\,\frac{r^\top l}{D+H}\ .\qquad}    \tag{1}
$$
具体的中间不等式见 (6)。若 $f_i$ 为点集 $E$ 上的单位腿，$l_i\asymp a>0$，$A$ 的行和至多 $C|E|a$，则取 $D=C'|E|a$ 得
$$
        G(w,y)\gtrsim
             \frac{|E|a}{H+|E|a}\,\frac{1}{|E|}\sum_{i\in E}G(w,i).
                                                                    \tag{2}
$$
常数只依赖所示比较常数。两条腿 $w,y$ 与 $E$ 均可交叠。

## 两份图只连一根轴

取独立副本用撇号记，单轴增边权为
$$
        \exp\left(t\sum_i X_{f_i}X'_{f_i}\right),\qquad t\ge0,
$$
记原乘积概率下的积分为 $Z(t)$，归一后期望为 $\mathbb E_t$。写 $C_t$ 为这一轴两层的整体二点。对任意非负磁窗 $w,y$ 有
$$
      \boxed{\quad
        t r^\top l\le Z(t)\mathbb E_t X_w X'_y
                        \le 2 Z(t)\mathbb E_t X_w X_y .
          \quad}                                                     \tag{3}
$$
左侧用 $t$ 的一次系数，其余系数全非负，由逐轴取符号后的 Ising 正性即知。

对右侧，取独立标准实高斯 $b_i$，在每层都乘
$$
       \exp\left(\sum_i\sqrt t\,b_i X_{f_i}
                                   -\tfrac t2 X_{f_i}^2\right).
$$
这里求和作用在两项上。两层相乘再对 $b_i$ 平均即得原增边。在新联合律中给定高斯表，两层独立同律。因 $f_i$ 是单点腿，负平方项是单点项。取另一轴 $Y$ 与 $X$ 同一单位。由[保留一根空轴的协方差比较 (1)](../../continuity/last-axis.md#两个比较)，
$$
       -\operatorname{Cov}(X_w,X_y\mid b)
                             \le\mathbb E[Y_wY_y\mid b].
$$
故 $\mathbb E_t X_w X'_y\le\mathbb E_t X_w X_y+\mathbb E_t Y_wY_y$。最后一项不超过第一项，展开层间边后逐系数比较即可。在同层球面展开中，将两枚 $Y$ 腿改作 $X$ 保留原配法，还可增加其它配法。得到 (3)。即使每个半图内铁磁，也不能直接对这里任意有号的实场用正相关下界。

## 只需耦合图的四点

在给定 $t$ 的整张图上，耦合矩阵在第一实轴上的强度不小于正交补的算子范数，故有[实锥稳定逼近](../../continuity/cone-source.md#实铁磁图)。对任意四个单轴非负窗标签 $X_0,\ldots,X_3$，可各自在两层上取值，记 $C=C_t$，则
$$
     0\le\mathbb E_t X_0 X_1 X_2 X_3
            \le 3(C_{01}C_{23}+C_{02}C_{13}+C_{03}C_{12}).
                                                                     \tag{4}
$$

为证，取任意 $b_i>0$，$i=1,2,3$，令
$$
      P(z,s)=\mathbb E_t (1-\mathrm i sX_0)
                         \prod_{i=1}^3(1-\mathrm i z b_i X_i).
$$
此式实稳定。先给各标签一份不同的实稳定源变量 $u$，逐个作用 $1+v\partial_u$ 并令 $u=0$。该作用保稳定，因为其余变量在上半平面时，对数导数的虚部非正，不能等于 $-1/v$。最后把三个变量合并为 $z$ 的正倍数。于是 $B(z)=-P_s(z,0)/P(z,0)$ 在上半平面内虚部非负。它是奇实有理函数，多项式部分至多一次且斜率非负，实极点均一阶、留数非正，原点无极点，由辐角直接可见。合并相反两根得
$$
         B(z)=a z+\sum_j c_j z/(1-d_j z^2),\qquad
                     a,c_j\ge0,\quad d_j>0 .
$$
所以 $B(\mathrm i u)/(\mathrm i u)\le B'(0)$ 于 $u>0$。乘回分母取 $u$ 的最高次系数，便有
$$
        \mathbb E_t X_0 X_1 X_2 X_3
          \le \left(\sum_i b_i C_{0i}\right)
             \left(\sum_i C_{j k}/b_i\right),
          \qquad \{j,k\}=\{1,2,3\}\setminus\{i\}.
$$
右侧下确界为 $\big(\sum_i\sqrt{C_{0i}C_{jk}}\big)^2$，用 Cauchy 即得 (4)。

## 同层与跨层一起比较

把 $w,y$ 及全部 $f_i$ 作为带编号的测试，允许线性相关。令 $J$ 为两层同名 $f_i$ 标签之间取一、其余为零的对称矩阵。写 $p(t)=\log Z(t)$，故 $p'(t)=\sum_i C_t(f_i,f'_i)\ge0$。对二点求导用 (4)，逐项有
$$
          C_t'\le 2p'(t)C_t+3 C_t J C_t .
$$
给 $\widetilde C_t=e^{-2p(t)}C_t$ 改用时间 $u(t)=3\int_0^t e^{2p(s)}ds$。各元素仍非负，故在 $u\|A\|_{\rm op}<1$ 时有
$$
      \widetilde C_t\le C_0+\sum_{j\ge1} u^j C_0(J C_0)^j
                                                    \quad\text{逐项}. \tag{5}
$$
右端是 $dM/du=MJM$ 的解。由非负锥上的逐项单调性可比较，或在任意有界解段上对差的正部取最大值用 Gronwall。级数中两端以外只走 $A$，故所写条件足够。

在 $uH\le1/2$ 的区间内，用 (5) 的跨层块，
$$
      \frac{dp}{du}
         \le\frac13\operatorname{tr}
                \left[u A^2(I-u^2 A^2)^{-1}\right]
         \le u H^2 .
$$
所以 $p\le1/8$，$u'\le4$。于是只要 $0\le tH\le1/10$，就有 $u(t)\le4t$，以上估计在全段适用。

对 (3) 用 (5) 的同层块，二次以后至少经过一枚内部 $A$。这给
$$
      t r^\top l
       \le 3\left[G(w,y)+16t^2 r^\top A(I-16t^2 A^2)^{-1}l\right],
                                     \quad 0\le tH\le1/10 .          \tag{6}
$$
常数取自 $2e^{3/8}<3$。若 $A l\le D l$，取 $t=1/(200(D+H))$，末项总计不超过 $t r^\top l/2$，即得 (1)。

## 内部格点盒

例如在三维中，$E$ 为边长 $d$ 的盒，$y$ 距 $E$ 介于 $d$ 和 $C d$。任一实际余图上，只要 $G_q(y,i)\asymp a_d$ 于 $i\in E$、内盒行和至多 $C d^3 a_d$，(2) 即给任意非负外窗 $w$ 的
$$
       G_q(w,y)\gtrsim
          \frac{1}{d^3 a_d+
             (\sum_{i,j\in E}G_q(i,j)^2)^{1/2}}\,
                        \sum_{i\in E} G_q(w,i)G_q(i,y).             \tag{7}
$$
这里 $a_d$ 取[点对恢复](pixel.md#量级)的原盒和除以 $d^3$。特别，可积二荷纪录 $1<\rho<3/2$ 上若内点表满足
$$
      G_q(i,j)\lesssim a_d
                    \left(\frac d{1+|i-j|_\infty}\right)^\rho ,
$$
则行和条件自动成立，平方和开根至多 $C d^3 a_d$，故从盒中外臂平均值到任何此类 $y$ 都只付常数。

更一般地，取任意 $3/2<\rho<2$ 的二荷纪录 $d\le R^{C_0}$，在[任意留侧真前缀](pixel.md#量级)的多项式批量下，若 $E$ 和 $y$ 到旧半空间的距离至少 $C' d\log^{15}(2+R)$，则在该文的高概率事件上
$$
   G_q(w,y)\gtrsim d^{3/2-\rho}\,\frac1{|E|}
                                   \sum_{i\in E}G_q(w,i).           \tag{8}
$$
若有可积纪录则 (8) 的幂改为零。确实[纪录的普通增长 (1)](../twoplane/regular.md#结论)给 $a_s\lesssim (d/s)^\rho a_d$ 于 $1\le s\le d$，而 $G(y,i)\asymp a_d$。选 $C'$ 充分大后，[点对恢复 (2)](pixel.md#量级)同时给所需的近点上界及 $G_q(y,i)\asymp a_d$，连同同点的自旋界即可对 (7) 的平方和分壳。这里 $w$ 可以在看完报告后任取，包括实际入点。

该结论不要求 $w$ 与 $E,y$ 的距离可比。它还没有给出处于未动侧边缘的 $y$ 的下界，也没有从 (8) 的外臂比单独推出首达近场有正底。
