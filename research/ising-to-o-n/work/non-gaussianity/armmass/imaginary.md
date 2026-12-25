# 非负物理读数的磁源不必另给上界

**有限图推导，待复核。** 任意有限零场铁磁球面图，整数 $N\ge2$，允许各点实际半径不同。取两根实际轴乘 $\sqrt2$ 记作 $X,Y$，$z=(X+\mathrm iY)/\sqrt2$。令 $f\ge0$，$V=\langle X_f^2\rangle$，以 $\langle\cdot\rangle_t$ 记用 $e^{t X_f}$ 倾斜的期望。本页把[有限磁阶的相邻比](../tensor/flag.md#按固定标签逐次加一条腿)与物理量自身非负合用。由此可去掉[弱端二访 (3)](../larger/endpoint.md#只用承受二荷的一个六腿矩)中额外的六腿假设。

## 两种非负性

设 $M$ 是至多 $d$ 枚磁腿的单项式的非负线性组合。每枚腿是 $z_h$ 或 $\bar z_h$，$h$ 为非负窗。另要求 $M$ 作为自旋的函数取非负实值。则任意实 $t$ 有
$$
  \boxed{\qquad
       \langle M\rangle_t\le e^{d+1}\max(1,|t|\sqrt V)^d\langle M\rangle,
       \qquad
       \langle M X_f^2\rangle\le 2 e^{d+1} V \langle M\rangle .
       \qquad}                                                      \tag{1}
$$
常数不依赖图、分量数及不同单项式的个数。若 $V=0$ 或 $\langle M\rangle=0$ 直接成立，否则将 $f$ 归一到 $V=1$。

令 $Z(t)=\langle e^{tX_f}\rangle$，$U(t)=\langle M e^{tX_f}\rangle$。固定任何一项 $A$，有
$$
              \langle A\rangle_s
               \le (s/t)^d\langle A\rangle_t
                         \qquad(s\ge t>0).                         \tag{2}
$$
事实上，依次插入该项的各枚腿，从无插入的配分开始，每个相邻比在右半平面实部非负。令变量为 $t$ 乘右半平面变量，并把比值除以其在 $t$ 的值。[相邻比的 Schwarz 估计](../tensor/flag.md#按固定标签逐次加一条腿)即给每个归一化比值在 $s/t$ 处至多为 $s/t$。这些条件在任意分量时由[平面荷的稳定逼近](../../continuity/cone-source.md#平面荷的逼近系数)保证。若有零项可先给所有非零窗补正系数，删去零半径点，再取极限。利用各项权重非负，(2) 对 $M$ 也成立。因此
$$
          (\log U)'(1)\le d+(\log Z)'(1)\le d+1.
$$
最后一步是[单窗根乘积](../larger/high.md#沿一条射线的表示)中每个对数导数以零点的二阶系数上控，或由 $Z(t)=\prod_j(1+\lambda_j t^2)$ 和 $2\sum_j\lambda_j=1$ 直接看出。

这里用第二种非负性。因物理量 $M\ge0$，实轴上的 $\log U$ 凸，故
$$
                \log U(1)-\log U(0)\le(\log U)'(1)\le d+1.
$$
又 $U$ 的 Taylor 系数逐项非负，所以 $U(-t)\le U(t)$ 于 $t\ge0$，并且 $U''(0)\le 2 U(1)$。结合 $Z(-t)=Z(t)\ge1$，对 $t\ge1$ 用 (2)，即得 (1)。

等价的紧性论证是将 $U$ 除以 $U(1)$，由 (2)、磁窗上界和 Taylor 系数非负得到整个函数族在复紧集上局部有界。若 $U(1)/U(0)$ 发散，则所有聚点在虚轴上都消失，因为 $|U(\mathrm i s)|\le U(0)$，而在一的取值恒为一。

## 二荷的六腿矩

取非负速率 $v$，
$$
             Q_v=\sum_i v_i z_i^2,\qquad K(v)=\langle |Q_v|^2\rangle .
$$
$M=|Q_v|^2$ 同时满足两种非负性，$d=4$。故
$$
      \boxed{\qquad
            \langle |Q_v|^2 |z_f|^2\rangle
                          \le 2 e^5 K(v)\,G(f,f) .
             \qquad}                                               \tag{3}
$$
这里 $G(f,f)=\langle |z_f|^2\rangle=V$，在 $X,Y$ 平面旋转，左边可将 $|z_f|^2$ 换成 $X_f^2$。因而[弱端二访的选窗](../larger/endpoint.md#只用承受二荷的一个六腿矩)只要 $K(v)$ 有界再加该页的逐点下界 (4) 即可使用。所需 $\|g\|$ 由该页引用的映射估计保证。这不要求有 $\langle |Q_v|^{2+\epsilon}\rangle$ 的上界。

若 $N\ge3$，另取第三根实际轴乘 $\sqrt2$ 为 $W$。把 $Q_v$ 的平面换为 $Y,W$，记作 $Q_v^\perp$。在同一 $tX_f$ 实场下，
$$
      \langle |Q_v^\perp|^2\rangle_t
          \le\langle |Q_v|^2\rangle_t
          \le e^5\max(1,t^4 V^2) K(v).
$$
第一步将场腿与四枚二荷标签按实色配对。横向平面只保留场腿全部互连的项，这些项和 $X,Y$ 平面中相应项相等。其余项在 $t\ge0$ 时也全非负，因每个场腿与 $z$ 或 $\bar z$ 的双线性收缩为 $1/\sqrt2$。奇次场腿不贡献，故任意实数 $t$ 都成立。该上界对固定 $t$ 一致，尚不能排除[大实场二分的失效情形 (3)](../larger/divide.md#结论)中 $t^2$ 级的增长。
