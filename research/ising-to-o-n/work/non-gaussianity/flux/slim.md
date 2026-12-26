# 薄方柱中段的条件角流给出的增压判据

**研究推导，待复核。** 固定有限 $N\ge3$，三维最近邻零场球面，$\beta>0$，$m_*=0$。在唯一平移不变态上取[真实端面和侧壁](tube.md)以及[中间一段整面流](double.md#乘积公式) $\mathcal I$。设
$$
        P(L,d)=\frac{\mathbb E|\mathbb E(\mathcal I\mid\sigma)|^2}{A d},
              \qquad
        B(L,d)=\frac{\mathbb E|\mathbb E(\mathcal I\mid\sigma)|}
                               {\sqrt{A d}} .
$$
固定 $p>1$，取固定充分小的 $\alpha>0$，$d=\lfloor\mu^{-\alpha}\rfloor,\ L=\lceil d^p\rceil,\ A=L^2$。则对 $\mu\downarrow0$，有固定 $\epsilon>0$，
$$
       \boxed{\qquad
          g(\mu)/\mu^2
            \lesssim P(L,d)+\mu^\epsilon
            \lesssim B(L,d)^{2/3}+\mu^\epsilon .
          \qquad}                                                  \tag{1}
$$
这里 $g$ 是同一平面的体化学势增压。因此用[两侧梯度乘积 (2)](double.md#乘积公式)求 $\mathcal I$ 的条件均值时，只须在这些尺度上取**一次**绝对矩。给定资料仍包括全部真实侧壁。结论不曾将它们改成自由侧边。

## 整座方柱的角代价

记 $D_* =D\times\{1,\ldots,3d-1\}$，$J_*=\sum_{k=0}^{3d-1}\mathcal I_k$，$C_*$ 为同一批竖边上 $\beta (J S_k)\cdot(J S_{k+1})$ 的和。写 $\sigma$ 为全部一步外邻自旋。则

$$
    \frac{2g(\mu)}{\mu^2}\ \le\
        \frac{\mathbb E_\pi[C_*-\operatorname{Var}(J_*\mid\sigma)]}
                  {3Ad}+O(\mu^\epsilon).
                                                                    \tag{2}
$$

在大偶周期立方体中按 $(L+1,L+1,3d)$ 平铺这些内盒，边界零头舍去。每处竖边只计一次，未接触任何内盒的竖边占 $O(1/L)+o(1)$。设周期为 $M$，体积为 $V$，$n=Ad$。按[有限盒的代价 (3)](../../continuity/pressure-stiffness.md#一有限盒的代价)用恒定时间偏移 $\mu$，固定全部盒外自旋先对各盒积分、取模，得到
$$
      \log\frac{Z(\mu)}{Z(0)}
        \le\log\mathbb E_0 e^{\mu^2 H/2}+C V\mu^3 n^2 ,
        \qquad
      H=\sum_{\rm 竖边} c_b-\sum_{\rm 盒}\operatorname{Var}(J_*\mid\sigma).
$$
这里 $\mathbb E_0$ 为未偏移环面律，$c_b$ 是上文的单边接触项。每盒对数展开的余项至多 $C\mu^3 n^3$，因为 $\mu n$ 小，至三阶的导数按相接边数的相应次幂估计，盒外边直接逐边展开。接触项的条件均值由 Jensen 换回原值。

有 $H\le CV$ 且 $\mathbb E_0 H\ge0$，因为每盒的平均条件方差至多为原方差，相位曲率非负，剩余接触项期望亦非负。故按 $e^{\mu^2 H/2}$ 改权的相对熵至多 $CV\mu^2$。对数项至多为 $\mu^2/2$ 乘改权后的 $H$ 均值。用[整根自旋耦合](../../uniform-phase-diagram/center/hamming.md#结论)，每个不同的点只影响有界个盒，每盒方差绝对值至多 $C n^2$，故改回原律时 $H/V$ 的期望改变量至多 $C n^2(\mu^2+1/M)^\kappa$，$\kappa>0$ 固定。取
$$
        2\alpha(2p+1)<\min(1,2\kappa).
$$
对固定参数送 $M\to\infty$，用[周期幂迹的下界](../../uniform-phase-diagram/center/frequency.md#三合并压强)和局部收敛。每盒的平均条件方差至多 $C n$，可以把盒数密度换成 $1/(3Ad)$，合并 $O(1/L)$ 误差便得 (2)。

## 两次梯度近似

记 $a_*$ 为整盒所计竖边的指示表，$\mathcal K$ 为零场相位曲率。按全方差公式，
$$
    \mathbb E_\pi[C_*-\operatorname{Var}(J_*\mid\sigma)]
        =(a_*,\mathcal K a_*)+\mathbb E_\pi|\mathbb E[J_*\mid\sigma]|^2.
$$
有 $0\preceq\mathcal K\preceq\beta I$，且 $\mathcal K$ 消去有限支撑梯度，由相位规范变换。真实边流的协方差也至多 $\beta I$。横截面取 $0\le\chi\le1$，在 $D$ 外为零，距补集至少 $d$ 为一，以斜率 $1/d$ 线性衔接。则
$$
             \sum|\nabla\chi|^2\le C L/d,\qquad
             \sum|\chi-\mathbf 1_D|^2\le C Ld.
$$
取时间表 $u$，在 $k\le0$ 为零，至 $3d$ 时逐步增一，其后 $h=\lceil\sqrt{dL}\rceil$ 步匀速降至零再保持。于是
$$
   (a_*,\mathcal K a_*)\le\beta\|a_*-\nabla(\chi u)\|_2^2
      \le C(Ld^2+A d^2/h+ L d h)
      \le C A d\sqrt{d/L}.
$$

再改用时间差分 $\mathbf1_{[0,3d)}-3\mathbf1_{[d,2d)}$ 的表 $u$，两端为零，$|u|\le d$。$\chi u$ 只在 $D_*$ 内有支撑，因而给定 $\sigma$ 时边流与其梯度的配对均值为零，只须在内盒逐点旋转。对应 $J_*-3\mathcal I$ 的边表减去这份梯度，平方和至多 $C L d^2$。由条件收缩和真实流协方差界，
$$
             \mathbb E|\mathbb E[J_*-3\mathcal I\mid\sigma]|^2
                                      \le C Ld^2 .
$$
代回 (2) 即得 (1) 的第一步。最后按[实角偏移的配分上界](../../uniform-phase-diagram/center/angle.md#二按一个平面比较全部盒子)，$\mathbb E e^{v\mathcal I}\le e^{C v^2 A d}$，故 $\mathcal I/\sqrt{Ad}$ 的四次矩一致有界。条件期望在一次与四次之间插值得 $P\lesssim B^{2/3}$，证明完毕。
