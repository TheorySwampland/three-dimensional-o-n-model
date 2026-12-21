# 由普通开迹上的响应下降直接估计物理四阶量

**研究推导，待复核。** 取有限无自环零场铁磁 XY 图，$z_x=e^{\mathrm i\theta_x}$，各点先验为均匀概率，每条边作用为 $J_{uv}\cos(\theta_u-\theta_v)$。以下仅要求图的最大度数及边强度有固定上界。记
$$
 G_{ab}=\langle z_a\bar z_b\rangle,\qquad
 H_{ab}(y)=\langle z_a z_b\bar z_y^2\rangle,\qquad
 F_{ab}(p)=p_ap_b G^{p}_{ab},\qquad J_{ij}^{p}=p_ip_jJ_{ij}.
$$
$G^p$ 在 $J^p$ 上计算，$0<p_i\le1$。各读数允许外端重合，外端换成非负向量时按系数求和。取非零 $f\ge0$ 并写
$$
 M=z_f,\qquad m_x=G_{xf},\qquad m_x(p)=F_{xf}(p),\qquad
 V=G_{ff},\qquad D=V^2-\tfrac12\langle |M|^4\rangle
            =-\tfrac43\kappa_4(\Re M).
$$
与[混合命中](../competition/bubble.md)相同，目的是让四条外腿共用一个窗。这里把一次停止换成在下降区间内的积分。右侧有物理的 $D$，另外的误差只用确定性的二点与荷二三点函数。

## 有限图比较

令 $S$ 为任意非空标记集合，要求每个 $u\in S$ 都有 $m_u>0$。对任意 $l_x\ge0$ 支于 $S$，任意 $b\ge0$，
$$
 \boxed{\quad
 \sum_{x\in S}l_xm_x^2
 \le C\left[
 bD+\sum_y H_{ff}(y)
 \max_{u\in S}\sum_{x\in S}
       \left(\frac{l_xG_{ux}}{m_u}-b f_x\right)_+ H_{xf}(y)
 \right] .
 \quad}                                                              \tag{1}
$$
常数只依赖度数和边强度上界。$l$ 可以是指标。若 $l_x=1$ 于 $S$、$f$ 为大盒等权，选择 $b$ 足够大就只留下 $u$ 附近的一小块。内层求和没有远距离的绝对值误差。在第二项之前没有磁四点接近 Wick 的假设。

## 单点导数

记 $q_y=p_y^2$。有
$$
             0\le\partial_{q_y} F_{ij}(p)\le C H_{ij}(y).            \tag{2}
$$
左端由 Ginibre 单调性。用[普通单访](../../switch/visit/ordinary.md)，在 $J^p$ 上将总质量 $F_{ij}(p)$ 的普通链按是否碰到 $y$ 分开。碰到的质量为 $p_i p_j H^p_{ij}(y)$。避开的质量随 $q_y$ 不增。事实上若 $y$ 是外端则避开项为空。其余情形对避开 $y$ 的每条带时间开迹，步权和外端权不依赖 $q_y$，剩下[真空配分比](../../large-charge/twotrail.md) $Z(J^{ps})/Z(J^p)$，这里 $s$ 是消耗后的相对半径且 $s_y=1$。对 $q_y$ 求对数导数，用 $s_j\le1$ 及 $G^{ps}_{yj}\le G^p_{yj}$ 得非正。对未消耗的点不需要严格单调。

只需控制碰到项的导数。不动其它半径，先取 $q_y=1$，在该点的有源分子中令 $n$ 为含 $i,j$ 原外腿的半度数。由拆点与反向，碰到项的分子改为 $q_y=t$ 后每项乘 $t^n$，且 $n\ge1$。具体地，在原来两个端头都连到 $y$ 时，把由负端到 $y$ 的那段反向，补上两枚负 $y$ 腿，使物理源为 $i+j-2y$。这两枚新腿不乘 $p_y$，边重数不变。同址标签相消只在读源时进行，计算次数仍读原有的外腿。因此分子导数至多把 $q_y=1$ 的分子各项乘 $n$ 后求和。分母导数是非负的，分母从 $1$ 改到 $t$ 的比值至少为 $\exp(-\sum_{v\sim y}J_{yv})$。按[固定总荷的重数界 (5)](../../large-charge/encounter.md#反向后的边重数)，在源 $i+j-2y$ 下 $n$ 的均值一致有界。该证明对 $0\le J_e\le J_*$ 一致，因为 Bessel 级数中 $I_k(J_e e^c)/I_p(J_e)$ 在 $k\ge p$ 时没有零强度奇性，$k<p$ 的项以自身的 $I_k(J_e)$ 比较。最后用 Ginibre 把其余半径增至一即得 (2)。若有源分子为零，直接读零质量。

## 时间与换终点

采用[普通开迹的时间密度](../competition/stop.md#连续时间与改换终点)。记 $R_{ab}$ 为总质量 $G_{ab}$ 的普通开迹测度，$R=R_{ff}$，$q_x(t)$ 是一减去在 $x$ 已消耗的总时间。当前位置为 $y=I_t$，此时只有 $q_y$ 以速率一减少。以下积分只到实际终止，终态半径记作 $r$。由[删迹后再加一条腿](../competition/capacity.md#高斯反设下的稀疏集合)，
$$
 \begin{aligned}
 R\!\left[\int \partial_{q_{I_t}} F_{ff}(p(t))\,dt\right]&=D,\\
 R_{fx}[m_x(r)]&=\tfrac12 H_{ff}(x)\le\tfrac12 m_x^2,\\
 R\!\left[\int \mathbf1_{\{I_t=y\}}\,dt\right]&=\tfrac12 H_{ff}(y).
 \end{aligned}                                                       \tag{3}
$$
第二行用[同汇点次乘性](../../switch/visit/bridge.md#软二矩)。第三行也可在 $y$ 切开时间，把前段作为 $R_{fy}$ 的完整链，后段求和给 $m_y(r)$，再用第二行。见[同一切口](../../embedding/association/three-loss.md#按实际时间展开)。整个论证允许反复到达同一个点。

固定 $\theta=3/4$。在 $f\to x$ 的链上只记录 $m_x(p)\ge\theta m_x$ 时的下降。用 (3)，这部分的积分质量至少为
$$
 R_{fx}\big[m_x-\max(m_x(r),\theta m_x)\big]
 \ge \tfrac{1-\theta}{\theta}R_{fx}\big[(\theta m_x-m_x(r))_+\big]
 \ge \tfrac1{12}m_x^2.                                              \tag{4}
$$
第一步对 $m_x(r)\ge\theta m_x$ 只用非负性。与停时换终点相同，在时间切口的前段密度中，未来指向 $x$ 和指向 $f$ 分别给 $F_{yx}(p)$ 和 $m_y(p)$。因此 (4) 左端等于
$$
 R\!\left[\int\mathbf1_{\{m_x(p)\ge\theta m_x\}}
       \frac{F_{I_t x}(p)}{m_{I_t}(p)}
                     \partial_{q_{I_t}}m_x(p)\,dt\right].
$$
可逐个停留序号应用 Tonelli，从当前停留内的切口至末尾的全部时间和步列按相对半径重标。当前停留的已用部分只计入前缀。若图不连通，只需保留碰到 $f$ 支撑的分量，分母在实际前缀上严格正。

## 用当前图传播到移动点

乘 $l_x$ 后求和。对每个切口，令 $A=\{x\in S:m_x(p)\ge\theta m_x\}$，$h_x=l_x\mathbf1_A(x)\partial_{q_y}m_x(p)$。在 $h$ 的正支撑上，
$$
 \frac{(G^p(p h))_u}{(G^p(p f))_u}
 \le \theta^{-1}\sum_{x\in S} \frac{l_x G_{ux}}{m_u}\,\partial_{q_y}m_x(p).
$$
用[二点势极大值估计 (2)](../../embedding/transfer.md#二点势的极大值估计)把比值上界乘四传至 $y$。右端可取 $u\in S$ 的最大值。空支撑时被积量为零。将右端系数按 $b f_x$ 截断，得到
$$
 \sum_x h_x\frac{F_{yx}(p)}{m_y(p)}
 \le \frac4\theta\left[
 b\,\partial_{q_y}F_{ff}(p)+
 C\max_{u\in S}\sum_{x\in S}
 \left(\frac{l_xG_{ux}}{m_u}-b f_x\right)_+ H_{xf}(y)
 \right].
$$
此处只在正部项使用 (2)，且导数的非负性允许把第一项求和扩充到全部点。最后按 (3) 第一、三行积分即得 (1)。

这一步没有把整条双副本开迹的命中交给四阶亏损。它以普通路径的平均停留时间为代价，保留了荷二标记。[临界纪录](record.md)给出由此得到的零场磁化率与四阶量的定量关系。
