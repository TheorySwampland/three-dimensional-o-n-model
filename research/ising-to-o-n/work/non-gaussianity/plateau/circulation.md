# 正反预测差给出平稳的振幅运动

**研究推导，待复核。** 本页把[同点差](split.md)写成无散度流。先在任意色数分拆上加强该页 (7) 的下界。再用两根各自独立的实轴，把[单向振幅运动](../skew/flow.md)改成任意固定有限 $N\ge3$ 的全时平稳运动。速度有正负两种方向，时间上累积的全变差仍满足[临界二阶能量的消失](energy.md#带号速度的全变差)。

## 固定图上的守恒

取有限图及非负磁窗 $0\le g\le f$。采用[两组条件二点](split.md#两组条件二点)的 $q,\mu$。两块中各取一根实轴 $X,Y$，均乘 $\sqrt2$。定义
$$
  A_i(l)=\widehat{X_i X(l)},\quad B_i(l)=\widehat{Y_iY(l)},\qquad
  \gamma_i=A_i(g)B_i(f)-A_i(f)B_i(g) .
$$
帽号为给定整个 $q$ 表的条件平均，$X(l)=\sum_i l_iX_i$。所以 $\gamma_i=a_i b_i D_i$ 恰为两份预测的带权同点差。取 $J=X(g)Y(f)-X(f)Y(g)$，也有
$$
                   \gamma_i=\widehat{X_i Y_i J}.
$$
$\dot q_i=\gamma_i(q)$ 保持 $\mu$。确实对全图同时取 $\mathcal R X_i=Y_i,\ \mathcal RY_i=-X_i$，有 $\mathcal R q_i=X_iY_i$ 及 $\mathcal RJ=0$。对光滑测试 $F(q)$，
$$
      \int\sum_i \gamma_i \partial_iF\,d\mu
                         =\mathbb E\mathcal R(JF)=0.                \tag{1}
$$
有限图上，两组条件配分及加入本组两腿后的积分都是实际半径平方的光滑函数，因角平均只留各处的偶次，幂级数在紧集绝对收敛。分母在整个闭立方体严格正。$A_i$ 含 $q_i$ 因子，$B_i$ 含 $1-q_i$ 因子，所以流有全时解。对任意固定时间，(1) 的 $F$ 可先与流复合，即证不变性。

还可改成分别给定所有轴的平方表 $q_i^a=(s_i^a)^2$。这里只指各轴分别记录，平方表的联合分布仍有球长约束。取 $X,Y$ 为第一、二轴，改用
$$
    \dot q_i^1=\gamma_i,\qquad \dot q_i^2=-\gamma_i,\qquad
                     \dot q_i^a=0\quad(a\ge3).
$$
在全表给定时各轴的条件符号是独立的铁磁 Ising 图。$\mathcal R q_i^1=X_iY_i=-\mathcal R q_i^2$，故 (1) 中将 $\partial_i$ 改为 $\partial_{q_i^1}-\partial_{q_i^2}$ 即可。流仍保持全部平方表的原律。

## 同点差占去固定比例

取三维最近邻铁磁单位球面、固定有限 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md)，先送热力学极限。使用 W 及[可积二荷牛顿尺度](selector.md)，$G(x)=|x|^{-1}$，$\alpha=1/\sqrt2$，$m_R=R^3 b_R$。取固定光滑紧支 $0\le g\le f$，格点权用 $f(i/R)/(R^3\sqrt{g_R})$，$g$ 同样。令 $p_f=G*f$，$p_g=G*g$。记
$$
       \Gamma_R(v)=m_R^{-1}\sum_i v(i/R)\gamma_i,\qquad
       U_R(w)=m_R^{-1}\sum_i w(i/R)(q_i-\lambda).
$$
两块时 $q_i$ 是第一块平方半径，$\lambda$ 是第一块维数除以 $N$，各轴分别记录时 $q_i=q_i^1,\lambda=1/N$。对任意光滑紧支 $v,w$，
$$
 \boxed{\quad \lim_R\mathbb E[\Gamma_R(v) U_R(w)]
     = \alpha^2\iint v(x)w(y)G(x-y)
        [p_f(x)p_g(y)-p_g(x)p_f(y)]\,dx\,dy =:\mathcal B(v,w).
       \quad}                                                       \tag{2}
$$
确实去帽后 $\Gamma_R(v)$ 是一枚 $X_iY_i$ 张量窗乘 $J$。取[零余核下的联合高斯多项式极限](../frequency/residual.md#等式)，用[固定高矩](../../large-charge/tensorhardy.md#结论)及普通磁窗矩保证可积性。极限的 $U_R$ 是 $\alpha(P_A-\lambda P)$，其中
$$
       P_A=\tfrac12\sum_{a\in A}{:\mathbf X_a^2:},\qquad
       P=\tfrac12\sum_{a\le N}{:\mathbf X_a^2:}
$$
且 $\mathbf X_a$ 是相互独立、核为 $G$ 的高斯场。$X_i Y_i$ 窗的极限是 $\alpha\mathbf X_1\mathbf X_2$。$P$ 的总迹项与 $J$ 缩并时两轴的贡献抵消，$P_A$ 只剩第一轴，恰给 (2)。

取 $f,g$ 不成比例，$p_g/p_f$ 也非常数，由 $-\Delta G=4\pi\delta_0$ 即知。于是可取 $v,w$ 使 $\mathcal B(v,w)\ne0$。固定覆盖 $v$ 支撑的紧盒 $K$，有
$$
     \boxed{\qquad
       \liminf_{\text{偶周期盒增大}}
         \int\sum_{i/R\in K} a_i b_i D_i^2\,d\mu\gtrsim m_R .
             \qquad}                                                \tag{3}
$$
这里 $R$ 充分大，$a_i=A_i(f),b_i=B_i(f)$。事实上 $m_R^{-1}\sum_{i/R\in K}a_i b_i$ 有一致二阶界，先用光滑非负窗覆盖，再按条件 Jensen 去帽估计一枚张量窗和两枚磁窗即可。将 (2) 左边对 $m_R^{-1}a_i b_i\,d\mu$ 用 Cauchy，另一个因子由此二阶界与 $U_R(w)$ 的四阶界控制。因 $|D_i|\le1$，(3) 在阶数上已达上界。故[角流项 (2)](split.md#两组条件二点)若要改进，须用它与反对称系数的配对或其它结构。

## 任意分量的平稳极限

以下只用各轴的平方分别给定的版本。取平稳初值，按 (1) 的流在全时间上运转，以上标 $a$ 记各轴的 $U_{R,t}^a$。对满足 W 的所述可积牛顿尺度有进一步的联合极限，给出平稳连续路径 $(U_t^a)_{a\le N}$。每个固定时间的边缘和
$$
            U_t^a=\alpha(P_a(t)-P(t)/N),\qquad
         P_a(t)=\tfrac12{: \mathbf X_a(t)^2:},\qquad P(t)=\sum_a P_a(t)
$$
同律。这里高斯表示只针对固定时间，并不预设高斯场可取成联合高斯过程。存在带号测度速度 $\Gamma_t$，使得几乎处处对所有 $s<t$，
$$
 \begin{gathered}
        P(t)=P(s),\qquad P_a(t)=P_a(s)\quad(a\ge3),\\
        \alpha(P_1(t)-P_1(s))=\alpha(P_2(s)-P_2(t))
                             =\int_s^t\Gamma_u\,du .                \tag{4}
 \end{gathered}
$$
若 $\mathcal B(v,w)\ne0$，这条路径非平凡，而且
$$
        \mathbb E[(U_t^1(v)-U_0^1(v))U_0^1(w)]
                          =t\mathcal B(v,w)+O_{v,w}(t^2).
                                                                    \tag{5}
$$
在任意固定有限时间段 $I$ 上，对 $L=\int_I|\Gamma_t|\,dt$ 及任意紧盒 $K$，
$$
      \lim_{n\to\infty}\frac1n\sum_{j=1}^n
                  2^{2j}\mathbb E\int_K L(B_{2^{-j}}(x))\,L(dx)=0.   \tag{6}
$$

说明取限。先用 $A_i(f)B_i(f)$ 代替 $\gamma_i$ 得到正测度 $\Lambda_{R,t}$，它逐项控制原速度的全变差。对紧盒质量的一切固定高矩，用平稳性及 (3) 前后的去帽证明即可。[正测度在时间上的分解](../skew/flow.md#测度取极限)同时用于 $\Lambda_{R,t}$ 和 $\Lambda_{R,t}\pm\Gamma_{R,t}$，在有界时间段给出 $dt\,\Lambda_t$ 和 $dt\,(\Lambda_t\pm\Gamma_t)$ 的联合局部弱极限。具体地，紧盒质量的 $p$ 次方时间积分在任何固定段上期望一致有界，$p>1$。对时间密度范数用下半连续性，按可数个紧盒及测试得到分解，特别时间无原子。故对光滑空间测试，累积增量过程沿此联合极限在连续路径空间中收敛，只须对正测度使用分布函数的一致收敛。可先取有限窗、有限时间段，再按可数稠密族和整数长度取对角列。涉及全图的条件量只在有限图上定义；各个固定静态磁矩及张量矩的热力学逼近均可在这一次序下要求。平稳性传给联合路径。每个时刻的平方边缘由静态极限给出。

第三轴的 $U_t^3$ 恒定。由[两块平方的局部恢复](../thickness/recovery.md#结论)，它在每一固定时刻几乎处处确定 $P_3(t)$ 和 $P(t)-P_3(t)$，故确定总和 $P(t)$。以同一份总和令 $P_a(t)=U_t^a/\alpha+P(0)/N$，即得 (4) 的连续版本。为证 (5)，有限图上由平稳性及速度二阶界，
$$
 \begin{aligned}
 \mathbb E[\Gamma_{R,h}(v) U_{R,0}^1(w)]
      &=\mathbb E[\Gamma_{R,h}(v) U_{R,h}^1(w)]+O(|h|)\\
      &=\mathbb E[\Gamma_{R,0}(v) U_{R,0}^1(w)]+O(|h|).
 \end{aligned}
$$
按 $h$ 积分再用 (2)。这一步无须把某一个固定时刻的速度识别为测度极限的时间密度。

最后，对任一有界时间段 $J$ 和 $p=2,3$ 有
$$
       \mathbb E\int_J\!\!\int_K(\eta_l*\Lambda_t)^p\,dx\,dt
                       \lesssim_{K,p}|J|\,l^{1-p}.
$$
确实在各轴平方给定时，所用两轴是相互独立的条件 Ising 图，同色的非负窗单项式有非负均值及协方差。故可逐字用[奇数枚张量 (8)](../skew/flow.md#正性与奇数枚张量)中 $T=0$ 的估计。在该式中一份期望含 $2p-1$ 枚尺度 $l$ 的张量和一对普通磁腿，另一份含一枚张量和 $2p-1$ 对普通腿。固定 $l$ 取高斯极限后，前者每色至少一条线接到普通腿，故至多 $2p-2$ 条内部核。两色匹配用 Cauchy 分开，每条核的平方局部可积，给出 $O(l^{2-2p})$。后者无内部核，有常数界。开平方后积分，按时间弱收敛的下半连续性即得。于是对 $P_1$ 及其带号速度 $\Gamma/\alpha$ 可用[带号全变差结论](energy.md#带号速度的全变差)，证明 (6)。
