# 标记整圈的局部回访律与单个非零外段

研究推导，待复核。沿用[单点实根](marker.md)与[固定窗的规范](window.md)的有限周期图。固定 $N\ge3$。在[完整圈](winding.md#完整圈)的正律上，给定无色配对，独立地以
$$
              c_C=\frac{2(\cosh(\mu w_C)-1)}{N-2+2\cosh(\mu w_C)}
$$
标记整条圈。这里 $w_C$ 含时间周期因子 $H$。在 $i$ 处记被标记圈的到访数为 $v_i$，每次经过单独计数，普通总到访数为 $k_i$。这样得到整图上的一份共同标记。记 $\Omega=\mathbb E_\mu v_i$。

## 真实正交补

给定标记圈的步列表，按其访问数 $v=(v_i)$ 逐点升维，得到一张[零偏移普通图](window.md#窗上的二次谐波) $B_v$，此处允许全图升维。可写 $s_i=r_i \sigma_i$，$\sigma_i\in S^{N-1}$，$r_i^2$ 的单点先验是 $\mathrm{Beta}(\alpha,v_i)$，$\alpha=N/2$；第二参数为零时取一处的点质量。作用仍是 $\beta\sum s_i\cdot s_j$。对于正交补的任意连续测试 $F$ 有
$$
              \boxed{\quad
             \langle F\rangle_\mu=\mathbb E_\mu\langle F\rangle_{B_v}.
              \quad}                                                \tag{1}
$$
特别地
$$
  N\delta= \mathbb E_\mu\langle 1-r_i^2\rangle_{B_v},\qquad
  ND=\frac{\beta}V\sum_{\{i,j\}}
         \left(\langle s_i\cdot s_j\rangle_0
                      -\mathbb E_\mu\langle s_i\cdot s_j\rangle_{B_v}\right)
$$
用[真实变温式 (1)](winding.md#完整圈)的 $D$。原图中物理自旋仍为单位长度，第一式的 $r_i$ 只在还原的普通图上取。

证明先对多项式按球面配对展开。外腿间的每条路只在正交补收缩，所以无论经过哪些时间边，缩并都和零偏移相同。普通闭圈各自拆出 $a_C-N$，剥离选择该项的那些圈。剩下升维图的球面偶矩分母正好接续原图的已用配对，详见[窗的全次数展开](window.md#全部次数的表示)。未标记圈权为 $N$。无测试时标记圈步列表的律就是本页的抽法。连续测试由紧性和一致多项式逼近得到。不能用 (1) 同样还原活动平面的全部自旋。

## 给定全图度数

固定根 $i$，写 $v=v_i,\ k=k_i$。在只拆开该点的[回段算法](winding.md#每次只拆一个点)中读 $t=t_i$。两种算法下全部点的度数表 $\mathbf k$ 有相同的律。给定 $\mathbf k$ 后，$v$ 的条件分布可由 $t$ 如下生成，
$$
    \boxed{\quad
      Y\mid t\sim{\rm Beta}(t,\alpha),\qquad
      v\ \stackrel{\rm law}{=}\ t+{\rm Binomial}(k-t,Y) .
       \quad}                                                       \tag{2}
$$
$t=0$ 时 $Y=0$。这是针对一个根的条件分布等式，不要求不同根的拆开算法能同时实现。

事实上对每个非负整数 $m$ 插入 $U_i^{2m}$，按固定度数的项计算，再除以 $N$ 维单位球面的单点同阶矩。完整圈算法得到
$$
       \mathbb E_\mu\!\left[
            \frac{(\alpha+k-v)_m}{(\alpha+k)_m}
                                 \,\middle|\,\mathbf k\right].
$$
具体地，剥离标记圈后余下度数表也固定。先积分各点半径，$i$ 处余下入射次数是 $2(k-v)$，故 $r_i^2$ 改用 $\mathrm{Beta}(\alpha+k-v,v)$ 的矩。给定次数的角积分仍有整体旋转不变性，固定该点方向后其余积分与这个方向无关，所以角部分的单点矩仍为球面先验矩。这里无需把角积分的被积函数逐点当作正权。单根拆开算法则由活动平面的 $\mathrm{Beta}(1+t,\alpha-1)$ 律得到
$$
       \mathbb E_\mu\!\left[
            \frac{(\alpha)_m}{(\alpha+t)_m}
                                 \,\middle|\,\mathbf k\right].
$$
故 $\mathrm{Beta}(\alpha+k-v,v)$ 的混合与 $\mathrm{Beta}(\alpha,t)$ 的混合相同。用 $k-t$ 次二项试验更新后者，失败概率取 $Y$，若失败 $j$ 次则成功概率的后验正是 $\mathrm{Beta}(\alpha+k-t-j,t+j)$。又在 $v=0,\ldots,k$ 上，前一族测度线性独立。一处原子只在 $v=0$ 出现，其余密度除以 $x^{\alpha-1}$ 后正比于 Bernstein 基 $x^{k-v}(1-x)^{v-1}$。所以权重唯一，得到 (2)。

特别地，给定全度数仍有
$$
             \Pr_\mu(v_i>0\mid\mathbf k)
                =\Pr_\mu(t_i>0\mid\mathbf k).
$$
在 $\delta$ 小、$\beta$ 在正紧区间时，[单点下降矩 (3)](marker.md#第一标记以后的误差)及[未标记计数 (6)](marker.md#未标记回段)给出
$$
        \Pr_\mu(v_i>0)=N(\alpha+1)\delta+O(\delta^2),
                           \qquad \Omega\asymp\delta .               \tag{3}
$$
这不意味着 $v_i$ 至少为二的概率也是二次小量；(2) 中允许同一圈在本点多次来回。

## 固定窗内的稀疏计数

设 $\mu H\ge1$，$S$ 是非空固定连通窗，内部取[局部规范](window.md)，记 $R_S$ 为所有从 $S$ 出发、只在末步回到 $S$ 且经过至少一个外点的配对段中总偏移非零的段数。这里读**真实的未拆圈表**，各段不需要先被标记。置 $K_S=\sum_{i\in S}k_i$。任意 $u\ge0$ 有
$$
 \boxed{\qquad
     \mathbb E_\mu[e^{u K_S}\mathbf1_{\{R_S\ge l\}}]
           \le C_{S,u}(C_{S,u}\delta)^l/l!
                       \qquad(l\ge1).
       \qquad}                                                      \tag{4}
$$
常数允许依赖 $N$ 和逆温区间。于是以 $v_i/\Omega$ 改权，若 $i\in S$，则有
$$
                \Pr_{v_i}(R_S=1)\ge 1-C_S\delta .
$$
在该事件上，所有触及 $S$ 的标记到访都在同一个圈上。确实每条标记圈的总偏移非零，内部边偏移为零，若碰到 $S$ 就必须使用至少一段所计的非零外段。一次到访改权下仍未控制那些零偏移外段的长度，因而没有断言取极限后固定窗内所见的各段一定在有界距离重新接上。

为证 (4)，暂不配对 $S$ 中各点，已经可以确定 $R_S$。对各外段在两端固定单位自旋的未配对因子取绝对值，若偏移和为 $a$，上界为 $\cosh a$。这是因为活动平面内积与行列式的平方和等于两模长平方之积，配上 $\cosh a,\mathrm i\sinh a$ 后模至多为 $\cosh a$ 乘两模长积，再加正交补部分即可。内边副本给普通点积，模至多一。将 $e^{uK_S}$ 分到各次入射，每个端头乘 $e^{u/2}$。

在 $R_S=r$ 上每个非零外段都可用
$\cosh a\le C(\cosh a-1)$，因 $|a|\ge1$。所以未归一总权至多为 $C^r e^{ur} b_r(e^u)$。这里 $b_r(D)$ 取[合并所有根点](window.md#合并所有根点)的配分，将每根的平方长度改为 $D$，活动投影平方仍用自变量 $y$，取 $[y^r]$。确实将全部非零外段标记为第二项，剩下的零外段及内边各给 $e^u$，正由共同长度实现；$b_r$ 还可包含其他非负项。$S$ 的角积分已经按绝对值估计，外圈不需改变。

剥离 $r$ 个标记外段以后，未标记部分各段用 $D$ 项，等于所有根钉于 $\sqrt D\,U$，仍可保留外圈的真实偏移。相对于 $D=1$，改动有限条内边及有限个实正交场，故 $b_r(e^u)\le C_{S,u} b_r(1)$，常数不读标记数。再用[实根乘积及一次标记估计 (5)](window.md#合并所有根点)得 $b_r(1)/Z_\mu\le C_S(C_S\delta)^r/r!$。将 $e^{ur}$ 吸收到阶数常数，按 $r\ge l$ 求和即得 (4)。
