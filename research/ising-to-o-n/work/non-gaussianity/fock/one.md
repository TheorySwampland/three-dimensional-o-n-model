# 弱带报告只留一份秩一二次作用

**研究推导，待复核。** 把[保持一份均值的直线报告](line.md)改为只消耗预定精度。对一个磁窗，所有尚未读到的预测增益都可留给最后一枚标量高斯观测。此前的后验是一份实场加一个正的秩一二次作用，最后一枚观测恰好撤去这份二次作用。用[带外磁窗](../overlap/outside.md)，多质量将迫使同一直线上的两份小实场有不同的远端响应，且这条线的参数距离随可单独预测的带数增长。

## 精度的用法

设 $(X,U)$ 有界，$X\in\mathbb R^n$，$U$ 为中心化实数。预定 $t>0$。存在一份报告 $\mathcal D$，给定它的后验相对原律的密度正比于
$$
   \exp\!\left(b\cdot X-\tfrac t2|X|^2
                      +\tfrac\lambda2 (u\cdot X)^2\right),
           \qquad |u|=1,\qquad 0\le\lambda\le t,\qquad
                    \mathbb E[U\mid\mathcal D]=0.                  \tag{1}
$$
三份参数 $b,\lambda,u$ 都由 $\mathcal D$ 给出。再独立给标准正态噪声 $Z$，令
$$
     Y=\sqrt\lambda\,u\cdot X+Z,\qquad
     h(y)=b+\sqrt\lambda\,yu,\qquad
     P(h)=\mathbb E e^{h\cdot X-t|X|^2/2},\qquad
     F(h)=\frac{\mathbb E[U e^{h\cdot X-t|X|^2/2}]}{P(h)} .
$$
则
$$
 \boxed{\begin{gathered}
      h(Y)\mid X,U\sim\mathcal N(t X,t I),\\
      \Pr\{Y\in dy\mid\mathcal D\}
                   \propto e^{-y^2/2} P(h(y))\,dy,\qquad
      \mathbb E[U\mid\mathcal D,Y]=F(h(Y)).
 \end{gathered}}                                                     \tag{2}
$$
这允许 $U$ 另有 $X$ 以外的变量。最后一行同时适用于任一可积读数，在 $F$ 的分子换读数即可。

### 对所余精度作投影

在[正则化报告](line.md#保持符号均值)的构造中，仍用 $(b_s,R_s)$ 作实场和已用精度，起点为零。设
$$
     A_s=t I-R_s,\quad g_s=\operatorname{Cov}_s(X,U),\qquad
     D_s=A_s-\frac{A_s g_sg_s^\top A_s}{\epsilon+g_s^\top A_sg_s},
       \qquad dR_s=D_s ds,\quad
       db_s=D_s X\,ds+D_s^{1/2}dB_s .
$$
每个有限时间，$t e^{-s}I\preceq A_s\preceq t I$，因 $0\preceq D_s\preceq A_s$。$\epsilon>0$ 时在紧时段 $D_s$ 有正下界。后验仍用该页的指数公式，目标预测鞅的括号率至多 $\epsilon$。因此可在所有紧时段上同时取极限，给出 $\mathbb E_s U=0$，并在含原变量的滤过中保留 $db_s-dR_s X$ 的连续鞅性质与括号 $dR_s$。

在正则化和极限中都有
$$
               \operatorname{tr}dR_s
       \ge \big(\operatorname{tr}A_s-\|A_s\|_{\rm op}\big)ds .
$$
因 $A_s$ 递减到 $A_\infty$ 且左端总量至多 $nt$，$A_\infty$ 至多秩一。$b_s$ 的噪声总括号有界，漂移为 $R_s X$，故 $b_s\to b$。取全部历史为 $\mathcal D$，有限参数的似然连续，得到 (1)，其中 $A_\infty=\lambda uu^\top$，零矩阵时 $u$ 任取。

将 (1) 乘 $\exp(\sqrt\lambda\,y u\cdot X-\lambda(u\cdot X)^2/2)$ 即得 (2) 的后验和标量密度。为得第一行，对 $b-R_\infty X$ 用[补回噪声](line.md#补回一份普通噪声)的指数鞅，其括号 $R_\infty$ 与最后独立噪声的协方差 $\lambda uu^\top$ 合计正好为 $t I$。所以这枚补读同时给出普通完整报告的条件分布。没有在给定 $\mathcal D$ 后声称 $b$ 仍为高斯。

## 多质量要求的标量变化

取[带外窗 (2)](../overlap/outside.md#消掉法向导数)中 $r=1$ 的两侧窗 $U=U_R$，三维最近邻零场，固定有限整数 $N\ge3$，在偶周期磁化率端点先取热力学极限。假设 W，取 $3/2<\rho<2$ 宽二荷纪录的共同子列，磁谱有至少两种质量。写 $m_R^*$ 为该窗在真面上的预测。窗的两份开侧部分在真面上有同一预测，且
$$
        \mathbb E (m_R^*)^2\longrightarrow c_*>0,\qquad
                        \sup_R\mathbb E|U|^4<\infty .
$$
所引稿的初始导数检验对带宽另有要求。以下只用窗的定义和[真预测的方差](../overlap/outside.md#真预测的方差)，不用该导数检验。这个窗的定标极限在真面上对所有线性磁坐标的投影为零。

令
$$
   d=\lfloor R/\log R\rfloor,\qquad l=\lfloor R^\gamma\rfloor,\qquad
        0<\gamma<1,\qquad t_0=(\log R)/l,\qquad M=\log R .
$$
$X$ 是 $S=Q_{\lfloor MR\rfloor}\cap\{|i_1|\le d\}$ 内全部 $\sqrt2 s_i$，模长平方恒为 $2|S|$。把 $S$ 从下到上划成 $k=\lfloor(2d+1)/l\rfloor$ 个互不相交的厚 $l$ 子带 $S_j$，忽略最后剩下的层。写 $u_j$ 为 $u$ 在 $S_j$ 的限制。可以预选一份 $2t_0\le t\le4t_0$，用 (1)–(2) 的报告，给定 $\mathcal D$ 取 $Y,Y'$ 条件独立同律。记 $H=h(Y),H'=h(Y')$，并写 $V_h$ 为原图只加实场 $h\cdot X$ 后的协方差。则
$$
 \boxed{\begin{aligned}
       &\mathbb E[F(H)\mid\mathcal D]=0,\qquad
             \mathbb E F(H)^2\to c_* ,\\
       &\mathbb E\,\lambda V_H(U,u\cdot X)^2\ \longrightarrow\ 0 .
 \end{aligned}}                                                     \tag{3}
$$
这里的 $\lambda$ 及 $u$ 可由报告选择，第二行是 $\partial_y F(h(y))$ 在条件标量律下的平方积分。

存在 $c>0$ 和确定的 $L_R\uparrow\infty$，使以下条件同时成立的概率下极限严格为正。
$$
 \boxed{\begin{gathered}
   |F(H)-F(H')|\ge c,\qquad
      \max_{i\in S}\big(|H_i|+|H_i'|\big)
                 \le C\sqrt{t\log R},\\
   \frac{\lambda}{t}|Y-Y'|^2\,\|u_j\|^2\ge L_R
                    \quad\text{对至少 }(1-o(1))k\text{ 个 } j,\\
   \frac{1}{Y'-Y}\int_Y^{Y'}\lambda V_{h(y)}(u\cdot X,u\cdot X)\,dy
                         =1+o(1) .
 \end{gathered}}                                                     \tag{4}
$$
特别有 $(\lambda/t)|Y-Y'|^2\ge(1-o(1))k L_R$。整个线段上的实场都满足第一行的弱场界。末行沿两次所抽参数的区间作均匀平均，和 (3) 使用的测度不同。

### 末参数导数

普通完整报告 $h=\sqrt s(\sqrt s X+Z_0)$ 中，$Z_0$ 为独立标准高斯列，预测平方均值 $B(s)$ 满足
$$
                  B'(s)=\mathbb E\|V_h(U,X)\|^2
$$
由报告的预测鞅括号即得。对 $s=t_0$，单用任一 $S_j$ 的报告即可将 $m_R^*$ 复原到 $o(1)$ 二次均值误差，对 $j$ 一致。这是[薄带复原 (1)](../onset/noisy.md#平方误差及导数)在各子带中层的应用。各中层离真面至多 $d$，相应单侧窗的两层预测之差的平方范数为 $O(d/R)$，由所引正收缩谱估计得出。两侧窗取平均。带号磁窗向体窗传递及切向截断同[带外窗的结尾](../overlap/outside.md#真预测的方差)。精确知道整条无限带时的预测也和 $m_R^*$ 相差 $o(1)$，故加测其余位置和增加精度都不改该结论。于是 $B(4t_0)-B(2t_0)=o(1)$。在两者之间预选 $t$ 使 $t B'(t)=o(1)$。由 (1)、(2) 及 $\lambda\le t$ 得 (3)。

### 各子带都要付费

由 (3) 及条件独立，$\mathbb E|F(H)-F(H')|^2\to2c_*$，四阶矩一致有界，故 (4) 的响应差有正概率下界。场强界由 (2) 和高斯尾及并集界得出。

给定 $H$，另添独立标准高斯列 $\xi_j$，在 $S_j$ 上用
$$
        W_j=\frac{H|_{S_j}/\sqrt t+\xi_j}{\sqrt2}
$$
作报告。给定原图时它正是 $t/2$ 的普通报告。令 $G_j(W_j)$ 是该报告对 $U$ 的最优预测。由上一段，
$$
    \sup_j \mathbb E|G_j(W_j)-F(H)|^2=o(1).
$$
记 $p_j(H)$ 为固定 $H$ 后，仅按 $\xi_j$ 抽样，左式中两项相差大于 $c/3$ 的概率。在两份 $H,H'$ 上，除去总概率 $o(1)$，至少 $(1-o(1))k$ 个 $j$ 同时有 $p_j(H),p_j(H')\le\epsilon_R$，其中 $\epsilon_R\downarrow0$ 充分慢。只用概率之和的平均，不需对全部位置取最大。

在响应差至少 $c$ 时，对每个这样的 $j$，$G_j$ 可将两个高斯试验区分到等先验误差至多 $\epsilon_R$。将输入同乘 $\sqrt2$ 后，噪声为标准高斯，两均值的距离为 $\sqrt{\lambda/t}\,|Y-Y'|\,\|u_j\|$。等先验最小误差是 $\Phi$ 在负半个距离处的值。因此可取 $L_R=4[\Phi^{-1}(\epsilon_R)]^2$，证明中间一行。

### 一维条件密度

以 $p$ 表 (2) 给出的条件密度，写 $r(y)=(\log p)'(y)$。逐份报告有
$$
         r(y)=\sqrt\lambda\, \mathbb E_{h(y)}(u\cdot X)-y,\qquad
         r'(y)=\lambda V_{h(y)}(u\cdot X,u\cdot X)-1 .
$$
由 $Y=\sqrt\lambda u\cdot X+Z$，$r(Y)=-\mathbb E[Z\mid\mathcal D,Y]$，故二次均值至多一。$r(Y')$ 同样如此。除 $o(1)$ 概率外，两者模都至多 $k^{1/4}$。在上一段的事件上 $|Y-Y'|\ge\sqrt{kL_R/2}$，积分 $r'$ 得 (4) 末行。

所以若能在这类报告中把条件标量律的 Poincaré 常数依概率控制在有界范围，即与 (3) 和四阶矩一致有界冲突。更弱地，只须排除 (4) 中同时发生的实场响应变化和方向方差等式。此处 $u$ 允许有号且随报告变化，尚不能用预定非负窗的秩一倾斜比较排除。
