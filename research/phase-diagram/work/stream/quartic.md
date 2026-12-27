# 被动场趋零时，两条相界都有统一的幂次上界

研究证明候选，待复核。三维三、四分量。用[统一斜率](graph.md)的两键、单点易面 $u$ 及被动场 $h$，活动场取零。对 $x\ge0$ 置
$$
       b(x)=\min(1,x),\qquad
       \Phi(x)=\int_0^x
                   \frac{b(r)^3}{\log^3(e/b(r))}\,dr .
$$
在零处被积函数取零。记 $A_h$ 为活动有序相界或活动周期磁化率发散相界，两者分别使用。对 $\kappa$ 在任意正紧段、$u$ 在任意非负紧段、$0\le h_1<h_2\le h_0$（$h_0$ 足够小），写 $d_i=A_{h_i}(\kappa,u)-\kappa+u$。则
$$
 \boxed{\begin{aligned}
            0\le\Phi(d_2)-\Phi(d_1)&\le C(h_2-h_1),\\
       0\le A_{h_2}-A_{h_1}&\le C (h_2-h_1)^{1/4}
                                  \log^{3/4}\!\frac{e}{h_2-h_1}.
 \end{aligned}}                                                     \tag{1}
$$
单点势或两键差已有固定正底时，第一式直接给 Lipschitz。两条相界在 $h=0$ 相同，故在小正场下的间距也由第二式控制。

## 逐点沿曲线推送

在有限周期上以 $G=E[P_x\cdot P_y]$，由[被动场导数 (1)](weak.md)和[活动真边比较](cone.md#真响应)的下界，
$$
              0\le-\partial_h G\le
              C [\Phi'(\gamma-\kappa+u)]^{-1}\partial_\gamma G
                         \qquad(\gamma-\kappa+u>0).
$$
给定 $\gamma_1\ge\kappa$ 且 $\gamma_1-\kappa+u>0$，将 $\gamma$ 增加到 $\gamma_2$，取
$$
          \Phi(\gamma_2-\kappa+u)
              =\Phi(\gamma_1-\kappa+u)+ C(h_2-h_1).
$$
在中间参数亦按同式决定 $\gamma$。则每个 $G$ 都不减。常数预先在两条相界的紧范围外再留固定余量选取，必要时只动小段，最后沿相界分段相加。由[严格易面上的周期极限](../track/phase.md#周期极限)，先取周期再取增大盒内的活动平均平方可得
$$
       \mathcal M(\gamma_2,\kappa,u,h_2)
                           \ge\mathcal M(\gamma_1,\kappa,u,h_1).
$$
周期发散则直接相传。先在 $h_1$ 选取严格高于相界的 $\gamma_1$，再令其降至相界，得 (1) 首行。左侧由增大被动场使活动读数不增。$\Phi'$ 非减，故 $\Phi(d_2-d_1)\le\Phi(d_2)-\Phi(d_1)$。再用 $\Phi(x)\asymp x^4/\log^3(e/x)$ 于 $0<x\le1$ 即得第二行。

## 各向同性线上

记 $Q_h=A_h(\kappa,0)-\kappa$。由[固定被动键的发散判据](../track/boundary.md)，在任意正紧段，
$$
 \begin{aligned}
  \kappa\in\mathcal D_N
        &\ \Longrightarrow\quad
          0\le Q_h(\kappa)\le C h^{1/4}\log^{3/4}(e/h),\\
  \kappa\notin\mathcal D_N
        &\ \Longrightarrow\quad
           Q_h(\kappa)\ge Q_0(\kappa)>0 .
 \end{aligned}                                                       \tag{2}
$$
第一行不排除孤立发散点。特别将[两段检验](../approach/gate.md#两段不同的检验)用于任意 $\alpha<b$，其中 $\alpha\in\mathcal D_N$ 而 $b\notin\mathcal D_N$，现在直接有
$$
       \liminf_{h\downarrow0}\frac1{\log(1/h)}
             \int_\alpha^b\frac{(\partial_\kappa A_h-1)_+}
                                        {Q_h}\,d\kappa\ge \tfrac14 .
$$
这里由[实际参数带](torque.md#实际参数带)得 $Q_h\ge h/6$，对绝对连续的相界可直接取对数差。两端若都是零磁化发散点，本页未给相应的有向严格不等式。
