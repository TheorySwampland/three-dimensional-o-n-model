# 一份临界磁聚点上的升温单位

**原格研究推导，待复核。** 三维最近邻自由 XY，$\beta_c=\beta_\chi$。以下逐份取伸缩不动的临界磁聚点 $Q$。原格列只须给出这一份场，不预设磁场唯一性 W，也不要求任意低能原格读数都由磁场恢复。用粒子涡旋研究中[热级数 T44](../../../../particle-vortex-duality/work/crossover/cumulant.md)至[真实温度 T47](../../../../particle-vortex-duality/work/crossover/repeat.md)的原格公式。本页列明后面各步所需的临界输入。

## 记号

令 $R$ 为单位物理长度的格步数。写 $E_b=\cos\nabla_b\theta$，$b$ 遍历正向键，$\bar E=P_c E_b$ 为全格自由均值，$P_c$ 记临界真空。定义
$$
 \begin{aligned}
  X_l&=\sum_{x\in Q_l}P_c(s_0\cdot s_x),\qquad v_l=(l^{-3}X_l)^{1/2},\\
  p_l^2&=\operatorname{Cov}_c(E_{(0,e_1)}, E_{(le_2,le_2+e_1)}),
            \qquad T_l=l^3p_l,\\
  H_R(g)&=\frac1{R^3v_R}\sum_x g_R(x)\cdot s_x,\qquad
  S_R(f)=\frac1{T_R}\sum_b f_R(b)(E_b-\bar E) .
 \end{aligned}                                                     \tag{1}
$$
$Q_l$ 在格上是最大模盒。$v_l$ 与[两阶接线](../aperture/kernel.md)中的 $a_l$ 可比，在给出 $Q$ 的列上比值有正极限。本目录以 $v_l$ 为磁单位，换回 $a_l$ 时每枚磁腿乘相应比例。这里 $v_l$ 不表示[两端真壁](../pairball/wall.md#两端)的内切口密度。

用 $m_l(A)$ 表临界核把 $A$ 预测到 $\partial Q_l$ 后，在 $Q_{4l}$ 的自由律下取绝对一阶，允许格心平移。令 $\Delta$ 为 $Q$ 的普通磁维数，$e$ 为[首磁单态](../oddgain/simple.md) $\varepsilon$ 的维数，$y=3-e$。粒子涡旋研究中热维数记作 $d$，此处改用 $e$，以免同[正底能量](../flux/weaken.md#结论)混淆。

## 实际热键输入

下列原格界来自[实际热键 Te2 (1)–(5)](../temperature/unit.md#逐聚点结论)及[任意模板 Te4 (2)](../temperature/template.md#结论)。每份聚点不动用[全轨道的结论](../equator/global.md#结论)。

1. 固定 $a_0<3$，对全部 $1\le r\le l$ 有 $p_r/p_l\le C(l/r)^{a_0}$，固定倍率双向可比，且 $m_l(E_b-\bar E)\le C p_l$。对 $r\ge2$ 及支在 $Q_{r/2}$ 的逐格有界内部 $O(2)$ 单态 $A$，若 $P_c A=0$，则
   $$
                         m_l(A)\le C(p_l/p_r)m_r(A).               \tag{2}
   $$
2. 沿给出 $Q$ 的列，任意 $S/R\to c\in(0,\infty)$ 都有
   $$
          \frac{p_S}{p_R}\to c^{-e},\quad
          \frac{v_S}{v_R}\to c^{-\Delta},\quad
          \frac{T_S}{T_R}\to c^y .
   $$
   其中磁式由[临界二点与对角控制](../aperture/cube.md#固定精度的极限)直接求和即有。按 $v_S$ 归一的临界场仍为 $Q$。每个固定正的物理距离以外，各方向的 $(E_b-\bar E)/p_R$ 在 $m_{\lfloor cR\rfloor}$ 中可用同一枚 $\varepsilon$ 的缓缩磁窗制备逼近。具体为先取任意严格正的制备宽度，再沿原列，最后使宽度趋零。制备可用临界的一对互离小磁窗及常数，见[磁单态点的制备](../flux/dilution.md#一只洞)。

这里[四点谱界 T41](../../../../particle-vortex-duality/work/crossover/crossing.md)的前提在单个 $Q$ 已满足。确实 $\Delta\in(1/2,3/4)$，非真空中性及二荷谱至少 $2\Delta$，见[偶词的能量](../stress/fusion.md#只假定共形子列时)及[真二荷率](../pairball/charge.md#固定场的二荷率)。结合[正底下界](../flux/fourth.md)有
$$
        2\Delta<e<\min(4\Delta,11/4)\le 4\Delta
             < \min(L_4,6\gamma)\le d_* .
$$
$L_4>2L_2>4\Delta$ 来自[磁荷严格凸性](../surface/curvature.md)。$d_*=\infty$ 用于无额外物理荷。因而首单态以下不会遇到非磁物理荷的谱。这一比较在[完整物理空间的热层](../temperature/crossing.md#整个物理空间中的第一单态)中用于证明 (2)。

## 在自由壁一阶替换热标

具体给出第二项最后所用的一阶替换。取一对同轴非负磁窗，在单位盒内支撑互离，乘积在原格先对内部群作平均。把窗口按 $\delta$ 缩到零，给两腿各乘 $\delta^\Delta$，用 (1) 的磁单位。乘积减本格真空，再除以 $c\delta^e$，记这份中心化模板为 $A_\delta$。$c>0$ 是[首单态三点](../oddgain/simple.md#两磁点必有严格正耦合)给出的首系数。取起点 $r=\lfloor C\delta R\rfloor$，$C$ 足够大。由临界 Wick、按点积补边和固定倍率磁二点极限，$\limsup_R m_r(A_\delta)\le C'\delta^{-e}$。于是[模板余项和远测试 (2)–(3)](../temperature/template.md#共有的起步尺度)给
$$
 \limsup_R m_{\lfloor bR\rfloor}
       (A_\delta-\lambda(A_\delta) U)
   +\limsup_R p_R|\lambda(A_\delta)-\ell_R(A_\delta)|
             \le C_b\delta^\xi ,
$$
这里 $b>0$ 固定，$U$ 为中心的第一向热键。按[Te2 互离核](../temperature/unit.md#逐聚点结论)，
$$
      p_R\ell_R(A_\delta)
        =\frac{P_c[A_\delta\,U(20Re_2)/p_R]}{p_{20R}^2/p_R^2}
             \longrightarrow 1+O(\delta).
$$
右侧用同一三点式，中心移位相对于远点是 $O(\delta)$。于是 $m_{\lfloor bR\rfloor}(A_\delta-U/p_R)$ 的上极限随 $\delta$ 趋零。各键向应用旋转后的远测试和同一份 $A_\delta$ 即可，$c$ 与测试的方向无关。该证明没有用远场收敛替代自由壁范数收敛。


## 两个无需单盒恢复的预测

若 $A$ 支在 $Q_{r/2}$、$l\ge r$，以下两项都与 $A$ 的上界无关。
$$
 \boxed{\quad
 \begin{aligned}
        m_l(A)&\le C(v_l/v_r)m_r(A)
                         &&\text{若内部权为 } 1\text{ 或 }-1 ,\\
        m_l(A)&\le C(r/l)^{2\gamma}m_r(A)
                         &&\text{若关于两色各自反号均为奇}.
 \end{aligned}\quad}                                               \tag{3}
$$
第一项可直接用[一荷的自由壁余项](../extended/contact.md#一荷的自由壁余项)。也可对 $A$ 在半径 $r$ 的壁预测用[共同转角 (2)](../wire.md#两张角表的共同转角)，只用该处的有限图取相位绝对值。由[接线一荷 (2)](../aperture/kernel.md#两阶接线)得 $C a_l/a_r$。在四倍自由盒作一次切 $4r$ 壁的比较，给预测绝对值的一阶上界 $C m_r(A)$。有界倍率且 $l\le 4r$ 时直接按塔式，$\partial Q_r$ 的边缘仍可用同一比较；$l=r$ 时两边相同。

第二项在 $l\ge 64r$ 时，取 $Q_{4l}$ 自由图及任意外壁 $\partial Q_l$ 上的模一测试 $H$。把 $A$ 换成 $A_r=P_c(A\mid\partial Q_r)$。给全图的两色振幅和开闭，各开簇号独立公平。若有一种颜色没有任何簇同时碰到 $\partial Q_r,\partial Q_l$，翻该色所有碰内壁的簇号即消去 $A_rH$。

余下事件蕴含两色在 $Q_{\lfloor l/2\rfloor}\setminus Q_{8r-1}$ 上各有一枚截断穿越。于是可按此带的开闭事件乘 $|A_r|$ 上盖，不需给定内壁号后的穿越界。将 $Q_{4r}$ 穿界边切掉，保留 $\partial Q_r$ 及此带全部真角。由[有隙删边 (9)](../../ising-ii/annulus/twist.md)及[标准柱界](../cofinal/bound.md)，这两组记录在切前由常数倍切后乘积上盖，带内开闭用相同核生成。切后分别用 $m_r(A)$ 与[截断两色 (1)](../risk/bands.md#两色同时计截断簇)，即得 (3)。$l/r$ 有界的情形同第一项。

因 $2\gamma>1$，(3) 含[流接触 T46 (1)](../../../../particle-vortex-duality/work/crossover/phase.md#一枚奇流)所需的一次幂，特别涵盖带内部行列式的一枚相位微分和任意热团。后文不通过球心处不可见向量的消失取得这一项。
