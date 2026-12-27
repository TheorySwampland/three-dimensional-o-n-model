# 开温带所需的非固定聚点携带一个全尺度中性插入

研究推导，待复核。在假设的三维自由 XY 开温带内，固定满足[几乎处处结论](almost.md)的任一 $\beta$。由[该温度的共形窗口](../thresholdshell/inherit.md)和[首层一致间隔](../../../ising-to-o-n/work/xy-cft/oddgain/band.md)，可取
$$
                    \sup_{P\in F_\beta}d(P)<\rho<3 .
$$
$F_\beta$ 是磁聚点中的不动场。对每个这样的 $\rho$，有一份非固定磁聚点 $\Phi$，及其上一族中心化、非零、内部 $O(2)$ 不变的 $v_t$，$t>0$，使
$$
 \boxed{\begin{gathered}
    v_t\in L^2(\mathcal J_{\partial B_t}),\qquad
     E[v_t\mid\mathcal M(B_u^{\rm ext})]=v_u\quad(t<u),\\
    \|v_1\|_2=1,\qquad \|v_t\|_2\le t^{-\rho}\qquad (t>0),\\
    \|v_t\|_p\le C_{p,\rho}t^{-\rho}\qquad(1\le p<\infty).
 \end{gathered}}                                                     \tag{1}
$$
常数允许依赖温度。对任意在 $B_t$ 外的[同步正核读数](../../../ising-to-o-n/work/xy-cft/oddgain/neutral.md#以角度半和差作正核)，$\mathbf1\otimes v_t-v_t\otimes\mathbf1$ 与其配对非负。这里没有给 $\Phi$ 假设径向对称转移。

## 先固定窗宽再选峰值

在趋于一份不动场的尺度 $s\to\infty$，取[两枚正窗](plant.md#建立一份可以一直用的记录)的 $U_s$。对每个固定 $s$，在 $\rho$ 与三之间再插入一个指数，由[球外上界](almost.md)，有
$$
                    \lim_{r\to\infty}r^\rho D_s(r)=0 .
$$
这一步只用有限张角表，不要求常数对 $s$ 一致。选 $R=R(s)\ge s$ 使 $R^\rho D_s(R)$ 至少为 $r\ge s$ 的上确界的 $1-1/s$ 倍。则
$$
           R/s\longrightarrow\infty,\qquad
                  (R/s)^\rho D_s(R)\longrightarrow\infty .
$$
确实对任意固定 $j$，按[正窗和首层的配对](plant.md#建立一份可以一直用的记录)，后者的下极限至少是 $c2^{j(\rho-d)}$，而原窗二阶矩有界。

对 $V_s=U_s/D_s(R)$ 取[强二阶预紧](history.md)的子列。对固定 $t>0$ 有
$\|P_{tR}V_s\|_2\le(1-1/s)^{-1}t^{-\rho}$。在[高阶预测证明](history.md#先恢复高阶可积性)中可直接用 $H=2R^\rho D_s(R)$ 覆盖所有尺度，取固定比例小于 $tR$ 的方壳再投到球外，给出所有 $p$ 阶上界。对有理数先共取子列，其余半径都可从更小有理球的预测再投到所求球外，由[球面投影](../../../ising-to-o-n/work/xy-cft/aperture/germ.md)及塔式得到一致的定义和强收敛。同步正性按[两层定号](unit.md#两层半和差上的定号)在球外传极限。若所取磁聚点不动，则由[记录式 (1)](unit.md)有 $\|v_2\|_2=2^{-d}>2^{-\rho}$，矛盾。

## 有限半径仍有非零信号

若某 $v_T=0$，它与所有更远支撑的磁窗多项式配对为零。但按[单镜与一阶预测](history.md#先恢复高阶可积性)，每个固定比例 $a>0$ 有 $m_{\lfloor aR\rfloor}(V_s)\le C a^{-\rho}$。据[混合分离核](../../../ising-to-o-n/work/xy-cft/stress/visitor.md#混合分离核)的反射、删边和解析延拓，$V_s$ 与固定数目磁腿的互离核在整个互离构形域上沿子列有实解析极限。单腿只用尺度比和全正壁上界。外支撑零配对给出核在非空开集为零。实解析性及三维互离构形的连通性使该核全为零。

于是在 $B_1$ 外用互离小窗测试 $v_1$ 也全为零。细分小格去掉重复格，留缝后取极限，用[局部可积二点幂](../thresholdshell/inherit.md)和 Wick 知任意有限窗多项式在二阶中都可由互离小窗版本逼近。故 $v_1=0$，违反 (1)。

这要求非固定轨道在所有尺度都携带一份相容的、有确定符号的中性作用。它向内不超过 $\rho$ 次，向外至少按 $\rho$ 次消失。尚缺在一般磁聚点排除这种转变的论证。
