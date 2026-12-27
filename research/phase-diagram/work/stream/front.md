# 被动场为正时的活动有序边界与撤场

研究推导，待复核。用[实际平面参数](cone.md)的 $\mathcal M(\gamma,\kappa,u,h)$，$\gamma\ge\kappa>0$，$u\ge0$，三、四分量。$h$ 为被动场，活动场已撤去。键强在固定正紧段，$u$ 有固定上界。以下提供从各向同性无序点出发、没有先设减键仍无序时的另一类真实参数。

## 已有活动磁化时的定量撤场

取 $0<h\le1$，$\gamma_0<\gamma_1$，$\gamma_0\ge\kappa$，$\Delta=\gamma_1-\gamma_0$。对每个整数 $l\ge2$ 有
$$
 \boxed{\quad
   \mathcal M(\gamma_0,\kappa,u,0)^2
       \le \mathcal M(\gamma_1,\kappa,u,h)^2
                    +C/l+(h/\Delta)e^{C l\log(2l)} .
         \quad}                                                     \tag{1}
$$
因此只需向右挪任意小的活动键增量，弱轴实场下降至零时就保留左端的全部磁化。这个结论不要求对原点或移动后参数的压强作可微性假设。

先在有限周期，$D$ 为边长 $l$ 的立方体，$\bar P_D$ 为活动平均。用[实际平面传递](transfer.md#另一方向只需在一小段被动键上平均)及[带场的改动](cone.md#在各条参数路线上读出磁化)，沿 $\gamma$ 在 $[\gamma_0,\gamma_1]$ 平均，有
$$
   \mathcal M(\gamma_0,\kappa,u,0)^2
         \le\liminf_{L\to\infty}
            \frac1\Delta\int_{\gamma_0}^{\gamma_1} E_0|\bar P_D|^2\,d\gamma .
                                                                    \tag{2}
$$
确实先加一小活动场，用活动增键单调性及压强割线下估，再用该文固定局部测试的平均撤场。被动场 $h$ 下则由零模的压强上界与两根活动坐标红外界，
$$
     \limsup_{L\to\infty}\frac1\Delta
          \int_{\gamma_0}^{\gamma_1} E_h|\bar P_D|^2\,d\gamma
          \le\mathcal M(\gamma_1,\kappa,u,h)^2+C/l .
$$
此处 $E_h$ 只带被动实场。

还需相减。对 $x,y\in D$，取两点间一条至多 $3l$ 的简单格路 $P$，用
$F=\exp(h\sum_{v\notin P} Z_v)$
作被动块的非负级数。无被动场的图上，[局部中性替换](../enhancement/word.md#对次数求和)或[一根实轴的替换](../loading/triple.md#一个任意中性读数)给任一 $o\in P$
$$
   0\le-\frac{\operatorname{Cov}_0(F,T_{xy})}{E_0 F}
          \le e^{C l\log(2+k+l)}
                    \frac{-\operatorname{Cov}_0(F,a_o)}{E_0 F}
                 +e^{C l}2^{-k}.                                   \tag{3}
$$
说明常数及被动插入。四分量时 $F$ 取第二块的反向半差。三分量时逐单项展开 $F$，按[实号记号](../loading/sign.md#一个符号怎样入球)固定 $\delta$，若全部被动外腿位置的 $\delta$ 乘积为一则反向半差只取奇数个 $\epsilon$，否则只取偶数个。系数均非负，$\sigma$ 保留，结合原有被动普通边仍使待修的活动号集为偶集。$T_{xy}^-$ 到 $(a_o)^-$ 只沿 $P$ 在活动实角写和差，再加各边一对平方，需至多 $C l$ 个新因子，所有选择数至多 $e^{C l}$。路径附近原次数至多 $k$ 时，沿[半径内移](../enhancement/word.md#半径积分的费用)选比例 $1/(2+k+l)$，共同因子数 $O(k)$，新半径、Jacobian 及阶乘只花 $(2+k+l)^{C l}$。原单点势密度比再付 $e^{C l}$。高次数项将触路作用乘二，在有场和无场两个原积分中都只改固定倍 $l$ 条边，正如[不取外场上确界的截断](transfer.md#另一方向只需在一小段被动键上平均)。取 $k$ 为充分大倍数的 $l$，余量至多 $e^{-l}$。

加回路径上被动场至多花 $C h l$ 的期望误差，由沿途各格点场导数有固定上界。其次
$$
          0\le E_0 a_o-E_h a_o
             \le C\partial_\gamma[p_L(0)-p_L(h)] .
$$
确实给定表后活动角律相同，被动场的配分比随 $a$ 递减。用活动边条件点积支付半径平方，和[真响应 (1)](cone.md#真响应)相同。故该项对 $\gamma$ 的积分至多 $C h$。对 (3) 平均，再对 $x,y$ 平均，得到 (1)。

## 被动场的有序边界

固定 $\kappa=\beta$，$u=0$，假设 $m_*(\beta)=0$。只在如下另一种情形讨论有序边界
$$
             \mathcal M(\beta+q,\beta,0,0)>0
                            \quad\text{对一切小 } q>0.             \tag{4}
$$
在三分量，这由每个小被动减键均有序推出，见[三种扰动](cone.md#在各条参数路线上读出磁化)。四分量时也可直接用每个小单点易面有序。取 $q_0>0$ 小，置
$$
   Q(h)=\inf\{q\in[0,q_0]:
                   \mathcal M(\beta+q,\beta,0,h)>0\} .
$$
则对所有充分小的 $h>0$，都有 $0<Q(h)<q_0$，且
$$
 \boxed{\begin{aligned}
        Q(0+)&=0,\qquad Q(h)\ge c/S(h),\\
        c(h_2^2-h_1^2)&\le Q(h_2)-Q(h_1)
                               \le C\log(h_2/h_1)
                       \qquad(0<h_1<h_2\ll1).
 \end{aligned}}                                                     \tag{5}
$$
$S(h)$ 是 $\beta$ 的各向同性真实横向磁化率。第一行由[被动场带 (1)](torque.md#实际参数带)及 (1)，后者对任意固定 $0<q<q_0$ 可取 $\gamma_0=\beta+q/2,\gamma_1=\beta+q$，先令 $h\downarrow0$ 再送 $l\to\infty$。第二行用[两侧真响应](cone.md#真响应)和[被动场正时的反向](response.md)。增加场时以速度 $dq/d(h^2)=c$ 增键，$c$ 充分小则 $g$ 至多乘 $e^{C\Delta q}$，故起点无序时终点仍无序。反向从高场下降同时以 $-dq=C\,|dh|/h$ 减键，$C$ 充分大则 $g$ 不增。均可由[活动参数平均](cone.md#在各条参数路线上读出磁化)给起讫点留严格余量，之后对无序段取上确界。若后者扣量大于现有 $q$，上界已自动成立。因而 $Q$ 在每个小正场附近局部双 Lipschitz。

当 $\beta=\beta_*$，还可取[被动场的二荷比较](packet.md#以二荷比扩大无序参数)，令 $u'=4(Q(h)+h)$，有
$$
           Q(h)\Theta(u')\,S(h)\ge c .
$$
因实际超过 $Q(h)$ 且趋近它的参数不满足该文 (3) 的充分条件。若 $\Theta(u')\to0$ 就必有 $Q(h) S(h)\to\infty$。这里 (4) 只是假设，(5) 不排除正场边界趋近于各向同性零场线。
