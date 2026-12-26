# 不假设全格距收敛的圆盘共终上界

**原格推论，研究推导待复核。** 三维最近邻零场铁磁 XY 取 $\beta_\chi$ 的自由态。记
$$
    Y_s=\sum_{x\in Q_s}\langle z_0^2\bar z_x^2\rangle,\qquad
    \mathcal E=\{j: 2^{-\sigma j}Y_{2^j}
                           =\max_{0\le i\le j} 2^{-\sigma i}Y_{2^i}\}.
$$
固定充分小的 $\sigma>0$。[真二荷盒和的正幂](../endpoint/power.md)给 $\mathcal E$ 正下自然密度。记 $\bar d$ 为上自然密度。给定任意 $\eta>0$，有 $\mathcal F\subseteq\mathcal E$ 满足 $\bar d(\mathcal E\setminus\mathcal F)<\eta$，使下列结论在**同一组** $j\in\mathcal F$ 上成立。

* 对每个固定 $0<c<C<\infty$，$s=2^j$，全部整数 $cs\le n\le Cs$ 上的零场立方压强余项 $\Pi_n=n^3(p_n-\mathsf p)$ 一致有界。一个方向的零绕数质量有正常数下界。时间及另外两边均在该范围的矩形环面，其归一化热迹的对数也一致有界。
* 对同一固定倍率范围，在全部实半径 $cs\le R\le Cs$，有
  $$
                D_*(R)\le J(R)\le C_{c,C} .
  $$
  这里 $J$ 是[相切盘](board.md)中的一只盘对同排前面全部分离盘的互信息，$D_*$ 是平均圆盘的扣周长熵。常数可依赖保留集。
* 对[快速缩角的共用势](../selection/disk.md#一张表)，每个固定的紧支时间窗及两半径标签、每个固定 $D<\infty$，有
  $$
         \sup_{j\in\mathcal F\ \mathrm{充分大}}\,
               \sup_{|t-j\log2|\le D} M^0(t)<\infty .
  $$
  取 $\eta<\underline d(\mathcal E)$，其中 $\underline d$ 表下自然密度，便得到
  $$
         \boxed{\qquad\liminf_{t\to\infty}M^0(t)<+\infty .\qquad}      \tag{1}
  $$
  这给出[快速缩角 (3)](../selection/disk.md#只需一列受控半径)的第二项，未使用该处的第一项。

**证明。** 按[纪录半径的柱曲率 (1)](../operator/cylinder.md#结论)选择 $\mathcal F$。这个输入不需要磁场全格距收敛。其[空盒吸收](../operator/absorb.md#正密度的真实质量)使用[单根命中](../twoleg/density.md#结论)，以[固定磁化区间](../operator/pressure.md#在磁化的固定倍率上收取对数长度)选场，先得化学势增压在一个正频率的上界，再比较长短柱。

记 $r=\lfloor cs/64\rfloor$，$j$ 充分大时 $r$ 趋于无穷且与 $s$ 有固定倍率。由该输入，$\mathcal T_r\le C_c$。用[单柱给压强](trace.md#只要求一只柱)及每点压强沿边长不增，
$$
    \Pi_{32r}\le C\mathcal T_r,\qquad
    \Pi_n\le (n/(32r))^3\Pi_{32r}\qquad(cs\le n\le Cs).
$$
矩形环面的热迹对数不超过体积乘以最短边立方压强与体压强的差，见[压强比较 (4)](../../continuity/winding.md#热迹和压强)。零绕数下界由[单点质量](trace.md#单点质量)。小的有限多个长度单独放宽常数，涉及的周期图只取已定义的尺寸。

再取[单一压强的圆盘上界 (1)](scale.md)中的常数 $c_0$，把该处的边长取为 $m=\lfloor c_0 c s\rfloor$，上倍率取 $2C/c$。则区间 $[m/c_0,(2C/c)m/c_0]$ 覆盖 $[cs,Cs]$。刚才的压强上界可以在更小的固定倍率 $m/s$ 上用，故 $J$ 一致有界。最后按[时间窗的定义](../selection/transport.md#读数)，$M^0$ 只在 $e^t$ 的若干固定倍率处对 $D_*$ 作非负平均，直接得到第三条。

本页不对未知间隙中的压强求和。后续用[任意区间的真二荷增长](bound.md)可另得全部半径及双侧费用的统一上界。用于全格距选择的这一项只需要 (1)。
