# 在当前余图消元时的跳跃误差

**研究推导，待复核。** 取任意有限铁磁零场单位球面图，整数 $N\ge3$。用[实际时间 (4)–(6)](../traceaxis/active.md#时间衰减)的速率读根闭迹。在每次跳跃前后分别选择同一批点的最佳线性预测，得到原图 Schur 比较的精确余项。对[宽度可选的带](strip.md)只需控制趋零的每点剂量下的平方跳差。硬删除的另一个充分条件允许在每张余图上只选一个好点。

## 有限剂量的恒等式

用 $\alpha=N/2$，$q$ 为当前平方半径，$V=V^q$ 为实际自旋单轴协方差的两倍。规定非空集合 $S$，以 $P$ 表将列限制到 $S$ 的映射，故 $P^*P$ 是位置投影。对 $x\in S$，用 $\mu^q_{xx}$ 表 $x$ 的普通根闭迹，质量 $q_x/\alpha$，定义
$$
 B_x(i,j)=\int T_x\,d\mu_{ij}^q,\qquad
 D_x=V_{\cdot x} V_{x\cdot}-B_x\succeq0 .
$$
符号用[一访的矩阵](../traceaxis/active.md#一访的矩阵)，外腿都按当前半径。给 $x$ 处的每条根闭迹 $\sigma$ 以强度 $\alpha\,d\mu_{xx}^q$，跳到 $q'=q-T^\sigma$，记 $V'=V^{q'}$，$\Delta V=V'-V$。在 $S$ 上各点同时作此过程，开始于 $q_0=\mathbf 1$，$\mathcal A$ 表生成元。由[时间衰减](../traceaxis/active.md#时间衰减)，
$$
       \mathcal A V=-\sum_{x\in S}B_x,\qquad
             \mathbb E V^{q_T}=V_T^S
$$
为[薄带 (2)](strip.md#结论)中的普通衰减桥，$T$ 可以是任意非负实数。

取任意实列 $h$，定义
$$
 \begin{aligned}
  F(V,u)&=(V^{-1}+uP^*P)^{-1}(h,h)\\
        &=\min_{a\in\mathbb R^S}
           \big\{V(h-P^*a,h-P^*a)+u^{-1}|a|^2\big\},\\
  a&=(u^{-1}I+PVP^*)^{-1}PVh,\qquad b=h-P^*a .
 \end{aligned}
$$
$u=0$ 取 $a=0$。允许 $h$ 在 $S$ 上不为零。给一个连续可微的非负函数 $u=u(s)$，$0\le s\le T$，$u(T)=0$。跳前的 $a,b$ 用 $V^{q_s},u(s)$ 计算。则
$$
 \boxed{\begin{aligned}
 V_T^S(h,h)-F(V^{\mathbf1},u(0))
   =\int_0^T\mathbb E\Big[
      &\sum_{x\in S}D_x(b,b)+(-u'-1)|PVb|^2\\
      &-\alpha\sum_{x\in S}\int
           \left|P\Delta V b\right|^2_{(u^{-1}I+PV'P^*)^{-1}}
                                      d\mu^q_{xx}\Big]ds .
 \end{aligned}}                                                     \tag{1}
$$
这里 $|v|_A^2=v^\top A v$。实际根闭迹可访问 $S$ 中任意多个其它点。

确实，固定 $u$，将旧最优列用于新二次式，和新最小值的差为
$|P\Delta V b|^2_{(u^{-1}I+PV'P^*)^{-1}}$，因旧一阶条件 $PVb=a/u$。所以生成元给 $-\sum_x B_x(b,b)$ 再减这一平方项的积分。显式时间导数为 $-u'|PVb|^2$，在 $u=0$ 按极限。有限图上总跳率有界，$|a|^2\le u V(h,h)$ 且 $V(h,h)$ 一致有界。几乎处处每次根闭迹后各处仍有正余量。沿过程积分得 (1)。

## 多质量要求多少平方跳差

取 $u=T-s$。给定 $q$ 写
$$
   J(q)=\alpha\sum_{x\in S}
              \int \Delta V P^*P\Delta V\,d\mu_{xx}^q .
$$
由 $D_x\succeq0$，(1) 中的跳误差只用上界 $u J(q)(b,b)$，可得
$$
 \begin{split}
 F(V^{\mathbf1},T)-V_T^S(h,h)
 &\le 2\int_0^T u\,\mathbb E J(q_s)(h,h)\,ds\\
 &\quad+2\int_0^T u^2
     \mathbb E[\|P J(q_s)P^*\|_{\rm op} V^{q_s}(h,h)]\,ds .        \tag{2}
 \end{split}
$$
只用了上面 $|a|^2$ 的界。第二行也能用第一列 $h$ 的非负性。此时
$$
   \mathbb E V^{q_s}(h,h)^2
        \le 3 V^{\mathbf1}(h,h)^2 .
$$
确实，均方先由单轴四阶上控。四阶是三份同窗两桥之和，经时间衰减后至多原图单轴四阶，再用非负窗磁矩界。只读 $D_x$ 及 $J$ 时均在无场的真实余图上，不用带势的一访对数凹性。

特别在[薄带](strip.md#结论)的 W 及宽二荷纪录下，若谱有多种质量，先固定充分大的 $A,M$。对任意 $d\to\infty$ 且 $d/R\to0$，令 $T=A/d$、$S,h$ 如该页，则
$$
 \boxed{\quad
 \liminf_R\liminf_{\rm vol}\frac1T\int_0^T
   \left[\frac{\mathbb E J(q_s)(h,h)}{d^2}
     +\frac{(\mathbb E\|P J(q_s)P^*\|_{\rm op}^2)^{1/2}}{d^3}\right] ds>0 .
 \quad}                                                            \tag{3}
$$
这是两种**同一次**删圈前后平方改变量的检验。第一项只用原定两窗之和。第二项控制从带内出发、返回带内的矩阵。若能直接对 (1) 中的 $b$ 估计，第二项不必单列。还可令 $u=(1+\epsilon)(T-s)$，取 $\epsilon>0$，得到额外的 $\epsilon|PVb|^2$ 非负项，(1) 左端首项的预测收益仍可按带内硬预测上控。

## 硬删除只需在某一点有非负漂移

令 $u=\infty$，上述最小值记为 $R(q)$，$a$ 取硬预测的最优系数，仍用 $b=h-P^*a$，故 $PVb=0$。只让 $x$ 处报告一条根闭迹的生成元记为 $\mathcal A_x$。同样的配方给
$$
 \boxed{\quad
   \mathcal A_x R(q)=D_x(b,b)-\alpha
          \int |PV'b|^2_{(PV'P^*)^{-1}}\,d\mu^q_{xx}.
  \quad}                                                           \tag{4}
$$
允许一些 $q_i=0$，删去相应点和行列即可。设对每份 $0\le q\le\mathbf1$，只要 $S$ 尚有正半径点，就能从中选一枚 $x$ 使 (4) 非负。选点可依赖 $q,S,h$。则在原图上
$$
       \mu^{\mathbf1}_{hh}(\gamma\cap S=\varnothing)\ge R(\mathbf1).
                                                                    \tag{5}
$$

为证，令 $K(q)=\mu^q_{hh}(\gamma\cap S=\varnothing)$，有号端按双线性取值。由[指定链组的生成元](../traceaxis/active.md#时间衰减)，$\mathcal A_x K=0$ 于每个 $x\in S$。在紧盒上 $K,R$ 都连续。对 $K$ 可在每一步列将时间除以当前位置的 $q_i$，每次停留带出 $q_i$，用[停留单纯形的阶乘上界](../twoplane/tilt.md#负二次势和两条路)控制尾项。对 $R$ 要多说明一处。先在**单位方向**上计算 Gram，沿 $q$ 连续且一致正定，因为图固定、每个方向均有满支撑。预测输入按各点乘 $\sqrt{q_i}$，预测依据可保留 $S$ 上全部单位方向。即使有方向的 $q_i=0$，该方向也独立均匀，不改变最小值。故 $R$ 连续。

取 $R-K$ 最大的点中 $\sum_i q_i$ 最小者。若仍有正半径观察点，用所选 $x$，则 $\mathcal A_x(R-K)\ge0$。因为已经取到最大值，几乎每条这样的根闭迹都保持最大值，但其扣量严格为正，矛盾。故此时 $S$ 上半径全为零，$R-K=0$，证得 (5)。

(4) 中只需一枚好点，要求**每一枚**都好会在[两条强弱不同的边](pivot.md)上失败。此处并未取得 (3) 中的反向消失，也未得到任意割的选点规则。
