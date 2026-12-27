# 零磁化发散点有任意弱易面有序时，正场边界的几何检验

研究推导，待复核。取[磁化剖面](profile.md)的三、四分量记号，$Q_h(\kappa)=A_h(\kappa)-\kappa$，$h$ 为施于被动轴 $Z$ 的常实场。以下的 $\mathcal D_N$ 只指各向同性偶周期磁化率无界集合，不假设它连通。条件假设是
$$
    \alpha\in\mathcal D_N,\quad 0<q<\alpha
             \quad\Longrightarrow\quad
                       \mathcal M(\alpha,\alpha-q,0,0)>0 .          \tag{A}
$$
对每点只要求所有充分小的 $q>0$ 也一样，由被动键单调性。本文不证明 (A)。通过在各向同性线上向左稍移起点，四分量也不需要在零被动场上反向比较两个普通键。

## 左侧与右侧

* 对任意 $\kappa>0$，若 $\kappa\notin\mathcal D_N$，则 $Q_0(\kappa)>0$。若 $Q_0(\kappa)=0$，则 $\kappa\in\mathcal D_N$。这是[可和附近的直接比较](../stream/torque.md#保留被动场和撤去被动场)。
* 若 $\alpha\in\mathcal D_N$，则
$$
       \limsup_{h\downarrow0} Q_h(\alpha-\delta)\le\delta
                       \qquad(0<\delta<\alpha).                    \tag{1}
$$
由 (A)，活动强度取 $\alpha$、被动强度取 $\alpha-\delta$ 时零场有序。再任意增加一小段活动强度，由[撤场 (1)](../stream/front.md#已有活动磁化时的定量撤场)知小被动实场下仍有序。送增量至零得 (1)。
* 若 $\kappa$ 是 $\mathcal D_N$ 的右聚点，则 $Q_0(\kappa)=0$，$Q_h(\kappa)\downarrow0$。确实任取 $s>0$，取 $\alpha\in\mathcal D_N\cap(\kappa,\kappa+s/2)$，先用 (A)，再用同一个撤场比较。
* 若 $m_*(\kappa)>0$，则 $Q_h(\kappa)=O_\kappa(h)$。若 $m_*(\kappa)=0$，则 $Q_h(\kappa)\ge c_d h^{1-1/d}$，$d>135/7$。见[真实斜率 (2)](profile.md#在斜率零附近读方向)。两式均不用 (A)。

对任一固定正紧区间 $J$，所有小 $h>0$ 上 $Q_h$ 有有限的一致上界。事实上取比 $\sup J$ 严格大的低温有序点 $b$，用 (A) 与 (1) 于 $\kappa=\sup J$ 即得，亦可直接由被动键单调性及 $m_*(b)>0$ 后按同样撤场。$A_h$ 在 $J$ 上绝对连续，且
$$
 c\le \partial_\kappa A_h\le
             \begin{cases}
              C,&N=3,\\
              C\log(e/h)/\log(2+\log(e/h)),&N=4
             \end{cases}\quad\text{几乎处处}.                      \tag{2}
$$
沿用[两侧斜率](../stream/tangent.md#真实被动场边界)中同一证明。该处的局部反设只用来保证有界边界，此处已另行得到。$Q_h$ 非零下界在有序段也有 $h/6$，由[实场比较](../stream/torque.md#实际参数带)与 $m_\kappa(h)\le1$。$Q_h$ 在 $h$ 上单调，由给定表后的主动被动反向比较。

## 两段不同的检验

记 $d>135/7$ 固定，沿任何 $h\downarrow0$ 都有下列必要条件。设 $a<b$，定义
$$
      \mathcal P_h[a,b]=\int_a^b
             \frac{(\partial_\kappa A_h-1)_+}{Q_h}\,d\kappa .
$$

一、若 $m_*(a)>0=m_*(b)$，则
$$
         \liminf_{h\downarrow0}\frac{\mathcal P_h[a,b]}{\log(1/h)}
                                                \ge 1/d.            \tag{3}
$$
确实正部积分支付 $\log Q_h(b)-\log Q_h(a)$。在 $h^{1-\epsilon}\le Q_h\le h^{1-1/d+\epsilon}$ 上保留下界 $1/d-2\epsilon$，$0<\epsilon<1/(2d)$，这是对截断对数求导。此检验不要求 $a$ 接近退序端点。

二、若 $\alpha\in\mathcal D_N$ 而 $b>\alpha$ 不在 $\mathcal D_N$，则对每个 $a<\alpha$ 有
$$
                  \lim_{h\downarrow0}\mathcal P_h[a,b]=\infty .      \tag{4}
$$
固定 $\delta<\alpha-a$，由 (1) 及 $h$ 方向单调，起点 $\alpha-\delta$ 的上极限至多 $\delta$，终点 $b$ 的下界 $Q_0(b)>0$。仍用对数差，最后令 $\delta\downarrow0$。由此若在**每个紧段**有 $\liminf_{h\downarrow0}\mathcal P_h<\infty$，则 (A) 下既无有序退去，亦无发散集内部或右邻的可和点。若首个发散点与首个有序点仍不相同，余下的必是一个开区间，其上处处发散且零磁化。

## 一个同时覆盖全部情形的充分条件

任取 $0<a<\beta_*<b$。若有 $0<\eta<1$、$c,C>0$、非负函数 $w_h$ 且 $\sup_h\int_a^b w_h<\infty$，对某列 $h\downarrow0$ 满足
$$
   \boxed{\qquad
      \partial_\kappa A_h-1
                 \le w_h Q_h-c Q_h^{1-\eta}
             \quad\text{几乎处处于 }\ C h<Q_h<1 ,
       \qquad}                                                     \tag{5}
$$
则 $a<\beta_*<\beta\le b$ 必有 $m_*(\beta)>0$。上阈值一可以换成任意小的固定正数。这里 (5) 是实质性未证条件。

确实固定 $\beta>\beta_*$，在 $\kappa_0=\beta_*-\delta$ 由 (1) 对充分小 $h$ 取 $Q_h(\kappa_0)\le2\delta$。写 $Y=Q_h^\eta$，$W(\kappa)=\eta\int_{\kappa_0}^\kappa w_h$。在所给范围有
$$
                      (Y e^{-W})'\le -c\eta e^{-W}.
$$
$W$ 有固定上界。先选 $\delta>0$ 足够小，使初值乘 $e^{\sup W}$ 仍低于上阈值，且负导数在 $\beta-\beta_*$ 的距离内可支付整个初值。若此前未落入 $Q_h\le Ch$ 就矛盾。首次落入后，在每个重新离开的开分支仍有 $Y e^{-W}$ 递减，故 $Q_h(\beta)\le C' h$。由[真实斜率](profile.md)即得所述结果。若 (5) 在任意这样的紧段上成立，便完成 (A) 下的原温度右侧有序断言。
