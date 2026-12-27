# 有限尺度的标准柱、硬端曲率及一臂

研究推导，待复核。取[齐次场定标 (1)](oath.md#加权远对平方和及齐次场定标)、[相对幂](turn.md)及[收缩势段](stair.md)的共同参数。结论在 $R\in\mathcal R_1$ 上。以下 $T_r^\circ,\mathcal T_r,B_R,\theta_R$ 沿用[原表硬端](beam.md)，$H(R),W_R$ 沿用[真硬端及一臂](../passage/scale.md#结论)。

## 条件曲率

在所选子段舍去相对测度 $O(W^{-1})$ 后，
$$
     T_R^\circ+\mathcal T_R\le C_D
                 \quad\text{除去 }O(R^{-D})\text{ 的原表概率},
       \qquad
         \theta_R\le C a_R,\quad
         \|B_R(0)\|_p\le R^{o(1)}a_R .                            \tag{1}
$$
其中 $D$、$p$ 各任意固定。按[正场单根 (1)](mast.md#结论)使用时只须 $R^{1/h_0}$ 至 $R$ 的步长。普通相对幂、时间及跳步输入均在[有限段证明](turn.md#普通相对幂与二荷比)取得。窗校正 $W_i$ 可临时采用固定 $N$ 下趋零的共同斜率，读到的最小门槛仍有 $m_s^*\asymp\sqrt{g_s}$，因为[轴向预测](mantle.md#平均方向的频率)对所有较小格距有效。故带场单根的原门槛和常数都可固定。

[硬端普通正矩及格胞 (1)–(3)](dock.md#结论)的改点数期望增至多 $W^2$，这是次幂。其 $d_p$ 取所有满足 $\mathcal R_1$ 的允许参数和格距列的上极限，用[正矩比较的取列](rung.md#初步幂与记录)即有对角实现列。$R/2$ 仍允许。整格角二点的正矩及短段变差均由[有限范围正矩](rung.md)提供，窗内星点无需对无穷求和。可用同一个对角表同时处理正场单根与这里的窗折扣。

对[曲率的记录反证](beam.md#中间带上的入口)须先变更记录，否则不能排除旧最大点停在不允许的格距。定义
$$
            T^\dagger(R)
              =1+\max_{1\le t\le R}(t/R)^{1/2}\lambda T_t^\circ .
$$
若此量沿某列无界，取达到最大值的 $r$。由裸相位费用 $T_t^\circ\le Ct$，有 $r\gtrsim R^{1/3}$，故 $r\in\mathcal R_1$。记 $T=1+\lambda T_r^\circ\to\infty$，则
$$
                  \lambda T_t^\circ\le(r/t)^{1/2}T
                                              \qquad(t\le r).
$$
取二进 $j\asymp r/T^{1/3}$，有 $j\gtrsim r^{2/3}$。对 $l\asymp c r$，以[内窗加齐次场](beam.md#在内窗另加齐次场)的 $V_l$ 记硬端均值的四次历史上盖。仍有
$$
         V_l\lesssim_c \bar m(h_j)+T/(h_j r^3)\lesssim_c a_j .
$$

确实 $V_l$ 在更小的每个 $t$ 仍付 $(t/l)^4$，场误差至多另付 $(r/t)^{1/2+3}$，可直接取最大。原 (4)、(5) 中最外层的费用只读固定倍的 $r$，故 $\lambda T_{\lfloor r/10\rfloor}^\circ\lesssim T$。令 $s\asymp r/T^{5/12}$，仍有 $s\gtrsim r^{7/12}$，原单根门槛成立，因为 $a_s/a_j\gtrsim T^{1/24}$。所以 (5) 给
$$
           T-1\lesssim (r/s)^2+2^{-c r/s}(r/s)^2 T+o(1),
$$
矛盾，故 $T^\dagger(R)$ 一致有界。前述 $V_l$ 上盖在非记录点也由 $T^\dagger$ 直接得到，只需改取 $j\asymp R$。最后按[从均值到给定表](beam.md#从均值上盖到给定表)，所有需要的子尺度均在 $\sqrt R$ 至 $R$ 的固定倍数内，故可迭代到裸相位底层，得 (1)。

## 真图

取两个正间隔子段，距离 $\asymp q$，左段可含非好参数。右段取 (1) 的一个好点，给定表的环带曲率可在[传回真图](stair.md#将原表曲率传回真实硬端)中取尾幂二，恰得
$$
                       H(R)\le C
$$
于整个左段。若左段也取好参数，有
$$
               W_R\asymp \theta_R\asymp a_R,\qquad H(R)\asymp1 .    \tag{2}
$$
证明见[真图一臂](../passage/scale.md#一臂)，双角边际的识别用[严格易面方向态](../track/phase.md#给定被动坐标)。

## 真图的严格小接线

在上述较左子段再分两段。在其右侧的好点取[真硬端的有界局部变量](../passage/marker.md)。由 (2) 取任何固定倍率，局部密度一致有上界。两边际的弱解误差由[厚层 (1)–(3)](../passage/belt.md#单表代价)给
$$
           C^k\sum_i C W^6(1+s_i)^C\exp(-c s_i/W)
$$
或取平方根。这里在弱轴换色之后两条余路的几何求和各至多 $C W^3$，单点正势 $v$ 展开为额外活动平方腿，不改变换色。于是对每个 $s_i\in\mathcal R_1$，固定 $k$ 的极限无误差。

沿[有界变量的牛顿核反证](../passage/wire.md#局部变量的极限)，最大相关可用[方向混合估计 (2)](mist.md#最大相关)，位移差对每一纯相都沿原证明，再直接平均，因方向间均值的协方差与位移无关。故
$$
              \lim_{b\to\infty}\ \sup_{\{s\in\mathcal R_1\}}
                   \limsup_n\sqrt b\,T(Q_s,S_{bs})=0 .
$$
这里上确界也取在好点选择及子列上。确实原文 (3)–(5) 所用的常数在全部固定编号极限统一，故若极限随 $b$ 改变，仍可在第二步随编号倍率改变极限场。

取 $b$ 足够大，对任一 $R\in\mathcal R_1$ 和任意固定 $\sigma>0$，在 $R^\sigma\le s\le R$ 上一致有 $\tau(Q_s,S_{bs})\le b^{-1/2}/2$。于是[真实串联 (1)](../passage/chain.md#无须真实增边)及末段固定形状界给
$$
     T(Q_s,S_R)\lesssim (s/R)^{1/2+\epsilon}
                            \qquad(1\le s\le R/8) .                 \tag{3}
$$
先在 $s\ge R^\sigma$ 取指数 $1/2+\log_b2$，然后选 $\sigma$ 小，对更小的 $s$ 放大内盒即得某个 $\epsilon>0$。用 $\tau$ 对活动表的单调性，(3) 对前述最后两段中较左的**全部点**成立，也保留原文的被动正场、被动正钉和其它允许弱化。至此及下游用到[三向钉扎](../shield/orthogonal.md)的地方，单点势的处理见[单点版区间](../track/interval.md)。
