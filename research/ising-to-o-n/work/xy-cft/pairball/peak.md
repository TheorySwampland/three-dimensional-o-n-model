# 微小异宿的每一刻都是相对迹的峰

**研究推导，待复核。** 在[微小异宿](../secant/rise.md#任意小的严格上升)取一列非静止整轨 $P_j(t)=S_tR_j$，对某个共形不动磁场 $P$ 有
$$
            \sup_{t\in\mathbb R}d_{\rm law}(P_j(t),P)\longrightarrow0 .
$$
本页首先只用这项，不需要两端收敛。写
$$
            a_j(t)=\sqrt{A(P_j(t))},\qquad
            c_j(t)=\sup_s e^{-\nu|s-t|}a_j(s)
$$
如[有限维速度](passage.md#有限维速度和观测)。$\nu>0$ 对 $P$ 充分小。$a_j$ 处处正，因为 $A$ 为零会给出[共形不动场](../pairsector/orbit.md#迹的单个正数)。$A$ 在全部磁聚点上连续，故 $a_j$ 一致趋零。相对大小另有如下结论。

## 迹自身成为包络

有
$$
     \boxed{\qquad
        c_j=a_j\quad(j\text{ 充分大}),\qquad
           \sup_t |\partial_t^k\log a_j(t)|\longrightarrow0
                                          \quad(k=1,2,\ldots).
         \qquad}                                                    \tag{1}
$$
因而对任意 $t_j$，$a_j(t_j+u)/a_j(t_j)\to1$ 在 $u$ 的固定紧段上光滑成立。对所有 $\eta>0$，在充分晚的每条整轨上还可对全部 $u$ 同时用 $e^{\eta|u|}$ 上盖该比值。

确实每个 $t$ 可选一个达到 $c_j(t)$ 的 $p$，因为 $a_j$ 有界且严格正。于是[峰间的精确指数 (1)](passage.md#有限维速度和观测)给 $c_j(p)=a_j(p)$，并且
$$
                    a_j(t)\le a_j(p)e^{-\nu|t-p|}.
$$
在全部这样的 $p$ 上一致有
$$
        a_j(p+u)/a_j(p)\longrightarrow1
                          \qquad(|u|\le1,\ \text{任意固定阶光滑}).
$$
否则在例外峰列取中心场 $\Phi_i=P_{j_i}(p_i)$ 及单位 $a_{j_i}(p_i)$，由[物理范数不损失 (2)](physical.md#结论)相对平方的局部光滑极限是常数，且零偏移值为一，矛盾。故对充分大的 $j$，从任一峰 $p$ 向任一方向走 $0<|u|\le1$ 都有
$a_j(p+u)>a_j(p)e^{-\nu|u|}$，由对数一阶导数界即可。若 $t\ne p$，取二者之间这样的 $p+u$，它给 $c_j(t)$ 的候选值严格大于 $p$，矛盾。故全部时刻都是峰。再用刚证的光滑极限即得 (1)。

## 完整物理单位方向和非静止的必要条件

对任意 $t_j$ 固定外层超滤，以 $a_j(t_j)$ 归一，必有一枚[完整物理维三标量](physical.md#结论) $\zeta$ 满足
$$
                    \|\zeta\|=1,\qquad
      \frac{\partial_t G(P_j(t_j))}{a_j(t_j)}
             \longrightarrow_{\mathscr U}
                          \mathcal V_{\operatorname{pr}_{\mathcal H}\zeta}(G)
                                                                    \tag{2}
$$
对任一固定磁矩 $G$。这是 (1) 与[固定时段 P40](../pulse/direction.md#整个固定时段的归一磁响应)的合用。若 $P$ 的物理空间上无维三标量初级态，已不允许所设微小整轨。若仅无非磁的维三标量初级态，则全部极限方向在磁空间内，且每份方向都有非零磁速度，由[维三方向的忠实性 M58](../modulus/detect.md)得到。

更具体地，用[有限份磁坐标](passage.md#有限维速度和观测)给 $E$ 上的速度 $B_j(t)$。此时核已为零，所以 $E_0=E$。有
$$
          \sup_t\|B_j(t)\|/a_j(t)\le1+o(1).
$$
若只在本列可能出现的[极限子群 (8)](physical.md#哪些非磁荷仍可出现)的不动部分没有额外维三标量，则还有
$$
          \sup_t\left|\|B_j(t)\|/a_j(t)-1\right|\longrightarrow0 .
$$
均可由任取反例时刻再用 (2) 证明。若同时 $\dim E=1$，则[保留两端的曲线 (5)–(6)](passage.md#两端都保留的曲线)成立，在那里可把 $c_j$ 全部换成 $a_j$。以 $E$ 的单位向量定标一个有号坐标 $x$ 时，
$$
           |x(P_{j,+})-x(P_{j,-})|
                       =(1+o(1))\int_{\mathbb R}
                                      \sqrt{A(P_j(t))}\,dt .
$$
这里最后一式使用端点收敛。若存在额外物理荷的维三标量，本页尚未排除它独占 (2) 的单位范数，也没有对高维可见方向排除转向。
