# 稀疏面给定后窄环与远端的条件互信息

**条件定理，研究推导待复核。** 沿用三维零场自由 XY 在 $\beta_\chi$ 的 W、U 和[选面分隔](separator.md)的记号。以下把原来分居两侧的两端之一换成**包含所选面**的整个真磁环。所选面本身固定，平均只用在比较信息量的辅助半径上。

## 几何与结论

令 $D$ 是关于原点的有界星形开集，边界 $\Sigma$ 的径向函数为正的 Lipschitz 函数。径向函数的正下界、上界和 Lipschitz 常数均由固定几何常数控制。例子有球、立方体及其足够小的光滑共形运动。用立方体六面作径向参数，在每面用[嵌套选择](surface.md#结论)的 $k$ 份独立计划。也可用其它固定个双 Lipschitz 方形像覆盖 $\Sigma$，保留一致双 Lipschitz 常数。在 $\Sigma$ 上得到紧集 $E=E_k$，用 $\mathcal E=\mathcal J_E$ 表其磁场芽。定义
$$
 \begin{aligned}
       \Gamma_u&=u\Sigma,\qquad \mathcal G_u=\mathcal J_{\Gamma_u},\\
       \mathcal C_h&=\mathcal M\big((1+h)D
                                     \setminus(1-h)\overline D\big),\\
       \mathcal A_b&=\mathcal M((1-b)D),\\
       \mathcal B_b&=\mathcal M\big(Q_C\setminus(1+b)\overline D\big).
 \end{aligned}
$$
$Q_C$ 固定，按开盒使用。取 $k\ge2$，$0<h<b/8<1/32$。全部条件均包含选集计划，互信息取计划平均。

任意预定 $d,m>0$，只要 $h\ge k^{-d}$，可选固定的稀化指数 $\theta>0$，使
$$
 \boxed{\quad
   I(\mathcal C_h:\mathcal A_b\mid\mathcal E)
     +I(\mathcal C_h:\mathcal B_b\mid\mathcal E)
                   \le C_m k^{-m}+C b^{-C_0}h .
       \quad}                                                       \tag{1}
$$
$C_0$ 只需依赖模型和固定几何界。特别地，若 $b\ge k^{-d_0}$，可先取 $d$ 足够大，令 $h\asymp k^{-d}$，再选 $\theta$，使两项都为 $O_m(k^{-m})$。可把条件换为 $\mathcal E\subset\mathcal K\subset\mathcal C_h$ 中的任何 $\mathcal K$，因为链式法则给出所需的单向不等式。没有假设一般的增加条件会降低互信息。

## 接近分隔面的两端

先将[选面分隔 (1)](separator.md#结论)中两端到 $\Sigma$ 的间隙放宽为 $c k^{-d}$，$c>0$ 固定，仍限制两端在固定盒内。结论是对任意指定 $m$ 有
$$
       I\big(\mathcal M(A_-):\mathcal M(A_+)
                              \mid\mathcal E\big)\le C_m k^{-m} .   \tag{2}
$$
以下核实依赖关系，$k$ 固定后再让格距 $1/l$ 趋零。

* 在[面片命中](surface.md#从首入到一棵树)中，每个格距面片上的停点距两个端点都至少 $c' l k^{-d}$。取 $t_0=\lceil C_1\log_B(2+k)\rceil$，$C_1>4d$ 且足够大。这样[再访所用各档 (2)](tree.md#一段深度中的再访)的半径都远小于该距离，$l B^{-t_0/4}\le s=|x-y|_\infty\le C' l$。对后代停点，按[同时建立树](tree.md#同时建立树)取初始点到目标至少 $s/2$ 的方向，全部后代到目标至少 $s/3$。候选停点用三维网格时的计数只付 $(1+l/r)^3$，$r=\lceil l B^{-2t}\rceil$，仍为 $s/r$ 的固定幂。档数正比于 $\log(s/r)$。故该证明中的例外仍为 $C B^{-c_1t_0}$，$c_1$ 与 $k$ 无关。按[保留质量的二阶估计](tree.md#嵌套-bernoulli-选择)，先放大 $C_1$ 再取 $2\theta C_1<1/2$ 且 $\theta$ 足够小，可给普通桥未命中率 $C_M k^{-M}$，$M$ 任意预定。
* 在[两端的辅助白表](separator.md#原格上的任意远端)中，取共同格网，原盒半径 $\asymp k^{-d}$ 且比例充分小，共 $O(k^{3d})$ 盒。十六倍盒仍各在相应一侧，与 $\Sigma$ 留有 $\gtrsim k^{-d}$ 间隙。自然单位改为 $l_*=\lfloor l k^{-d-2}\rfloor$，各环内半径为 $\asymp k^2$ 个自然单位。对白环用[正精度分隔](../paths/height.md#结论)第二种范围。每环只遇到有界多个已给的原盒，其余已给原盒在外端作私有处理，重合辅助白表的数目也有界。按共同格网逐盒揭露，故允许的硬角长方体数和附加白表总精度常数均与 $k$ 无关。所得任意快降足够支付全部原盒数。
* 在[硬角旁的两张白表 (1)](../separated/raw-touch.md#记录与结论)中，硬角域只取在距 $\Sigma$ 充分小的 $c'k^{-d}$ 邻域内。用 $l$ 单位，精度 $T\lesssim\chi_l/\chi_{l_*}$ 与邻域费用 $Q_s$ 都至多为 $k$ 的固定幂乘常数。前者由正规变化，后者由全部辅助表距硬角域至少 $c''lk^{-d}$ 得到。故[原格估计 (3)](separator.md#原格上的任意远端)中只需用依赖 $d$ 的固定幂 $L$，再令 $M$ 足够大即可。
* 最后按[开邻域先填满再收缩](separator.md#开邻域先填满再收缩)取极限。内部偏移网格和缩格比例均可在固定 $k$ 后任意细化，不花额外幂。有限小 $k$ 由[正隙信息界](../transmission/cost.md#结论)吸收，先将条件和一端并为同一份记录。

这证明 (2)。由于各径向面与相邻径向面的距离有相对伸缩量乘固定常数的下界，得到
$$
       I(\mathcal G_{1-2h}:\mathcal B_b\mid\mathcal E)
            +I(\mathcal G_{1+2h}:\mathcal A_b\mid\mathcal E)
                                     \le C_m k^{-m}.                \tag{3}
$$
这里对每张近面只需用足够窄的开邻域作上盖。

## 固定截面与辅助半径

记 $u_\pm=1\pm2h$。用[开缓冲区的分隔](../entropy/domain.md#开集)及收缩环带的逆向鞅，$\mathcal G_u$ 使 $uD$ 内外条件独立。它同时属于两侧的开记录，用[微小伸缩](separator.md#闭合边界的全部磁场芽)即可。先考虑外端 $\mathcal B_b$，由链式法则及 $\mathcal G_{u_+}$ 的分隔，
$$
 \begin{aligned}
 I(\mathcal C_h:\mathcal B_b\mid\mathcal E)
 &\le I(\mathcal G_{u_-}:\mathcal B_b\mid\mathcal E)
                + I(\mathcal C_h:\mathcal B_b\mid\mathcal E,\mathcal G_{u_-})\\
 &\le I(\mathcal G_{u_-}:\mathcal B_b\mid\mathcal E)
                + I(\mathcal G_{u_+}:\mathcal B_b\mid\mathcal G_{u_-}).
 \end{aligned}                                                       \tag{4}
$$
末步先将 $\mathcal E$ 并入第一端，增读 $\mathcal G_{u_+}$，其余项由分隔消失。内端同理交换 $u_\pm$。

令 $v\in[1+b/2,1+3b/4]$，$\mathcal V_v=\mathcal M((v\overline D)^c)$。定义 $H(z)=I(\mathcal G_1:\mathcal V_z)$，$z>1$。则
$$
 \begin{aligned}
        I(\mathcal G_{u_+}:\mathcal B_b\mid\mathcal G_{u_-})
        &\le I(\mathcal G_{u_+}:\mathcal V_v\mid\mathcal G_{u_-})\\
        &= H(v/u_+)-H(v/u_-).
 \end{aligned}                                                       \tag{5}
$$
等式由 $\mathcal G_{u_+}$ 的分隔和 W 的伸缩不变性。$H$ 非负单调递减，在所用区间由 $C b^{-C'}$ 上盖。确实对有界部分的有限磁柱先用[正隙信息界](../transmission/cost.md#结论)、数据处理和相对熵下半连续，再用可数穷尽。该界允许远端任意大，只对小端的直径计费。

左边不依赖 $v$。以 $dv/v$ 在所列区间作归一平均，右边两个等长对数区间错开 $\log(u_+/u_-)=O(h)$，故平均值至多 $C b^{-1-C'}h$。内端取 $v\in[1-3b/4,1-b/2]$，用 $\mathcal M(vD)$ 和 $z<1$ 的递增函数 $I(\mathcal G_1:\mathcal M(zD))$，相减顺序反过来。结合 (3)–(5) 即得 (1)。

这里得到了固定面上的信息界。只有普通桥稀读用计划平均，辅助半径并没有进入所选的真场记录。
