# 原势的体积和在中间单位只剩有限个外端未知量

**研究推导，待复核。** 在[假定的单位三次点](endframe.md)下工作。仍用 $q=q_0$ 的真实报告及真角，第零层单位。取 $B$ 充分大固定，$H=\lfloor R^B\rfloor$。给定 $f$ 为任一实报告程序，支在固定 $Q_{K R}$ 中，$\|f\|_\infty\le R^{C_f}$，在某个足够大的 $K'>16K$ 上有 $m_{K'R}(f)\le C_f$。允许改用更大的常数 $K'$ 和固定倍的起壁。将程序按有限内部群及立方群平均为 $f^\Gamma$。只须在 $f^\Gamma$ 上取低坐标。

## 积分式

令 $l=\lfloor n/3\rfloor$，以 $Q_t$ 表报告半宽 $t$ 盒。置
$$
   C=Q_{2H},\qquad I=Q_{3H+2l},\qquad
   \Lambda=Q_{8H},\qquad W=\Lambda\setminus C,
   \qquad S_I=\sum_{i\in I}\tau_i U .
$$
记 $\mathcal D_R(f)=q(S_I f)$。有
$$
 \boxed{\qquad
    \mathcal D_R(f)
         = D_R\, c_R(f)+o(1),\qquad
      D_R v=\mathcal D_R(U_v),\quad D_R 1=0 .
       \qquad}                                                     \tag{1}
$$
$U_v$ 为[同一组点程序](portal.md)，$c_R(f)\in V$ 是由下式定出的有界向量，
$$
                  P_V\lambda_H(f^\Gamma-U_{c_R(f)})=0 .             \tag{2}
$$
若 $f$ 是以 $R$ 为单位的固定互离点词 $F$ 的程序，位置在任意固定紧集内，按相同第零层整点就近取值，便有
$$
      c_R(f)\longrightarrow
           \Xi(F)=P_V\left(\text{单位长度下 }F^\Gamma
                             \text{ 的至三球展开系数}\right).        \tag{3}
$$
即在足够大的半径 $k$ 取球向量，将能量 $h$ 分量乘 $k^h$。对 $F$ 为固定互离词的有限线性组合亦然。这里不预设 $D_R$ 一致有界。

## 由同一外圈给出的估计

按 $q_\Lambda$ 抽外圈 $W$，其内按 $q$ 的后验独立抽两份 $y,y'$。因 $H=d^{-o(1)}$，由[混合距离](../analytic/duality.md)，
$$
         \|p_\Lambda-q_\Lambda\|_1\le d^{1-o(1)} .
$$
故除质量至多 $d^{1/2-o(1)}$ 外，两份整盒对数比 $\ell_\Lambda=\log(p_\Lambda/q_\Lambda)$ 同时小于 $d^{1/2}$ 的绝对值门槛。留下的表对子测度每一边都受两份整盒律的两倍支配。

在此表对子测度上对 $p,q$ 各用[地方支配下界 (2)](../trial/bound.md)，交换表对方向再用一次。所需盒及长度 $l$ 的配置同[外圈试验](../trial/color.md)，$l\asymp L^2$，$H$ 远大于 $l$ 的任意固定幂。故每一律的整盒记录对数之差均为
$$
       \sum_{i\in I}\delta\tau_i(\Pi_{3l}F)
                       + O(d^M)
$$
除质量小于 $d^M$ 外，$M$ 可预定充分大。相应两侧自己的 $\Pi$、$F$ 改用半宽 $n$ 再截幅，按[势的层尾](../analytic/commute.md#结论)和所选截幅门槛，在本侧的一阶费用可同样小。因表对同时被两侧支配，转移后仍有该估计。相减并除以 $\gamma_R$，用 $\|S_I\|_\infty\le C H^3R^{o(1)}=d^{-o(1)}$ 在坏集直接付模，得
$$
              q|S_I-E_q[S_I\mid W]|\le d^{1/3}.                    \tag{4}
$$
这里用表对差的条件 Jensen 式。与[两条实际链的局部方向](../analytic/signed.md#同一外圈的两份记录)相比，这一步只用单律试验，未假设原势已有小的局部代表。

## 外端归零的代价

先说明 (2) 的可逆及 (3)。对 $m_{K'R}$ 有界且支在其小内盒的不变程序 $g$，若 $P_V\lambda_Hg=0$、模有固定多项式上盖，按[全带吸收 (3)](interval.md#在外端将可读坐标置零)，
$$
         m_H(g)\le C (R/H)^{3+\zeta}+C_M R^{-M}\|g\|_\infty .
$$
从 $H$ 退回 $K'R$ 的全部低坐标只乘 $(H/R)^{3+o(1)}$，故 $\lambda_{K'R}g\to0$。若 (2) 不可逆，取单位核向量 $v$，将 $g=U_v$ 代入，矛盾。若解无界，则取 $g=(f^\Gamma-U_{c_R(f)})/\|c_R(f)\|$，由 (1) 式[点的代价](portal.md#结论)再次矛盾。于是解有界，直接用未除的差作 $g$，再由[低行极限](decay.md#在同一远壁拆开全部非磁低层)和固定比例的单位换算得 (3)。点词确有所需的起壁一阶上盖，由各自小壁及分离切盒给出。

最后 $E_q[S_I\mid W]$ 是外圈报告的函数，模至多 $C H^3R^{o(1)}$。内部 $g$ 与它的配对可给真角，在 $H$ 壁预测，再用全格预测受自由一阶控制。由 (4)，
$$
     |\mathcal D_R(g)|\le d^{1/3}\|g\|_\infty
                      + C H^3 R^{o(1)} m_H(g)=o(1)
$$
只需 $B\zeta>4+\zeta$，再取 $M$ 足够大。因 $\mathcal D_R(f)=\mathcal D_R(f^\Gamma)$，这给出 (1)。选择外端 $H$ 后对所有固定 $C_f$ 都有效，随 $C_f$ 加大的只是在[不可读部分 (1)](interval.md#中间单位)中可任意预定的次数。
