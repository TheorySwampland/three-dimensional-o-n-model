# 任意分量的开链经过概率和二阶方向响应

有限铁磁单位球面图，$N\ge3$，沿 $T$ 加非负场 $h_i$，允许点位不同。沿用原单元[逐键响应](../../../ising-to-o-n/work/phase-diagram/tilt.md)的记号，$Y$ 为一根横轴，
$$
 \begin{aligned}
   m_i&=\mu T_i,\qquad K_{ai}=\mu(Y_aY_i),\qquad
   C_{ai}=\operatorname{Cov}(T_a,T_i),\qquad
               B_{ai}=K_{ai}+C_{ai},\quad D_{ai}=K_{ai}-C_{ai},\\
   A_{ij}&=\mu(T_iT_j-Y_iY_j),\qquad H=\partial_{h_a} A_{ij},\\
   U&=\mu(Y_aY_iT_j),\qquad V=\mu(Y_aY_jT_i),\qquad S=U+V.
 \end{aligned}
$$
点 $a,i,j$ 允许重合。以下为研究推导，待复核。

## 结论

令 $R_{ij}=\sqrt{D_{ij}/(m_i m_j)}\le1$，分母为零时取零。则对 $L=B,D$，分别以 $P_B=S+H$、$P_D=S-H$ 记相应读数，
$$
  \boxed{\quad
    \left|P_L-(m_j L_{ai}+m_i L_{aj})\right|
                \le 2 R_{ij}\sqrt{m_i m_j L_{ai} L_{aj}} .
         \quad}                                                     \tag{1}
$$
从而
$$
   \boxed{\begin{aligned}
    |H|&\le S,\qquad 0\le S-H\le m_a A_{ij},\\
    |S-(m_j K_{ai}+m_i K_{aj})|
        &\le 2 R_{ij}\sqrt{m_i m_j K_{ai}K_{aj}} .
   \end{aligned}}                                                    \tag{2}
$$
此处 $U,V$ 各自非负，给定坐标绝对值后用两个独立符号系统即可。原三、四分量的 $S\le m_jK_{ai}+m_iK_{aj}$ 更强，本页的双边界不要求振幅 FKG。特别，
$$
      \left|\operatorname{Cov}(T_a,Y_i^2)\right|
                            \le\frac4N m_i K_{ai} .                  \tag{3}
$$
因为 $A_{ii}=1-N\mu Y_i^2$。

## 两种三阶导数

置 $\zeta=T+\mathrm iY$。用[异号和同号源的稳定逼近](../disorder/probe.md#混合二阶导数的平方根)，在实际场下有
$$
 \begin{aligned}
     |\kappa(\zeta_a,\zeta_i,\zeta_j)|
                         &\le2\sqrt{D_{ai}D_{aj}D_{ij}},\\
     |\kappa(\bar\zeta_a,\zeta_i,\zeta_j)|
                         &\le2\sqrt{B_{ai}B_{aj}D_{ij}}.
 \end{aligned}
$$
确实先取 $p_k=q_k=h_k/2>0$，把 $q_k$ 写成 $1/y_k$ 并乘清分母。三个方向用 $p_a,p_i,p_j$ 或 $y_a,p_i,p_j$。在第二种方向中只有一次 $y_a$ 导数，故都可消去同一个 $q_a^2$ 因子，无论格点是否重合。使用[三阶判别式 (4)](../disorder/stable.md#实稳定多项式的两个局部界)并取极限。最后以连续性允许 $h$ 有零分量。$B,D\ge0$，且 $D_{ij}=m_i m_j-A_{ij}\le m_i m_j$。

将两条式子左侧展开，去掉绝对值后分别为
$$
        H-S+m_jD_{ai}+m_iD_{aj},\qquad
        H+S-m_jB_{ai}-m_iB_{aj}.
$$
这就是 (1)。两种 $P_L$ 非负，故 $|H|\le S$。又 $S-H=m_a A_{ij}-\mu(\zeta_a\zeta_i\zeta_j)$，最后一项非负。两行相加用 Cauchy 和 $B+D=2K$，得 (2)。

## 热响应中接触标记链的部分

给 $m_a>0$，在原单元[带纵标签的图 (6)](../../../ising-to-o-n/work/phase-diagram/tilt.md#三标记链的逐键恒等式)上，以 $L_{ij}$ 计该标签到场腿的链通过边 $ij$ 的次数，$J_{ij}$ 为边强。则
$$
          \mathbb E_a L_{ij}=J_{ij}S/m_a
                 \le 2J_{ij}(m_j K_{ai}+m_i K_{aj})/m_a .
$$
均匀周期模型中 $m_i=M$ 时，变成 $2\beta(K_{ai}+K_{aj})$。还可在实齐场下对 $a$ 求和，
$$
      |\partial_h A_{ij}|\le\sum_a S=2A_{ij}/h,
$$
末式用沿 $TY$ 平面整体旋转分部。对左侧的每个求和项亦有相同的绝对值支配。以上均适用于任意固定有序温度下的逐点撤场，涉及空间求和的两式只在正场使用。

若 $Q=-\operatorname{Cov}(T_a,Y_iY_j)$，则完整的逐键导数仍为 $\partial_{J_{ij}} m_a=H-NQ$。(3) 只处理对角 $i=j$。三、四分量有[原逐键界 (1)](../../../ising-to-o-n/work/phase-diagram/tilt.md#一结论)，这里尚未在一般分量对非对角的 $Q$ 给出同样的估计。
