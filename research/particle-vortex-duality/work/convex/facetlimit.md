# 缩小点阵密度时的热磁局部平衡

**研究定理，推导待复核。** 原 GG 取任意实质量位移 $t$，允许热折点。写 $I$ 为无源全周期的经验率，$r_\pm=P'_\pm(t)$，$\sigma_\pm=c_e^2w_{t\pm}$。采用[局部平衡的记号及次序](equilibrium.md)，包括无荷。对每个固定 $a>0$，用[面积增长的中性点阵](bulk.md#条件和读数)，其极限散度为 $a f$。以下最后再送 $a\downarrow0$。磁均值按 $a$ 缩小，热场经验律保持原物理尺度。

## 联合速率

以 $\Xi_q$ 记带荷正积分除以无荷真空配分，$\Gamma^T_L$ 是只读热场的局部经验测度，$Y_L$ 是单位磁通的长波分布。沿上述两重极限，取速度 $a^2L^3$。则
$$
            (\Gamma^T_L,Y_L/a)
$$
在 $\Xi_q$ 下有开集下界及闭集上界，速率为
$$
    \boxed{\quad
      \mathcal J(\eta,v)=
                     \int_{\mathbb R^3} Q_{\eta_x}^*(v(x))\,dx,
      \qquad
      \begin{gathered}
         \eta(dx,dT)=dx\,\eta_x(dT),\quad\eta_x\in\mathcal D_t
                           \quad\text{几乎处处},\\
         v\in L^2,\qquad\operatorname{div}v=f .
      \end{gathered}
          \quad}                                                   \tag{1}
$$
违反约束时代价无穷。$Q_\eta$ 为[固定热场经验律的条件压强二次项](thermalface.md#结论)，$\mathcal D_t$ 是全部零代价热场边缘。沿用[带一阶矩的位置测度及强缓增拓扑](mosaic.md#位置和读数)。速率凸、子水平集紧。对热场只读热密度 $r(x)$ 时，缩并为
$$
    \boxed{\quad
     \mathcal J_r(r,v)=
            \frac12\int\frac{|v(x)|^2}{\lambda_t(r(x))}\,dx ,
                \qquad r_-\le r(x)\le r_+ ,
          \quad}                                                   \tag{2}
$$
仍要求同一 $v$ 约束。$0/0$ 取零，非零分子除零取无穷。$\lambda_t$ 取[热密度截面](parabola.md#热密度截面)。热密度按局部弱读数，即以连续紧支位置权 $\chi$ 读取
$$
           -\Gamma_L^T[\chi(x)T(\psi)]/(2e),\qquad
                             \psi\in C_c^\infty,\quad\int\psi=1 .
$$
可等价当作局部有限有号测度的含紧支连续测试的弱拓扑。光滑 $\chi$ 时，亦可直接取 $-T_N(\chi(\cdot/L))/(2eL^3)$，由[长波热测试的等价](equilibrium.md#磁窗倾斜下的固定物理读数)对每个固定 $a$ 先替换。

故只读磁场时速率为 $\|v\|_2^2/(2\sigma_+)$，允许无穷。事实上 $\lambda_t(r_+)=\sigma_+$，取整份右真空热场律也达到该值。若速率的下确界有限，除以 $\Xi_q[1]$ 后只需减去下确界即为概率的联合大偏差。特别地 $\sigma_+>0$ 时，令 $v_f$ 为满足散度约束的最小二范数场，则磁边缘的概率速率恰为 $\|v-v_f\|_2^2/(2\sigma_+)$。散度可实现于 $L^2$ 由[原点阵极限](../current/transport.md#结论)保证。

## 紧性及下极限

固定 $a$ 先取[未归一联合大偏差](equilibrium.md#从有限组窗口到联合开集)，把磁场除以 $a$，速度乘以 $a^2$。收缩到热边缘的速率为
$$
     \mathcal J_a(\eta,v)=\min_\nu\,a^{-2}\int I(\nu_x)\,dx ,
       \qquad (\nu_x)_T=\eta_x,\quad B_{\nu_x}=a v(x),
                   \quad\operatorname{div}v=f ,
$$
保留 $L^2$ 条件。此处 $\nu$ 为整份位置核。若一列代价有界且 $a\downarrow0$，则 $\|v\|_2$ 有界，由 $I(\nu_x)\ge|B_{\nu_x}|^2/(2c_e^2)$ 即得。整份核也有[共同紧性](mosaic.md#紧性)，其证明对这部分只用 $\int I$ 的上界。故可再取使 $v$ 弱 $L^2$ 收敛、位置核收敛。整份核极限几乎处处 $I=0$，从而满足 (1) 的热边缘约束，$v$ 满足散度约束。

为避免对位置核要求逐点收敛，取有限份常数 $H_i$、有界 Lipschitz 热柱 $U_i$、非负连续紧支 $\theta_i(x)$，$\sum_i\theta_i\le1$。逐点由变分式有
$$
  \mathcal J_a(\eta,v)
     \ge\sum_i\int\theta_i(x)
              \{H_i\cdot v(x)+\eta_x[U_i]-F_a(0,H_i,U_i)\}\,dx .
$$
按[联合极限](parabola.md#联合极限)取下极限，右端相应常数换成 $\Gamma_t(0,H_i,U_i)$。再取所有测试的上确界，得到 (1)。确实逐点上确界由[热场对偶式 (5)](thermalface.md#二次极限与逆向代价)正是 $Q_{\eta_x}^*(v(x))$，只需一个可数族，因为 $\mathcal D_t\times\mathbb R^3$ 有可数基，逐份被上确界的函数连续。在有界立方以有限个测试分组择优，分组指示卷积同一正光滑核即可保持总和至多一，积分误差按有界性和局部 $L^2$ 趋零。然后依次送测试数和立方至无穷。这也证明 (1) 的下半连续性，紧性用 $\eta_x$ 在共同紧集及 $v$ 在弱 $L^2$ 球内。凸性由同一表示式。

## 上极限与热均值

给定 (1) 有限的一点，对每个 $a$ 用[条件磁率上界 (6)](thermalface.md#二次极限与逆向代价)可选 $\nu_x$ 使
$$
         (\nu_x)_T=\eta_x,\qquad
           B_{\nu_x}=a v(x),\qquad
           I(\nu_x)\le a^2 Q_{\eta_x}^*(v(x)).
$$
说明可测性。把最后的上界视作另一参数 $c$，在 $c\le n$ 的区域，满足上述两个等式及 $I\le c$ 的律落在同一紧集，参数 $(\eta_x,v(x),c)$ 也有共同紧集。约束图闭，按[嵌套紧集选择](equilibrium.md#各处的局部切态)有可测选择。对 $n$ 分层并代入可测的 $c$ 即可。所得核的局部一阶矩由 $\int I$ 控制。于是每个 $a>0$ 已有 $\mathcal J_a\le\mathcal J$ 在该点成立。此式给联合开集下界，上一节的共同紧性和下极限给闭集上界，故得 (1)。

对 (2)，固定 $r\in[r_-,r_+]$。在 $\mathcal D_t$ 的 $r_\eta=r$ 截面上，
$$
     \min_\eta Q_\eta^*(v)
         =\sup_H\big\{H\cdot v-
                        \max_\eta Q_\eta(H)\big\}
         =\frac{|v|^2}{2\lambda_t(r)} .
$$
第一式是对 $v$ 取两次共轭。逐点代价关于 $(\eta,v)$ 联合下半连续且凸，截面紧凸，故左边是闭凸函数，在 $v=0$ 有限。第二式用[截面最大值](thermalface.md#共同极限的热场表示)。在有限代价处极小 $\eta$ 同样用上界参数 $c$ 作可测选择，给出 (2)。此处无需假设某一给定的热边缘为各个方向同时给出最佳二次系数。

## 热磁源与局部选态

固定光滑紧支磁窗 $F$ 和连续紧支实热源 $u$。令 $R_L(u)=-\Gamma_L^T[u(x)T(\psi)]/(2e)$。若 (1) 的下确界有限，上述两重极限给出
$$
 \boxed{\begin{aligned}
    &\lim \frac1{a^2L^3}\log \Xi_q
         \exp\{L^3[a Y_L(F)+a^2 R_L(u)]\}\\
    &=\max_{\substack{\operatorname{div}v=f\\ r_-\le r\le r_+}}
         \left\{\langle F,v\rangle
             +\int \left[u(x)r(x)-\frac{|v(x)|^2}
                                            {2\lambda_t(r(x))}\right]dx
            \right\}.
 \end{aligned}}                                                     \tag{3}
$$
也可将热源换成有限和形式的热柱局部作用，用 (1) 替代 (2)。固定 $a$ 的去尾及变分由[局部压强 (3)](equilibrium.md#磁窗倾斜下的固定物理读数)给出。在位置核的变分中，磁项由 $C_F+\mathcal J_a/4$ 控制，热项由 $C_u+a^2\mathcal J_a$ 控制，后者在热支撑上逐点用线性作用的变分上界。故极大化只需考虑有界代价，用前两节的夹逼即得 (3)，同理归一后速率减去这份源作用、加上 (3)。

当 $u\ge0$ 且 $\sigma_+>0$，(3) 化为
$$
       r_+\int u+\langle F,v_f\rangle
          -\frac{\|v_f\|_2^2}{2\sigma_+}
                   +\frac{\sigma_+}2\|P_T F\|_2^2,\qquad
              v=v_f+\sigma_+ P_T F
$$
且 $v$ 唯一。任一最优解在 $u>0$ 处都需 $r=r_+$。此处不仅有热场边缘，还可得到实际 $\Gamma_L$ 的整份局部热磁联合律趋向 $P_{t+}$。事实上任意有界代价的整份位置核聚点几乎处处 $I=0$，再由[零源端点刚性](selection.md#可微点与热端点)即得。若在支撑于 $u>0$ 的某一连续紧支位置测试上，固定物理局部连续读数与该值相差至少定量，则由共同紧性及下极限，倾斜后有严格正的速率间隔。同一论证在 $P$ 可微时适用于任意 $u$ 及所有位置。此处以宏观位置平均读取微观局部联合律，未指定单个物理位置，也未在一般折点 $u=0$ 时选定单一热相。
