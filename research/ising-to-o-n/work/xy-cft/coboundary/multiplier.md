# 过去锥角差的质量乘子

**研究推导，待复核。** 在三维最近邻自由 XY 的 $\beta_\chi$ 取磁场子列极限。假设实分量二点为 $C\delta_{ij}|x-y|^{-2\Delta}$ 且无接触项，$C>0$，$1/2<\Delta<1$。不假设高阶尺度律。以下量来自[一次磁窗的角均值](../equality/mean.md)，结论适用于其**整个一次复空间**，包括与锥内局部支撑无关的向量。

## 结论

实时间真空表示中记 $\mathcal H_1$ 为第一分量一次磁向量的复闭包，$\iota:\mathcal H_1\to\mathcal H$ 为嵌入。用[一次空间的谱表示 (3)](../modular/cone.md#只剩一个概率测度)，在开未来锥内写
$$
 m(p)=\sqrt{p_0^2-|\mathbf p|^2},\qquad
 d\mu(p)=c_\Delta m(p)^{2\Delta-3}d^3p,\qquad
 \mathcal H_1=L^2(d\mu).
$$
在开过去锥 $t+|y|<0$ 分别取全体自伴局域磁词真空向量和第一分量一次实磁窗的实闭包 $E,E_1$。对任意 $\xi\in\mathcal H_1$，取[两图正差的积分](../equality/mean.md#两层正差) $J^-(\xi)=J(E,\iota E_1;\iota\xi)$。有一个只依赖质量的非负可测函数 $j$，允许取值 $+\infty$，使
$$
                  J^-(\xi)=\int j(m(p))|\xi(p)|^2\,d\mu(p).           \tag{1}
$$
任意平移锥尖，右边保持不变，$\xi$ 无需随之移动。若磁场不共形，则有常数 $c>0$，在固定单位下
$$
                    j(m)\ \ge\ c\,\frac{m}{1+m^2}
                   \quad\text{对几乎处处 }m>0 .                     \tag{2}
$$
特别地，任一非零一次向量在一个锥尖上取等就够。此处取等要求整个图积分为零。下面也给只涉及两模流之差的界。

## 两槽的 Fourier 公式

按[复退化部分解](../modular/cone.md#可有复退化部)，$\mathcal R=E\cap iE$ 约化平移，在 $\mathcal R^\perp$ 上 $E_0=E\cap\mathcal R^\perp$ 标准。该分解只用过去平移的单侧包含和正能量。一次空间 $E_1$ 在 $\mathcal H_1$ 上标准。对 $E_0$ 记模算子为 $\delta$，模共轭为 $C_0$，记 $V_t=\delta^{-it/(2\pi)}$。把 $C_0,V_t$ 在 $\mathcal R$ 上延为零。一次空间的对应记号为 $\delta_1,C_1,V^1_t$。令
$$
       D_t=V_t\iota-\iota V^1_t,\qquad
       B_t=C_0 V_t\iota-\iota C_1 V^1_t .
$$
$B_t$ 为反线性。则
$$
 J^-(\xi)=\frac14\int_{\mathbb R}
       \left(\frac{\|D_t\xi\|^2}{\sinh^2(t/2)}
                    +\frac{\|B_t\xi\|^2}{\cosh^2(t/2)}\right)dt .       \tag{3}
$$

确实，在两槽权 $s,1$ 下投影 $(\iota\xi/s,0)$ 到
$\{(u+iv,u-iv):u,v\in E\}$。在 $\mathcal R$ 上两槽均自由，所以投影为 $(P_{\mathcal R}\iota\xi/s,0)$。在 $\mathcal R^\perp$ 上投影为
$$
       \big((s+\delta)^{-1}x,\ C_0\sqrt\delta(s+\delta)^{-1}x\big),
                  \qquad x=(1-P_{\mathcal R})\iota\xi ,
$$
因为图关系是 Tomita 算子的图。减去一次空间的对应投影，两个槽差分别乘 $s,\sqrt s$，以 $u=\log s$ 作变量。所得两个向量函数的平方范数对 $du$ 的积分和正是 $J^-$。

第一槽在标准部分用 $g(u-\log\delta)$，第二槽用 $C_0 h(u-\log\delta)$，其中
$$
       g(u)=\frac{e^u}{1+e^u},\qquad
       h(u)=\frac1{2\cosh(u/2)}.
$$
第一槽差在 $u\to+\infty$ 趋零，在 $u\to-\infty$ 趋 $P_{\mathcal R}\iota\xi$。后一极限非零时 (3) 两边均无穷，右边用 $D_0\xi=-P_{\mathcal R}\iota\xi$ 即得。取 Fourier 核 $e^{-i\tau u}$，代入 $e^u$ 用 Beta 积分得
$$
       \widehat {g'}(\tau)=\frac{\pi\tau}{\sinh(\pi\tau)},\qquad
       \widehat h(\tau)=\frac{\pi}{\cosh(\pi\tau)}.
$$
第一槽差的分布导数变为 $\widehat {g'}(\tau)D_{2\pi\tau}\xi$，第二槽差变为 $\widehat h(\tau)B_{-2\pi\tau}\xi$，后一负号来自模共轭。可先配 Schwartz 测试，用有界核和有限谱测度逐项计算。若第一槽的变换在 $\tau\ne0$ 除以 $i\tau$ 后平方可积，则其逆变换与原槽差只差常向量，该常量由 $u\to+\infty$ 的极限为零而消失。若不平方可积，原槽差也不能平方可积。由 Plancherel 取 $t=2\pi\tau$ 即得 (3)，全程无需对数的绝对一阶矩。

## 压缩到一次空间

对时空平移 $T(a)$，在 $\mathcal R^\perp$ 上有
$$
        V_t T(a)=T(e^{-t}a)V_t,\qquad C_0T(a)=T(-a)C_0 .             \tag{4}
$$
第一式对未来 $a$ 用[标准实空间的 Borchers 定理 3.3](https://arxiv.org/pdf/1806.04967#page=9)于辛补，其模算子为逆。第二式也可由第一式得到。对未来 $a$，在 $\operatorname{Dom}\delta^{1/2}$ 上将 $V_tT(-a)=T(-e^{-t}a)V_t$ 延拓至 $t=i\pi$。左侧定义域由 $T(-a)E_0\subset E_0$ 保持，右侧额外平移在带内为收缩，谱定理和边界唯一性给 $\delta^{1/2}T(-a)=T(a)\delta^{1/2}$。又 Tomita 算子与 $T(-a)$ 在该定义域上可交换，用 $\delta^{1/2}$ 值域稠密即得。未来向量的差给任意平移。相同证明适用于一次空间。

于是 $D_t,B_t$ 分别把平移交织到 $e^{-t}a,-e^{-t}a$ 的平移，且都交织正时向连通 Lorentz 群，因为该群保持两个锥空间。各平方范数对应的有界非负算子与全部平移和 Lorentz 群对易。由标量谱表示，平移的交换子都是乘子。Lorentz 不变性再使乘子只依赖 $m$，可在 $(m,v)$ 坐标 $p=mv$ 内先取可数稠密子群，用双曲面积的平移连续性扩到全群，再用传递性。对 (3) 截在 $1/n<|t|<n$ 后积分同样成立。非负乘子递增极限给 (1)。平移锥尖只须将 $\xi$ 反向平移，故 (1) 与锥尖无关。

## 从一段模时间传到全部质量

若 $D_t=0$ 对所有 $t$ 成立，则 $P_{\mathcal R}\iota=0$，且模算子的谱演算在一次空间上一致。对 $x\in E_1$，有 $C_0\iota x=\delta^{1/2}\iota x=\iota\delta_1^{1/2}x=\iota C_1x$。故 $\iota C_1 E_1$ 在 $E$ 的辛补中，包括与 $\mathcal R$ 的复正交。由[一次锥共轭 (2)](../modular/cone.md#未来锥的一次空间)的过去版本和[单外腿检验](../modular/phase.md#一枚外腿)即得全部磁矩共形。

反之若非共形，则由强连续性有紧区间 $I$ 使 $A=\int_I D_t^*D_t\,dt$ 不为零。写其乘子为 $d(m)\ge0$。由于 $V_tV_s=V_{t+s}$ 在零延拓后仍成立，
$$
           D_t V_s^1=D_{t+s}-V_t D_s .
$$
因此，由 $\|V_t\|\le1$ 和 (3) 第一项，
$$
 \int_{\mathbb R} e^{-|s|}\langle V_s^1\xi,A V_s^1\xi\rangle ds
    \le C_I\int_{\mathbb R} e^{-|s|}\|D_s\xi\|^2 ds
    \le C_I J^-(\xi).
$$
由 (4)，左侧的乘子是
$$
            \int_{\mathbb R} e^{-|r-\log m|} d(e^r)\,dr .
$$
$d(e^r)$ 在某个有界区间内的积分严格正。仅保留该区间已有下界 $c e^{-|\log m|}$，证明 (2)。这里得到的质量比较只用 (3) 的第一槽。

尚未在原格证明令角差消失的上界。上述结论也不能从复返的平均增长指数直接使用，二点仍须有精确幂律。
