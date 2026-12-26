# 首根处同号二阶读数的展宽和最近邻差

研究推导，待复核。固定 $N\ge2$，$\alpha=N/2$。有限连通铁磁图至少两点，度数有上界，普通边强度 $J_{ij}$ 已含逆温，正边强度取在给定正紧区间中。用[同址差商](exclusion.md#同一点的两次差商)的全部记号，取真实球面配分 $F(y)$ 的**第一根** $-s$，$0<s\le S$，$y=h^2/4$。常数允许依赖上述界。以格点下标表示对该点的槽求和，例如
$$
    \theta_i=\sum_{b\in\mathcal I_i}\mu_b,\qquad
    D_{bi}=\sum_{c\in\mathcal I_i} D_{bc},\qquad
    D_{ij}=\sum_{b\in\mathcal I_i,\ c\in\mathcal I_j}D_{bc}.
$$
右侧 $b,c$ 是槽，左侧 $i,j$ 是格点。$D_{ij}$ 就是完整球面上两枚同号源偏导除以 $F'(-s)$，正荷源用 $z=X+\mathrm iY$，取 $p=-s\mathbf1,q=\mathbf1$。与[原首根读数](../../../ising-to-o-n/work/phase-diagram/first.md)只差场归一。

## 结论

对所有相邻 $i,j$，
$$
 \boxed{\qquad
       D_{ii}\ge c\theta_i,\qquad D_{ii}\asymp D_{ij}\asymp D_{jj}.
             \qquad}                                               \tag{1}
$$
在三维最近邻偶周期立方盒，体积 $V$，共同强度 $\beta$，有
$$
 \boxed{\qquad
       0\le D_{ij}-D_{ii},\qquad
       D_{ii}\le C\left(\frac1V+D_{ij}-D_{ii}\right).
        \qquad}                                                     \tag{2}
$$
特别在 $V D_{ii}$ 充分大时，$D_{ij}-D_{ii}\asymp D_{ii}$。这里没有假设有序相，也未要求第一根的右邻根有一致间距。该估计控制[两留数变温式 (2)](../../../ising-to-o-n/work/phase-diagram/first.md#二只读最近邻差的两个留数)中同号项的大小，异号项造成的抵消仍未定向。

在同一点 $\mathcal I_i$，取本点辅助方差 $d=0$，或取任意给定的有界 $d\ge0$。还有
$$
 \boxed{\qquad
        \mu_b\le \frac{C\theta_i}{v_b},\qquad
        D_{bc}\le\frac{C D_{ii}}{v_b v_c}\quad(b\ne c).
             \qquad}                                               \tag{3}
$$
在固定 $d>0$ 时均有相反方向的常数倍界，常数可依赖 $d$。对定向有符号单槽概率 $p_{b,\sigma}$ 也有 $p_{b,\sigma}\asymp_d\theta_i/v_b$，从而
$|c_b|\le (1-\epsilon_d)\sqrt{s v_b}\,\mu_b$。

## 条件负定性

用[首根概率表](../../../ising-to-o-n/work/phase-diagram/first.md#三首根处的一张概率表)的条件负定性，这里保留槽分辨率，
$$
               D_{bc}\ge0,\qquad
         D[w]\le0\quad\text{若}\quad \mu\cdot w=0.                  \tag{4}
$$
确实有限截断后只保留正荷变量，仍有实稳定性，见[排斥过程的首根正性](exclusion.md#首根处的正性)。沿全一方向的最大根在横向位移下是凸函数，由实稳定多项式齐次化后最大根的凸性，亦见[切向二阶式 (2)](../../../ising-to-o-n/work/dimer-hit/orthogonal.md#同向导数确有切向符号)。在单根处求二次导，切向上的一阶位移为零，故 (4) 成立。完整乘积的首根简单，截断充分大时近旁也只有一根。取极限时可把任意有限表或槽按点合计的有界表先减去相应常数保证正交，再用复紧集收敛。其它点的辅助方差可取充分大，最后按[单点方差](jump.md#任意本点方差)送 $d$ 到零。因此 (4) 可以同时用于 $i$ 处的各单槽和其余点按整点读出的指标。

设 $x,y$ 各表示一槽或一整点，$m_x,m_y$ 表示其 $\mu$ 质量。以格点 $i$ 作参照，取
$$
               w_x=e_x-(m_x/\theta_i)e_i .
$$
这里 $e_i$ 是整点的指示表。$(4)$ 给
$$
 \begin{aligned}
       0\le -D[w_x]
            &=2(m_x/\theta_i)D_{xi}-(m_x/\theta_i)^2D_{ii},\\
       D_{xy}&\le 2(m_y/\theta_i)D_{xi}
                          +2(m_x/\theta_i)D_{yi}.                  \tag{5}
 \end{aligned}
$$
第二式由 $D[w_x,w_y]\le\sqrt{(-D[w_x])(-D[w_y])}$ 展开后用算术几何平均。对两整点作差还有
$$
       D_{ij}\ge\tfrac12\left[(\theta_j/\theta_i)D_{ii}
                              +(\theta_i/\theta_j)D_{jj}\right].
                                                                    \tag{6}
$$

## 只在有限多个槽吸收

先置 $d=0$。由[连通窗](pin.md)及[高阶尾 (4)](dirichlet.md#无辅助方差的尾项)，
$\theta_i\asymp\theta_j$ 于邻点，且 $\mu_b\le C\theta_i/v_b$。按
$$
     U_b=\mu_b+\tfrac12\sum_{j\sim i}J_{ij}D_{bj},\qquad
     \mathcal U=\sum_{b\in\mathcal I_i}U_b
              =\theta_i+\tfrac12\sum_{j\sim i}J_{ij}D_{ij},
$$
由[同址式 (3)–(4)](exclusion.md#同一点的两次差商)，
$$
       D_{bc}=\frac{U_b-U_c}{v_c-v_b}\quad(b,c\in\mathcal I_i,\ b\ne c),
               \qquad
       D_{ii}=\alpha\sum_b U_b/v_b .                                  \tag{7}
$$
代入 (5) 的 $x=b,y=j$ 就有
$$
             U_b\le C\left(D_{bi}+\mathcal U/v_b\right).
$$
对 $b>m$ 求和，取 $m$ 统一充分大，可得
$\sum_{b>m}U_b\le C D_{ii}+\mathcal U/2$。对 $b\le m$ 用 (7)，得到
$$
             \mathcal U\le C D_{ii}.
                                                                    \tag{8}
$$
合用 (6) 即证 (1)。

## 二枚槽的上界

仍取 $d=0$。$D_{bb}=0$，再按[单球面根差和 (3)](jump.md#单球面的微分)，
$$
    D_{bi}=\frac{\alpha}{2v_b}U_b
                             +\sum_{c\ne b}\frac{U_c}{v_b-v_c}.
                                                                    \tag{9}
$$
同一和式的绝对收敛及交换见 (7) 的来源。于是
$$
         U_b\le C\left[
            \frac{D_{ii}}{v_b}
             +\sum_{v_b/2<v_c<v_b}\frac{U_c}{v_b-v_c}\right].
$$
这里 (9) 的对角项可用 $U_b\le\mathcal U$ 及 (8)，$v_c\le v_b/2$ 的项同样处理。又
$$
         \sum_{v_b/2<v_c<v_b}\frac1{v_b-v_c}=o(1)
$$
由根差平方和 $O(1/v_b)$、$\sum 1/v_c<\infty$ 以及 Cauchy 即得。以 $v_b U_b/D_{ii}$ 为归纳量，在固定充分大指标之后右侧的和至多付此前最大值的一半。故 $U_b\le C D_{ii}/v_b$。回到 (9) 亦有 $D_{bi}\le C D_{ii}/v_b$。代入 (5) 的 $x=b,y=c$ 证明 (3)。

对有界正 $d$，用[同号排斥过程 (1)](exclusion.md#同号标签与空槽)传递 (3)。确实
$\sum_{c\ne b} M_{bc}/v_c\le C/v_b$，
在 $v_c\ge v_b/2$ 用总跳率有界，其余用 $M_{bc}\le C/v_b$。在两槽上去掉碰撞项仍保留此界的乘积版本，因此按统一化的 Poisson 级数传递。

下界先在零方差用 (3) 和总和，某个有界指标上的 $\mu_b$ 至少为 $c\theta_i$，某对有界的相异指标上的 $D_{bc}$ 至少为 $c D_{ii}$。固定 $d>0$ 后，有界起点到其它任一指标的一次跳率至少为该处 $1/v_b$ 的固定倍。两粒子时可先移到两个不与起终点相碰的有界中间点，再分别移到终点。总跳率有界，只要求在固定时间内按此顺序跳动且无其它跳跃，概率至少是 $c_d/(v_bv_c)$。对[有符号单槽 (2)](jump.md#结论)，固定起点的至少一个符号也有固定质量，照样可到达两个符号。这证明了 (3) 后的断言。

## 同址微分的谱

令 $R$ 为 (9) 的矩阵，
$$
                R_{bb}=\frac{\alpha}{2v_b},\qquad
                R_{bc}=\frac1{v_b-v_c}\quad(b\ne c).
$$
该矩阵在 $\ell^2$ 上是 Hilbert–Schmidt 算子，由根差平方和直接求和即可。它只有零谱。事实上列向量
$$
              f(z)=\left(\frac{\Phi(z)}{z+v_b}\right)_b
$$
满足 $f'=R f$，由[单槽跳率计算](jump.md#单球面的微分)。它在 $\ell^2$ 中为整函数，且
$\|f(z)\|_2\le C e^{2\sqrt{|z|}}$，
因为每个分量的幂系数均非负，模至多为 $\Phi(|z|)/v_b$。若 $R^{\mathsf T}x=\lambda x$，$\lambda\ne0$，以双线性配对形成 $g(z)=x^{\mathsf T}f(z)$，就有 $g'=\lambda g$。增长界迫使 $g=0$。在 $-v_b$ 读数得 $x_b=0$，与本征向量非零矛盾。紧性给出结论。因此 $(I-tR)^{-1}$ 的算子范数对任一实紧区间一致有界。

另有 $T_{bi}=(R^{\mathsf T}c)_b$，只须用[异号差商](exclusion.md#同一点的两次差商)与 $T_{bb}=\alpha c_b/v_b$，这里 $c$ 是本点空槽率的留数列。两个式子的转置方向不同。

## 立方周期上的最近邻

取 $d=0$，记 $D_0=D_{ii}$，$\Delta=D_{ij}-D_0\ge0$，$\mu_* =1/V$。周期平移使各整点总质量都为 $\mu_*$。由 (4) 对 $w_b$ 与 $e_j-e_i$ 作 Cauchy，
$$
       |D_{bj}-D_{bi}-(\mu_b/\mu_*)\Delta|
                  \le 2\sqrt{(\mu_b/\mu_*)D_{bi}\Delta}.
$$
对槽求和，得 $\sum_b |D_{bj}-D_{bi}|\le\Delta+2\sqrt{D_0\Delta}$。按 (9)，$(RU)_b=D_{bi}$。因此
$$
   \|(I-3\beta R)U\|_2
                \le\mu_*+3\beta(\Delta+2\sqrt{D_0\Delta}).
$$
以有界逆作用再用 (7) 得
$$
        D_0\le C\|U\|_2
                      \le C'(\mu_*+\Delta+\sqrt{D_0\Delta}).
$$
吸收末项即得 (2)。若以 $T$ 更换 $D$，虽也有转置的有界逆，(4) 的条件负定性不再有依据，故不能由相同论证对首根热导数定号。
