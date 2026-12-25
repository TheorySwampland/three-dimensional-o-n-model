# 条件角图中四阶亏损的传播及随机分割

**研究推导，待复核。** 取任意有限零场铁磁单位球面图，固定整数 $N\ge3$。若一枚大窗满足物理四点 Wick 极限，其中一枚有正方差的子窗的条件角方差集中而大窗的条件角方差不集中，则以不趋零的概率可以按振幅把大窗割成两部分。两侧的条件方差都有正底，跨割条件二点趋零，亏损集中在避开子窗的一侧。

折叠的出发点是原仓提交 `4faa920191510b41c3d9e8b6739ccd3e734d0a1f` 中的 `work/xy-cft/pole/deficit.md` 及 `work/xy-cft/stress/ring.md`（路径相对于 `research/ising-to-o-n/`）。这里改用依赖协方差的逐点重叠权。所得估计不取行最大值或远端二点的最小值，可以在每份随机角图上切分。下文写出所需有限图证明。

## 归一化转移

有限 XY 图，各点实际自旋 $\phi_i=(X_i,Y_i)$ 有给定正长度，方向服从任意非负边强的零场 XY。取任意非负非零窗 $f$，在本节内记
$$
 G(i,j)=\langle X_iX_j\rangle,\qquad c_i=G(i,f),\qquad V=G(f,f),
 \qquad d_y=-\tfrac13\kappa(X_y,X_f,X_f,X_f).
$$
也允许 $y$ 是非负线性组合。$0\le d_y\le c_y V$ 由同色 Wick 上界及原矩非负。对 $c_y>0$ 令
$$
 r_y=\frac{d_y}{c_y V},\qquad P_{yi}=\frac{G(y,i) f_i}{c_y},
 \qquad \pi_i=\frac{f_i c_i}{V}\quad (i\in I=\operatorname{supp} f).
$$
$P$ 的各行和为一，在 $I$ 上关于 $\pi$ 可逆，且 $\pi(r)=d_f/V^2$。有绝对常数 $C$ 使
$$
                  \boxed{\quad (Pr)_y \le C\sqrt{r_y} .\quad}       \tag{1}
$$
尤其对任意 $0<a<b\le1$，
$$
 \sum_{i:r_i\le a}\pi_i P_i(r>b)\le C\sqrt a/b .                    \tag{2}
$$

**证明。** 记 $\psi_i=(X'_i,Y'_i)$ 为独立同律副本，令 $X=X_f,Y=Y_f$，带撇者类似。置
$$
 U=(\phi+\psi)/\sqrt2,\quad W=J(\phi-\psi)/\sqrt2,\quad J(x,y)=(-y,x),
 \qquad B=U_f^2 W_f^1 W_f^2=-\frac{(Y^2-Y'^2)(X-X')}{2\sqrt2}.
$$
上标是分量。只在 $I$ 上置 $g_i=f_i/c_i$，其余取零。写
$$
 Q=\sum_i g_i \phi_i\cdot\psi_i,\qquad
 F(t)=\frac{\mathbb E[U_y^1 B e^{tQ}]}{\mathbb E e^{tQ}} .
$$
对任意实 $t$ 有 $F(t)\ge0$。这是[一次折叠的正性](../../../ising-iii/vector.md#一次折叠的正性)，各点给定长度不必相同。确实先验下逐点给定两副本点积，$U,W$ 共线，方向均匀，相对符号公平，所有坐标单项式的条件矩非负。原边按两层共同的坐标展开只有非负系数，重叠指数是所给点积的正函数。由两层独立及旋转
$$
        \mathbb E[U_i^1 B]
        =\tfrac12\left(Vc_i-\langle Y^2 X X_i\rangle\right)=d_i/2 .
$$

令形式导数 $\partial X_i=\partial X_i'=G(y,i)/\sqrt2$，其余颜色的导数为零。则 $\partial B=0$，$\partial Q=\sum_i g_i G(y,i) U_i^1$。断言
$$
 \left| F'(0)-\tfrac12\sum_i g_i G(y,i)d_i\right|\le C d_y .        \tag{3}
$$
的确 $\mathbb E Q=0$，比较 $\mathbb E[U_y^1 B Q]$ 和 $\mathbb E[\partial(BQ)]$。固定第 $i$ 个重叠，在 $BQ$ 的五腿中两层各有一枚 $i$ 腿，其余为 $f$。与外腿 $y$ 同层的腿数须为奇数。一腿的配对精确，三腿时同层有 $i,f,f$，异层有 $i,f$。由 [XY 逐颜色配对](../../../os/cluster.md)，三腿同 $y$ 的 Wick 误差绝对值至多为 $-\kappa(X_y,X_i,X_f,X_f)$。这是因为每一指定配对都有非负亏损，同色读数把三种全加起来。另一层二点至多 $c_i$，乘 $g_i$ 后恰付 $f_i$。求和即得 (3)。

还需要某个绝对 $t_0>0$ 下
$$
      |F(t)-F(0)-tF'(0)|\le C c_y V t^2,\qquad |t|\le t_0 .         \tag{4}
$$
下面给出消去真空的细节。按 $t^k/k!$ 展开重叠，以复荷写各层实腿，重叠是两种相反荷配置的平均。固定全体位置、荷及外腿的层别。$k$ 偶时把四个外标签和全部重叠标签分作两组，$k$ 奇时先从重叠中选一枚并入外组。用 $e$ 表示这样的选择，空组可略。设两层的原矩为 $A,D$，各组原矩的乘积为 $A_e,D_e$。对 $\sum_e A_e D_e$ 还原全部求和恰得 $(F(0)+tF'(0))\mathbb E e^{tQ}$，奇数次的选法消去一个阶乘因子。

在[实际配对展开](../../../dimer-hit/chain.md#xy-的单层界)中记不跨组的权为 $R_{A,e}$，另一层类似。该处给出
$$
       0\le A_e-R_{A,e}\le\mathbb E_\epsilon(A^\epsilon-R_{A,e}),
$$
其中 $\epsilon$ 对每组独立地把全组荷翻转或保持。实现在同一层的选择至多一个，因为奇数次时所选标签必须在该层同外腿相配。将差写成
$$
 AD-\sum_e A_e D_e
  =\left(AD-\sum_e R_{A,e}R_{D,e}\right)
    -\sum_e(A_e-R_{A,e})R_{D,e}-\sum_e A_e(D_e-R_{D,e}).
$$
首项只含两层未实现同一选择的图。其余两项用上述翻转上界，仍是一层实现选择、另一层未实现的图。末项的第一层是在两张独立原图上分别展开各组。

把两层端点配对在重叠位置接起来，得到两条开放路及若干圈。只标记开放路。只要两路上的重叠标签数 $j$ 总共为零或一，两层便实现同一选择，故上述三项均有 $j\ge2$。后两项的选择可从标记恢复。在每层先抽取标记边，按上述实际配对展开每条边付 $2G$，未标记部分保留单层原矩。确实每次抽路后余下耦合与端点长度被削弱，余下复荷矩由 Ginibre 上控。翻转过的层在未标记部分只是整组同时翻转，原矩不变。未标记数 $l$ 必为偶数，未标记的两层荷仍可按原重叠求和。用 $\binom{j+l}j/(j+l)!=1/(j!l!)$，这部分含 $|t|^l/l!$ 的级数恰为 $\mathbb E e^{tQ}$，可同分母消去。没有给未标记圈换上高斯权。

固定两路上的次序、端点和起始层只需至多 $C(j+1)j!$ 种选择，荷及常数至多再花 $C^{j+1}$。现在从一条路的 $f$ 端向回求和。因
$$
     G\operatorname{diag}(g)Gf=Gf ,
$$
经过任何数目的重叠，$y$ 至 $f$ 的路按 $G$ 计恰付 $c_y$，另一条 $f$ 至 $f$ 的路付 $V$。所以误差至多为 $C c_y V\sum_{j\ge2}(j+1)(C|t|)^j$，证明 (4)。

由 $F(-u)\ge0$、(3)、(4)，除以 $c_yV$ 得
$$
        \tfrac u2(Pr)_y\le(\tfrac12+Cu)r_y+Cu^2,\qquad 0<u\le t_0 .
$$
取 $u=t_0\sqrt{r_y}$，零值时送 $u\downarrow0$，即证 (1)。(2) 由 Markov 不等式得到。

## 在球面模型中按振幅分割

以下取任意有限图列。给定全图各点前两轴的平方振幅 $p_i$，前两轴是长度 $\sqrt{p_i}$、边强 $J_{ij}\sqrt{p_i p_j}$ 的条件 XY，几乎处处 $p_i>0$。本节 $G,V,c,d,r,\pi,P$ 都在此条件图上计算，$X_i=s_i^1$。用 $\mathbb E$ 平均振幅。对任意窗 $h$ 写
$$
 V_h=G(h,h),\qquad D_h=V_h^2-\langle X_h^4\rangle_p/3.
$$
对确定性窗写 $\overline D_h=(\mathbb E V_h)^2-\mathbb E\langle X_h^4\rangle_p/3$。因而
$$
        \mathbb E D_h=\overline D_h+\operatorname{Var} V_h .         \tag{5}
$$
取确定性非负窗 $f$，使 $\mathbb E V_f=1$，下文 $V=V_f$。由条件 Jensen 及[单窗偶矩界](../../amplitude/tilt.md#一根外腿的高阶相对估计)，$\mathbb E V^k\le(2k-1)!!$。本节不需振幅格条件。

**分割定理。** 取任意 $A\subset I$，允许随图变动，也可由全图振幅选取，约定下标为集合时读 $f$ 乘该集合指示函数。若 $\mathbb E D_A\to0$，则存在只依赖振幅的分割 $I=L\sqcup H$，$A\subset L$，满足
$$
 \boxed{\quad \mathbb E G(f_L,f_H)\to0,\qquad
          \mathbb E D_L\to0,\qquad \mathbb E(D_f-D_H)\to0 .\quad}    \tag{6}
$$
并且给定任意确定性 $\lambda\downarrow0$，可以同时做到逐样本对**所有** $B\subset H$ 均有
$$
                         D_B\ge\lambda V_B^4/V^2 .                  \tag{6a}
$$
这里及下文只需充分后面的图。这一项可以排除 $H$ 内任何方差占正比例且 $D_B/V^2=o(\lambda)$ 的随机子窗。

若有固定有限枚满足该条件的子窗，可以令 $A$ 为其并集。事实上，[窗的加法 (6)](../decay/one.md#窗的加法和两尺度比较)可先在条件 XY 内应用再作 Cauchy 平均。特别地，若全窗可由有界个这样的子窗覆盖，直接合并即得 $\mathbb E D_f\to0$，无需切分。

**证明。** 在条件 XY 上用[一窗估计 (1)](../decay/one.md)和[两对变量的正性](../../summable/average.md#两对变量的正性)。这里用实际第一轴，因全部四次项同次齐次，换单位后常数不变。写 $S$ 为后者的四线性形式，有
$$
 \begin{aligned}
  V^2\pi(\mathbf1_A r)
   &= S(f,f;f,f_A)
     \le \sqrt{D_f S(f,f;f_A,f_A)}
     \le \sqrt{51}\, V^{3/2}D_A^{1/4}.
 \end{aligned}                                                       \tag{7}
$$
故 $\epsilon=\mathbb E[V^2\pi(\mathbf1_A r)]\to0$。

取整数 $m\to\infty$ 足够慢，使 $\epsilon/b_{2m}\to0$ 且 $51^2\lambda\le b_{2m}^4$，其中 $b_j=\exp(-4^j)$。在 $j=m,\ldots,2m-1$ 中选择确定性 $j$ 使
$$
          \mathbb E[V^2\pi(b_{j+1}<r\le b_j)]\le 3/m .
$$
先以 $H'=\{r>b_j\}$ 分割。由 (2) 及 $b_{j+1}=b_j^4$，
$$
 \mathbb E[V^2\pi(\mathbf1_{I\setminus H'} P\mathbf1_{H'})]
                  \le 3/m+3C b_j .
$$
将 $H'$ 中属于 $A$ 的点移回 $L$，改变的 $V^2\pi$ 质量期望至多 $\epsilon/b_{2m}$，由可逆性，跨割流量的加权期望仍趋零。又
$$
    \mathbb E[V^2\pi(\mathbf1_L r)]\le 3 b_j+\epsilon\longrightarrow0 .
$$
跨割流量是 $G(f_L,f_H)/V$，故由 Cauchy 及流量至多一得到 (6) 首式。最后，$D_f$ 在非负权上的四次展开有非负系数，任意指定一腿落于 $L$ 的总质量都是 $V^2\pi(\mathbf1_L r)$，因为其余三腿相同。于是
$$
       0\le D_L\le D_f-D_H\le4 V^2\pi(\mathbf1_L r).
$$
这就给出其余两式。对 $B\subset H$，(7) 同样逐样本适用，左端至少为 $b_j V G(f_B,f)\ge b_j V V_B$。取四次方即得 (6a)。上述分割过程没有对随机窗使用 (5)。

## 条件方差不集中需要的割

若 $A$ 确定且 $\overline D_f\to0$，$\liminf\mathbb E V_A>0$ 且 $\operatorname{Var}V_A\to0$，则由 $0\le\overline D_A\le\overline D_f$ 及 (5) 可用 (6)。若沿一条子列 $\liminf\operatorname{Var}V>0$，则沿该列存在常数 $\eta>0$ 及确定性 $\tau\downarrow0$ 使
$$
 \mathbb P\left(
 V_L\ge\eta,\ V_H\ge\eta,\ D_H\ge\eta,\
 D_L+G(f_L,f_H)\le\tau
 \right)\ge\eta                                                     \tag{8}
$$
对充分后面的图成立。确实 $V_L\ge V_A$，而 $\mathbb E D_H$ 有正底，$D_H\le V_H^2\le V^2$ 有一致二阶矩上界。Paley–Zygmund 与 (6) 即给结论。反过来，在上述子窗假设下，只要能排除这类跨割二点趋零的随机分割，就有 $\operatorname{Var}V\to0$ 及 $\mathbb E D_f\to0$。

还有一种用法。若已有根据全图振幅选取的 $A$ 使 $\mathbb E D_A\to0$，且 $V_A$ 以趋于一的概率大于某个固定正常数，则在 $\overline D_f\to0$ 及 $\liminf\operatorname{Var}V>0$ 下同样得到 (8)。此时对确定性的 $f$ 用 (5) 即可。

在[三维端点及归一化](../planes/README.md#模型与量词)下，可以先为每个窗选足够大的有限偶周期图，按大窗物理方差归一至一。物理 Wick 只给 (5) 中两项的差趋零。尚未得到一枚占正方差比例且条件方差集中的子窗，也未排除 (8) 中依赖全图振幅的割。即使两步都成立，仍须证明剩余角图的四点亏损不能趋零。这里未从均匀三维 XY 的结果推断随机边强角图上的同样结论，亦未得到 Wightman 截断四点非零。
