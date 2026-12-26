# 从整段平静到固定截角的回路读数

**条件定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。采用[固定开角输运](local.md)、[三档半径](../fixed/kernel.md#三档半径)及[回路 (1)](loop.md#试验与结论)。在有限臂下界的可和版下，同一张表的平静势值可以由任意足够小的固定物理角试验比较。无需另加未截角直臂的局部费用上界。

## 固定的物理试验

取 $\kappa$ 的有界概率密度紧支于 $(1/2,2)$，时间 $t$ 的 $C_c^1$ 概率密度，独立取样。令
$$
   r=e^{s+t},\qquad R=\kappa r,\qquad
   j(s)=\mathbb E_{\kappa,t}J(R,r),\qquad
   p_a(s)=\mathbb E_{\kappa,t}P_a(R,r),\qquad
   Q_a(s)=j(s)-p_a(s).
$$
可在 $\kappa=1$ 和 $t=0$ 附近任取这样的密度。$Q_a$ 随 $a$ 不减。用[固定的开角表](local.md#固定一列开角)
$$
             v_k=e^{-\lambda k},\quad
             \epsilon_k=\eta v_k^{16},\quad
             M_k(s)=M(s,\epsilon_k),
$$
$\lambda>0$ 固定，$\eta$ 固定充分小。对每个足够大的 $k$，假定某个 $T_k$ 后有
$$
        G_{v_k}(s)\ge-d_k,\qquad d_k>0,\qquad
                      \sum_k d_k<\infty .                          \tag{1}
$$
这里用双标签平均。可取 $T_k$ 不减。由凹性取递减的 $d_k$，例如先在每个尾部用所有较早 $d_l$ 的最小值。若具备[运动表及平带下界](../selection/pulse.md#所需的运动表)，则该文 (8) 给 (1)。

记 $c$ 为[输运的速度](local.md#结论)，取 $D>16\lambda/c$，$L_k\ge (D+1)k+4$，$L_k(d_k+\sqrt{v_k})\to0$，例如取上述线性下限。沿递增的 $k_i$ 及 $s_i\ge T_{k_i}+2L_{k_i}$，只假设
$$
      \sup_{|u|\le L_{k_i}}
           |M_{k_i}(s_i+u)-M_{k_i}(s_i)|\to0,\qquad m_i=M_{k_i}(s_i).
                                                                    \tag{2}
$$
则
$$
 \boxed{\qquad
       \lim_{b\downarrow0}\limsup_i
            \sup_{\,\epsilon_{k_i}\le a\le b}
                            |Q_a(s_i)-2m_i|=0 .
       \qquad}                                                       \tag{3}
$$
特别对所有小的固定角可先送格距。这里没有把上确界放至当前表以下的任意小角。

## 任意较早的一张表

由[固定角比较 (5)](../selection/endpoint.md#只比较固定开角)的沿途积分，对任意固定 $A>0$ 和 $l\le k_i$，
$$
 \sup_{|u|\le A}|M_l(s_i+u)-m_i|
        \le C D\sum_{j\ge l}(d_j+\sqrt{v_j})+o_i(1).
                                                                    \tag{4}
$$
下界直接用角度单调和 (2)。上界从 $s_i+u$ 出发，每长 $D$ 把当前角度从 $\epsilon_j$ 对数线性地降到 $\epsilon_{j+1}$，沿途仍可在[输运 (2)](local.md#结论)中取 $v=v_j$。角导数系数非负，余项每单位时间付 $C\sqrt{v_j}$，主项用 (1)。总长至多 $Dk_i$，末时刻在 (2) 的窗口内。这里的 $o_i(1)$ 对 $l\le k_i$ 一致。

因此只要 $l_i\to\infty,\ l_i\le k_i$，就可以在原中心 $s_i$ 改用第 $l_i$ 张表。由 (4) 其每个固定窗的振幅趋零。再用 (1) 和输运在整窗上积分，有
$$
                  \int_{s_i+I}|G_{v_{l_i}}(t)|\,dt\to0
$$
对任意固定紧段 $I$ 成立。于是[平静窗 (1)](quiet.md#窗口)对任意这样的列成立，中心值仍为 $m_i+o(1)$。

## 全角区间

任取 $\epsilon_{k_i}\le a_i\to0$，取固定 $0<\delta<\min(1,\delta_0)$，$\delta_0$ 为[回路 (1)](loop.md#试验与结论)的阈值。选 $l_i$ 使
$$
       \delta\epsilon_{l_i+1}<a_i\le\delta\epsilon_{l_i}.
$$
于是 $l_i\to\infty,\ l_i\le k_i$。因 $Q_a$ 单调，只须分别用第 $l_i,l_i+1$ 张表和固定倍数 $\delta$。若 $l_i+1>k_i$，也可在第 $l_i$ 张表直接用固定倍数 $\delta e^{-16\lambda}$ 作下端。由上节及回路 (1)，
$$
                \limsup_i |Q_{a_i}(s_i)-2m_i|\le C\delta.
$$
令 $\delta\downarrow0$，任意序列版本即得 (3)。特别，沿同一平静列，
$$
        \lim_{b\downarrow0}\sup_{0<a\le b}
              \limsup_i |p_a(s_i)-p_b(s_i)|=0 .                     \tag{5}
$$
这给出固定物理截角之间的全区间模量。

## 同场端点

若 $Y_{s_i}$ 趋于方差单位的同一磁场律 $P$，则 $j(s_i)$ 有只由 $P$ 决定的极限。逐个固定的物理标签已见[环的精确分割](loop.md#环的精确分割)。说明标签积分所用共同上盖。各个有正距的普通互信息按[曲边区域的极限 (1)](../cofinal/arc.md#结论)在紧标签集上一致有界。否则取到发散列并使标签收敛，物理形状只在极限边界的趋零薄带内变化，同一极限式仍适用，矛盾。每个条件信息用[两处变化的切口 (2)、(3)](../cofinal/cut.md#端点在曲边内部)中的径向切口。先固定充分小的端片半径及缝宽，四个普通读数同样有共同上盖。缝误差只需有界，预读后两项按固定正距用[测后矩形分离](../guard/square.md)，缝可以固定得比端片半径小，分在不同截线上的缝彼此正离。未测的端片用[两端光滑的薄带](rim.md#结论)。所用曲率、横截、各端的距离在标签紧集中有共同余量，故这些上盖均可统一。这给出所需支配。

对两列 $s_i,s_i'$ 分别有 (2)，两列场趋于同一 $P$。只须
$$
           \lim_i[p_b(s_i)-p_b(s_i')]=0
                     \quad\text{沿一列固定 }b\downarrow0              \tag{6}
$$
就有 $M_{k_i}(s_i)-M_{k_i}(s_i')\to0$，直接用 (3) 并先送 $i$。这一步可只在不动场 $P$ 上使用，参见[整段平静的选择](../fixed/order.md#选择定理)。若在每个这样的端点上，固定物理角的压强读数均有只由磁场决定的有限极限，则 (5) 还保证其随后缩角的极限存在且有限，$m_i$ 本身亦有极限。[短弧管的压强比较](../selection/pressure.md)已在 (1)、(2) 下把 (3)、(5) 接到[整半圆差 (9)](../selection/pressure.md#整个半圆读出的两端条件信息)，直接给出同场势值的相同极限，不必再分别假设 (6)。
