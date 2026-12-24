# 两份强度不同时单侧分支的权

**研究推导，待复核。** 在[强度分配](../center/bridge.md)中沿用其坐标、两份边强、$A_s,Z,p_s,w_{ij,s}$ 的记号。普通边按两向各付 $c_{ij}=\beta_{ij}r_i r_j/2$，第一份拿其中比例 $s$，第二份拿 $1-s$，场腿始终各拿一半。固定平面外投影 $V$，记 $m_i=\langle\cos\theta_i\rangle$。取 $0<s<1$，写 $b'=b-\delta_i+\delta_j$，$B'=b+\delta_j$，
$$
       d^s_{ij}(b)=\frac{A_s(B')A_s(B'-\delta_i-\delta_j)}
                           {A_s(b)A_s(b')}.
$$
这是对 $B'$ 的[两条开迹分别达到场的概率](field-switch.md#两种端点接法)。约定总和为负的系数取零。取 $\beta_{ij}>0$。则
$$
  \boxed{\quad
     \sum_b w_{ij,s}(b)\,d^s_{ij}(b)
          \le c_{ij}\sqrt{m_i m_j}\sqrt{1+1/(s c_{ij})} .
  \quad}                                                            \tag{1}
$$
因此对边强有界的图，再按 $V$ 的真实边缘平均后，上界为
$$
       C s^{-1/2}\sqrt{\mathbb E X_i\,\mathbb E X_j}.
$$
这里 $X_i=r_i\cos\theta_i$。上界在积分 $0<s<1$ 时仍有限。与[双侧几何平均 (3)](../center/bridge.md#删腿的表示及两侧同时读数)相比，磁化只剩一次，左边用耗散所用的同一侧权。下文要求场腿系数正，部分为零而至少一处为正时，所有普通边正强度连通，令场系数取正值逼近即可。

## 一条有向边的条件均值

在第一份中将普通边按每个方向展开，写 $n_{ij}$ 为 $i$ 到 $j$ 的非负 Taylor 重数。其给定次数后的均值为
$$
              \mathbb E_{s,b} n_{ij}=s c_{ij}\,\frac{A_s(b')}{A_s(b)} .
$$
当 $\sum b_l\ge1$ 时，
$$
           0\le \mathbb E_{s,b} n_{ij}
                -\mathbb E_{s,b-\delta_i} n_{ij}\le1.               \tag{2}
$$
这用[单星交错](moment.md#一条邻边的条件赋值)的同一证明，只把分出的变量放在从 $i$ 到 $j$ 的一个方向。具体地，将指数写成 $M$ 份一次因子的极限，清除负幂后这个方向的因子为 $z_j+(s c_{ij}/M)z_i$，其中选择 $z_i$ 的次数就是 $n_{ij}$。其余因子不改，把每个场因子齐次化到相同的一个辅助变量。只将上述一组因子的 $z_i$ 改成另一个变量，取定所有异于 $i$ 的点次数，保留辅助变量。于是辅助次数下降一恰对应从 $b-\delta_i$ 变成 $b$。该页的有理式分解把下降前的 $n_{ij}$ 律表示为下降后分布及其删去一个 Bernoulli 因子的分布的混合。这给 (2)，从多项式取极限可直接用各向 Taylor 权乘一次重数的可和性。这里控制单方向的非负数，无须两向重数的联合单调耦合。

## 一次移荷

在 $p_s$ 下写
$$
    F=\frac{A_s(b+\delta_j)}{A_s(b)},\qquad
    G=\frac{A_s(b-\delta_i)}{A_s(b)},\qquad
    R=\frac{A_s(b')}{A_s(b)}.
$$
直接配角得到 $\mathbb EF=m_j$、$\mathbb EG=m_i$。又有
$$
        FG=R d^s_{ij}(b)\le R,\qquad
         \sum_b w_{ij,s}(b)d^s_{ij}(b)=c_{ij}\mathbb E(FG).
$$
由 (2) 先在 $G>0$ 处放大 $R$，再约去 $A_s(b-\delta_i)$，得
$$
 \begin{aligned}
    \mathbb E(GR)
       &\le \frac1Z\sum_b A_{1-s}(b) A_s(b-2\delta_i+\delta_j)
                         +\frac{m_i}{s c_{ij}}\\
       &=\langle\cos(2\theta_i-\theta_j)\rangle
                       +\frac{m_i}{s c_{ij}}
       \le m_i\left(1+\frac1{s c_{ij}}\right).
 \end{aligned}
$$
最后一步为[带荷三角比较](../../../ising-to-o-n/work/infrared/charged.md#条件下界)，将场接到共同鬼点 $g$，背景取 $i-j$，两增量取 $j-i,i-g$。所得上界实际是 $m_i\langle\cos(\theta_i-\theta_j)\rangle$。由 $FG\le\sqrt{FGR}$ 与 Cauchy 得 (1)。将 $c_{ij}$ 代入并用 $r_i,r_j\le1$，再对 $V$ 用 Cauchy，得到恢复平面外投影后的结论。

## 全部普通边都在第一份时

在 $s=1$ 有更强的
$$
                  \boxed{\qquad
                    \sum_b w_{ij,1}(b)d^1_{ij}(b)
                                  \le c_{ij} m_i m_j .
                  \qquad}                                         \tag{3}
$$
恢复平面外投影以前，此式与 $s=1/2$ 的[同号荷上界](../center/bridge.md#删腿的表示及两侧同时读数)一致。恢复后给 $\tfrac12\beta_{ij}\mathbb E[(r_i m_i)(r_j m_j)]$，不把条件磁化乘积的期望当成无条件期望的乘积。

此时 $A_{1-s}(b)$ 只在 $b\ge0$ 有质量，$b$ 是第二份的场重数。把普通边全部按两个方向作 Taylor 展开，把第一份场重数 $k^+$ 指向鬼点，第二份 $k^-$ 由鬼点出发。普通流在物理点散度加上 $k^+-k^-$ 为零。于是 $p_1(b)$ 是这张真空有向流中 $k^-$ 的律，而 $p_1(b)G(b)/m_i$ 是把总散度换为 $-\delta_i$ 后的 $k^-$ 律。

后一张表逐坐标随机支配前者。事实上独立抽一份带源流和一份真空，取差方向，只在物理点作均匀配对。给 $i$ 添一枚出腿，唯一连到此腿的开迹必从鬼点而来。只在差方向反转它，按[开迹换层](field-switch.md#合并两份赋值)即交换两份散度。这次两份都有双向场边，各自原方向仍保留，所用权完全相同。看反转前后第一份的 $k^-$。若开迹在鬼点处使用第一份的 $k^-$，反转后少一枚。若使用第二份的 $k^+$，反转后第一份多一枚 $k^+$，$k^-$ 不变。这就给出所需的概率耦合。

而 $F=A_1(b+\delta_j)/A_1(b)$ 由[同号比较](shift.md#有限角系数的相邻比较)随每个 $b_l$ 增大而不增。按上述两个边缘比较 $F$ 的均值，便有 $\mathbb E(FG)\le m_i\mathbb EF=m_i m_j$，得 (3)。以任意逐项非负的整数表 $q$ 代替 $\delta_i$，同时反转从鬼点走到全部指定出腿的开迹，同一耦合使 $k^-$ 逐坐标下降，下降的总数至多为 $\sum_iq_i$。

这一步不能直接用于 $1/2<s<1$，因为读出的 $b$ 还含一部分普通边的散度。只换层一条开迹后，这些被读取的普通边副本不必组成连续的一段，净次数在中间点可以同时有正负两种改变。
