# 二荷的最低能量等于磁谱下端的两倍

**研究稿，待复核。** 取[二磁腿定则](cumulant.md)的三维临界零场自由 XY、磁高斯和二荷合格子列。允许全部 $3/2<\rho<3$。用 $G$ 表磁二点，$K$ 表二荷二点，$G(e_1)=K(e_1)=1$。在格点先按 $R$ 定标取得分离点极限，以下把该极限中的欧氏距离再送到无穷大。采用[两根独立磁腿](../spectrum/angle.md)的磁质量谱
$$
             G(r)=\int_{[0,\infty)} \frac{e^{-mr}}r\,d\mu(m),
                   \qquad m_*=\inf\operatorname{supp}\mu .
$$
取任一坐标轴作时间，以 $\tau$ 表 $K(te_1)$ 的正能量谱。则
$$
             \boxed{\quad\inf\operatorname{supp}\tau=2m_* .\quad}    \tag{1}
$$
若 $K$ 径向，则其质量谱下端也是 $2m_*$。这里比较的是极限谱，未假定格点有正质量，也没有断言极限下端有原子。若 $m_*>0$，(1) 排除了二荷在两磁粒子阈值以下还有额外的谱。

## 从格点交换传到极限

对互异点 $x,y,u,v$，写
$$
 C(x,y;u,v)=\operatorname{cum}
                       \big(U(x),\bar U(y),Z(u),\bar Z(v)\big).
$$
三点记作 $J(r,s)=\langle U(x)\bar Z(v)\bar Z(w)\rangle$，其中 $r=|x-v|_2,s=|x-w|_2$。在[差向交换 (5)](../../embedding/association/harmonic-hidden.md#普通端移动与背景配对)取 $D=x-y$，$B=u-v$。两行共同的 $K(x-y)G(x-y)G(u-v)$ 消去。两边用相同格点单位 $b(R)^2g(R)^2$ 取分离极限得到
$$
 \begin{aligned}
   &\left|K(x-y)G(x-v)G(y-u)-G(x-y) C(x,y;u,v)\right|\\
   &\qquad\qquad\le J(|x-y|_2,|x-v|_2)\,J(|x-y|_2,|y-u|_2).
 \end{aligned}                                                       \tag{2}
$$
由[双谱公式 (1)](../spectrum/angle.md#只剩一阶角项)前的结论，若 $r$ 在固定的正紧区间上，$t\ge2$，则
$$
                  0<J(t,r)\le C_r e^{-m_*t}/t .                     \tag{3}
$$
事实上在两质量变换中为 $t$ 留一个固定正深度，另一深度用 $r$ 的正下界，余下指数按 $m_*$ 放大。固定深度的绝对积分有限由指数阻尼平方可积和 Cauchy–Schwarz 得到。$C_r$ 在该区间可取同一个常数。

## 两个相距很远的驻留窗口

取 $t>10$。在 $0$ 附近放两个质量一的固定非负光滑小窗读 $x,v$，平移同一对窗到 $t e_1$ 附近读 $y,u$。每对窗的支撑间距固定为正，直径和离各自锚点的距离小于一。记按四窗平均为 $\mathcal A_t$。对任意充分大的整数 $p$ 有
$$
       0\le\mathcal A_t C\le C_p\,G(t-2)^{1-2/p} .                    \tag{4}
$$
重点是常数不随 $t$ 改变。

用[单链项 (4)](cumulant.md#先取两个分开盒内的窗口)和该文末节的几何推广。两枚磁端 $u,v$ 各付 $R^{-3}/\sqrt{g(R)}$ 乘窗函数的权，在这一对端的普通链测度 $\Pi_{uv}$ 下，$\mathcal A_t C$ 为两枚二荷窗按指定次序读数的极限。其被积函数介于零和 $4 T_x T_y$ 之间。这里 $T_x,T_y$ 指按上述两个窗口加权、各除以 $R^3 b(R)$ 的实际时间。测度质量趋向 $\mathcal A_t G(u-v)\le G(t-2)$。

对每一份时间单独有 $\limsup_R\int T_x^p d\Pi_{uv}\le C_p$，对 $y$ 也一样。为核实常数，选奇数 $q\ge p$ 且 $(3-\rho)q>3+\rho$。在 $x$ 窗中对 $q$ 个相距至少 $d$ 的点，用[任意近普通标签估计 (7)](cumulant.md#去掉符号结论的几何限制)。两枚普通端本来相距至少 $R$，故普通边在格点至多 $C g(R)$；不配的普通端只多付 $(R/d)^\rho$。以第一色实磁端和二荷余弦时，实际时间乘积由原矩控制，见[时间公式 (3)](erasure.md#份额和剩余真空)，其中两磁窗可不同，单链时直接各放一枚第一色端即可。得归一化磁端后、未定标时间的上界 $C_q b(R)^q(R/d)^{\rho(q+1)}$。该估计对固定 $q$ 的常数仅用标签最小距离和 $R$ 处合格条件。只在**一份**窗口内部作[分格递推](erasure.md#时间矩的界)，覆盖体积 $O(R^3)$，不支付两窗的相隔距离，故 $C_p$ 与 $t$ 无关。对 $1,T_x,T_y$ 用 Hölder 即得 (4)。

## 读轴向谱

将 (2) 平均。因 $G(x-v)G(y-u)$ 有统一正下界，由 (3)、(4) 得
$$
       \mathcal A_t K(x-y)
                \le C_p\,G(t-2)^{2-2/p}
                           + C (t-2)^{-2}e^{-2m_*(t-2)} .            \tag{5}
$$
为直接读轴向谱，选 $x$ 窗 $\phi$ 关于第一坐标取偶，$y$ 窗用它的平移。由[正深度联合谱](../../embedding/association/harmonic-limit.md#反射空间与谱)，
$$
   \mathcal A_t K(x-y)=\int e^{-tE}
      \left|\int\phi(s,z)e^{sE+{\rm i}p\cdot z}\,ds\,dz\right|^2
                                                      d\sigma(E,p) .
$$
这里 $\sigma$ 的能量边缘为 $\tau$。取 $\phi$ 支撑在原点充分小邻域，由 $E\ge\max(|p_1|,|p_2|)$，模平方在 $0\le E\le 2m_*+1$ 一致离零。由 $G(s)\le C e^{-m_*s}/s$ 于 $s\ge1$，(5) 给
$$
        \liminf_{t\to\infty}-t^{-1}\log\mathcal A_t K(x-y)
                             \ge (2-2/p)m_* .
$$
令 $p$ 趋于无穷，轴向正谱的下端至少为 $2m_*$。反向可直接用[二粒子投影 (2)](../spectrum/charge.md#谱中必有的部分)，其中每个 $M>2m_*$ 上的二粒子密度都严格正。该密度对全部 $\rho<3$ 仍可用，见[扩大范围](../spectrum/angle.md)；其非零性使用[固定倍率两根远腿下界 (6)](../spectrum/charge.md#投影读到最低质量附近)，那一步只须有合格壳上的固定倍率比较及磁 Wick。投影余项的轴向谱非负。因此 $\tau$ 的下端至多 $2m_*$，证毕。
