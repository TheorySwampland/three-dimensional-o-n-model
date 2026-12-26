# 标记回段端点的度数与正交钉点的严格余量

研究推导，待复核。沿用[单点实根](marker.md)与[绕圈计数](winding.md)的三维偶周期长方图，$N\ge3$，$x=\log\beta$，偏移 $\mu>0$。各常数可依赖固定的 $N$ 及正紧温区。本页在 $N=3,4$ 的候选温区把化学势的温度下界减项缩到一份正交钉点读数。

## 逐段保留两端

在点 $i$ 拆开，每条回段 $\gamma$ 的两个外邻点记作 $j_\gamma^-,j_\gamma^+$，同点也计两次。各点度数的一半仍记 $k_j$，并用 $k=k_i$。若 $M_\gamma$ 为被标记的指标，则
$$
   \boxed{\quad
      \mathbb E_\mu\sum_\gamma M_\gamma\,
              \frac{f(k_{j_\gamma^-})+f(k_{j_\gamma^+})}{2}
          \le \mathbb E_\mu f(k)\frac{(\alpha+k)t}{\alpha+t}
       \qquad(f\ge0).
   \quad}                                                          \tag{1}
$$
回段的首末步是原边的真实副本。没有取另一张独立图测度数。

证明时固定全部边副本与 $i$ 以外的配对。在两种计算中这是同一份资料。第一种依完整圈权补齐 $i$ 处配对、选色。给定圈 $C$，取活动平面的概率是
$$
             \frac{2\cosh(\mu w_C)}{a_C}
                         =\frac1\alpha+(1-\tfrac1\alpha)c_C.
$$
另一种在每条段上先展开 $1+(\cosh(\mu w_\gamma)-1)X$，$X=|Ps_i|^2$。标记段一定用活动平面；对未标记段把一再写成 $X+(1-X)$，两项分别给活动平面和正交补。给定标记后未标记段选择活动平面的概率是 $(1+t)/(\alpha+t)$。两种算法对任一预选段的选色概率相同，因在该段收缩中插一次平面投影，所有旋转与它对易。故逐段有条件等式
$$
      \mathbb E_\mu[c_{C(\gamma)}\mid\text{资料}]
        =\mathbb E_\mu\!\left[M_\gamma+
                (1-M_\gamma)\frac{t}{\alpha+t}\,\middle|\,\text{资料}\right].
                                                                    \tag{2}
$$
这里 $C(\gamma)$ 是补齐后包含它的圈。以端点读数乘 (2)，把左端按所有根点相加，每条边副本的权 $c_C$ 在两端相同。因此将该步的外邻读数换成根读数后和不变。根读数乘 (2) 后按所有回段求和，得到 (1) 右侧；舍去原端点侧第二个非负量即可。对所有根点取平均后用平移不变性。一般非负函数可先截断。

## 条件一次标记

沿用 $B_j,\pi_j,\delta$。$\pi_1>0$ 由直绕圈。置
$$
                 C_N(\beta)
                      =1+3\beta+\frac{9\beta^2+6\beta}{\alpha+1}.
$$
当 $\delta$ 充分小时，
$$
 \boxed{\qquad
       B_1\ \ge\ \frac{\beta^2}{2(N+2C_N(\beta))}-O(\delta).
 \qquad}                                                           \tag{3}
$$
在[未标记回段的升维计算](marker.md#未标记回段)里，对剩余配分再微分一次。若 $W=\beta\sum_{l\sim i}U_l$，二次导数只在根的实场因子 $e^{\sqrt S W}$ 上取，$S=1$ 时给 $(W^2-W)/4$。每份正交边缘是正概率，且 $W$ 的均值非负。故 $m=k-t$ 有
$$
        \mathbb E_\mu[m\mid t]\le3\beta,\qquad
        \mathbb E_\mu[m(m-1)\mid t]\le9\beta^2 .
$$
令 $t=1$ 时在该段两个端点等概率选一枚，记作 $J$。在 (1) 取 $f(l)=l$，得到
$$
   \mathbb E_\mu[k_J\mid t=1]
       \le \frac1{\pi_1}\mathbb E_\mu k\frac{(\alpha+k)t}{\alpha+t}
       \le C_N(\beta)+O(\delta).
                                                                    \tag{4}
$$
具体地，$t=1$ 时被积函数是 $k+k(k-1)/(\alpha+1)$。其余项用上两式和[标记的下降矩 (3)](marker.md#第一标记以后的误差)合计为 $O(\delta^2)$，且 $\pi_1\asymp\delta$。

固定这条被标记的段，余图根场是 $\beta U$ 加在每个外邻。$B_1$ 等于这些图上 $\frac12\langle W\rangle$ 的平均。对原邻点 $J$ 的 $U_J$ 插入，取一枚新的根场腿与它直接配对，权为 $\beta/(N+2k_J)$。确实选定该腿抵消阶乘，新增加的一对只在点 $J$ 改动配对分母，已用的访问数和余图原有的访问数合计恰为 $k_J$。全部其余项非负，因其它场腿之间的路只用 $U$，未指定色的闭圈仍给正权。故
$$
             B_1\ge\frac{\beta^2}{2}
                         \mathbb E_\mu[(N+2k_J)^{-1}\mid t=1].
$$
用 Jensen 和 (4) 给出 (3)。

## 两个分量数的温区

若 $\beta\to b>0$、$m_*(b)=0$、$\mu\downarrow0$、$L,H\to\infty$，则
$$
        \delta\to0,\qquad
        B_0-B_\circ\to0,\qquad
        B_\circ\to 3b\langle s_0\cdot s_{e_1}\rangle_b .
                                                                    \tag{5}
$$
确实[补全记录](marker.md#零磁化下的小参数)的相对熵除以体积趋零，参考温度可直接换成 $b$，只多付 $C|\beta-b|$。其平移不变局部极限都是 $b$ 处 Gibbs 态。可用[固定区的相对熵下界](../../../ising-to-o-n/work/continuity/glue.md#比熵比较)的论证，具体地将任一固定窗与有限外部测试支撑作正密度的互不相接平移。给定各内窗以外，参考律在各窗上是独立的原 Gibbs 核，故相对熵支配各窗条件熵之和。按每窗只保留所需的有限外部资料，由凸性费用更小。除以窗数后趋零，由 Pinsker 可传局部 Gibbs 等式。按[平移不变态分类](../../input/README.md#哪些温度必须分清)极限是同一参考态。由此 $\delta,D\to0$，其中 $D$ 只读正交补。合用[温度式 (1)](winding.md#完整圈)、[一次标记 (6)、(7)](marker.md#未标记回段)及 $B_j$ 的一致上界，得到 $B_0-B_\circ\to0$。

在 $N=3,4$，由[球形界及格林值估计](../doubling/balance.md#真实温度和环境变化)，上式的 $b$ 分别小于 $0.730,0.982$，近邻点积至多 $0.3406$。在四分量、$\beta\le0.982$ 有 $N+2C_N(\beta)\le22$。所以在 (5) 所述极限下，
$$
     \liminf(1+B_1-B_0)
       \ge 1+b^2/44-3b\cdot0.3406>0.016
                         \qquad(N=4).
$$
右端关于 $b$ 在所给区间递减。三分量时只用 $B_1\ge0$ 已有严格大于 $0.25$ 的下界。$j\ge2$ 时，两种分量数直接以 $B_j\ge0$ 得到更强的相对下界。故沿上述极限凡参数充分靠近时，
$$
 \boxed{\quad
        \partial_x g_V\ge c_N\,\mathbb E_\mu t-(B_\circ-B_0),
             \qquad c_3=0.24,\quad c_4=0.01 .
       \quad}                                                       \tag{6}
$$
事实上对每个 $j\ge1$ 均有 $j+B_j-B_0\ge c_N j$，用[钉点式 (5)](marker.md#未标记回段)。按紧性，在全无磁化的任一正紧温区可统一取小参数和大周期；在假设有序分支的无磁化右端附近也可统一使用。

例如若 $\beta_*<\beta_c$，则在任一 $[\beta_*,b]\subset(0,\beta_c)$、$b>\beta_*$，不能在整个区间所有充分小 $\mu$ 和充分大周期上有 $B_\circ-B_0\le(c_N/2)\mathbb E_\mu t$。否则用[沿等增压曲线的限制](winding.md#沿等增压曲线的实际温度限制)，由 (6) 得 $\partial_x g_V/g'_V$ 在曲线上至少为 $c_N/4$，起点的 $s_V$ 却可任意小。这里随 $u$ 先固定小水平，要求周期够大使 $\mu H$ 大。仍缺正交钉点差的上界；三分量、四分量的 (6) 没有决定真实变温的符号。
