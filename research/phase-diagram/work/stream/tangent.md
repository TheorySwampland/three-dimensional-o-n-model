# 各向同性无序开带上若任意小减键都打开磁化

研究推导，待复核。三、四分量。用[实际参数](cone.md)中的 $\gamma,\kappa$ 为活动、被动普通键，$u|P|^2$ 为单点易面，$h Z$ 为被动实场，$\mathcal M$ 是活动磁化。设 $I$ 为各向同性 $m_*=0$ 的开区间。下面首先不作磁化率假设。

## 两种情况要分开

* 若 $\beta\in I$ 不在 $\mathcal D_N$ 中，则在其周围有实际的非零宽度易面无序区。确实各向同性 $S_L(0)$ 一致有界，[被动场比较](torque.md#保留被动场和撤去被动场)可直接用 $h=0$，得到 $\mathcal M(\beta+s,\beta,0,0)=0$ 对充分小的 $s>0$ 成立。对左邻的被动减键也可用[可和处的邻域](../disorder/thermal.md)中各向同性的统一上界，再从相应较小的温度开始。该结论本身不提供一个发散点。
* 若 $\beta$ 是 $I\cap\mathcal D_N$ 的右侧聚点，并且这些靠右的发散点都不允许任何正的被动减键后仍无序，则 $\mathcal M(\beta+s,\beta,0,0)>0$ 对每个小 $s>0$ 成立。只需取 $\beta<\alpha<\beta+s$ 的这种点，在 $\alpha$ 把被动强度降到 $\beta$，再用活动增键单调性。因而由[两种扰动 (2)](cone.md#在各条参数路线上读出磁化)，$\mathcal M(\beta,\beta,u,0)>0$ 对每个 $u>0$ 成立。这也适用四分量，不需要被动反向比较在 $h=0$ 一致。

下文取一种较强的反设，即 $I$ 内**每个点**的任意小被动减键都给正的活动磁化。由第一条必有 $I\subset\mathcal D_N$，由第二条每个点的任意小活动增键或真实单点易面也都给正磁化。没有从仅仅 $m_*=0$ 推出这份反设。

## 真实被动场边界

取任意闭子段 $J\Subset I$。对 $\kappa\in J$、$h\ge0$ 记
$$
           A_h(\kappa)=\inf\{\gamma\ge\kappa:
                                  \mathcal M(\gamma,\kappa,0,h)>0\}.
$$
对充分小的 $h>0$ 有
$$
 \begin{aligned}
       A_h(\kappa)&=\kappa+o(1)\quad \text{在 }J\text{ 上一致},\\
       A_h(\kappa)-\kappa&\ge c h/m_\kappa(h)
                       \ge c_d h^{1-1/d},\qquad d>135/7 ,\\
  c(\kappa_2-\kappa_1)&\le A_h(\kappa_2)-A_h(\kappa_1)
                \le C D(h)(\kappa_2-\kappa_1)
                           \qquad(\kappa_1<\kappa_2,\ \kappa_i\in J),
 \end{aligned}                                                     \tag{1}
$$
其中 $m_\kappa(h)$ 是各向同性的正场均值，$D(h)=1$ 于三分量，四分量取
$\log(e/h)/\log(2+\log(e/h))$。此外[场方向的两侧界 (5)](front.md#被动场的有序边界)在此段也一致。

首行先由逐点[右邻撤场](front.md)得到，$\kappa$ 的单调性与极限连续给一致收敛，亦可用有限网格夹逼。第二行是[被动场的下界](torque.md#实际参数带)。第三行由[两侧响应](cone.md#真响应)及[正场反向](response.md)作直线比较。从低 $\kappa$ 的任一无序点出发，按小斜率增 $\gamma$ 同时增 $\kappa$，只要 $\gamma\ge\kappa$，终点仍无序。若斜率过小使直线离开允许区域，其所给下界已由 $A_h(\kappa_2)\ge\kappa_2$ 保证。反向从高 $\kappa$ 的无序点起步，以大斜率 $C D(h)$ 降 $\gamma$，同理。也可以对小增量逐段应用，费用在[由零场平方读出磁化](cone.md#在各条参数路线上读出磁化)时保留严格余量。

对任意 $\psi\in C_c^1(J^\circ)$，因此有
$$
       \lim_{h\downarrow0}\int_J\psi(\kappa)
                      [\partial_\kappa A_h(\kappa)-1]\,d\kappa=0 .
$$
这只是积分意义的边界斜率，未推出逐点相切。对任意固定 $q>0$ 足够小，$m_q=\inf_{\kappa\in J}\mathcal M(\kappa+q/2,\kappa,0,0)>0$，因为可按长度 $q/4$ 的有限个小段分别用左端加 $q/2$ 的活动键和右端的被动键作下界。若 $A_h(\kappa)>\kappa+q$，则由[撤场幂界 (2)](modulus.md#结论)
$$
                q\,m_q^6\le C h m_\kappa(h)\,L(h m_\kappa(h)).
$$
因此该边界趋零的快慢也受实际的弱易面有序下界约束。

## 四分量孤立点上的反向余量

若只在单个 $\beta$ 知 $\mathcal M(\beta,\beta,u_*,0)=0$，$u_*>0$，四分量还有
$$
             \mathcal M(\beta,\beta-q,0,0)
                    \le C\exp[-c q^{-1}\log(1/q)]
                                  \qquad(0<q\ll1).                   \tag{2}
$$
确实保留被动场 $h=\exp[-\epsilon q^{-1}\log(1/q)]$，从 $\gamma=\kappa=\beta$、单点势 $u_*$ 的无序点出发，用[反向导数 (1)](response.md)把 $\kappa$ 降到 $\beta-q$，同时下调 $u$，只花 $C q D(h)$ 的势。取 $\epsilon$ 充分小，费用小于 $u_*/2$，余量可支付一个固定的活动增键，见[活动与单点易面 (2)](cone.md#在各条参数路线上读出磁化)。因此能用[幂次撤场 (2)](modulus.md#结论)，其 $B\le h$，得到本式。三分量无需此余量，直接得固定零区间。这里仍未由四分量的单点易面无序排除一个平坦的减键有序起点。
