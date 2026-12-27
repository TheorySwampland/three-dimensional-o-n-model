# 先读少量可见场，原表双向超额降到九分之七

**研究推导，待复核。** 使用[后验混合三阶矩](../../../ising-to-o-n/work/non-gaussianity/replica/tilt.md#左右两端分别转动)、[随行和调速的布朗报告](../../../ising-to-o-n/work/non-gaussianity/replica/weak.md#自适应报告)、[最后一轴的协方差支配](../../../ising-to-o-n/work/continuity/last-axis.md#两个比较)和[有精度时的对数半径式](incident.md#结论)。这里不用磁四阶亏损趋零，不要求连续极限的任何假设。

## 结论

三维最近邻，固定有限 $N\ge3$，$m_*(\beta)=0$，原零场读指定平面投影长度的对数 $\ell_i$，$i\in S$，$|S|=n$。取不超过一的正容差 $\delta$，两个表事件 $A,B$ 质量均至少 $e^{-D}$，则
$$
 \boxed{\qquad
    \inf_{x\in A,\,y\in B}\sum_{i\in S} (|x_i-y_i|-\delta)_+
          \le C\, n^{7/9}\delta^{-1}
                         \big(1+D+\log n\big)^C .
       \qquad}                                                     \tag{1}
$$
故在 $D=n^{o(1)}$、固定容差时将[二荷窗的 $4/5$](fourth.md#结论)改至 $7/9$。仍未得到任意小幂。常数只读 $N,\beta$，充分大偶周期同样适用。

## 让任意标签保有方差

在足够大的偶周期隐去指定平面 $T,Y$，把其余 $N-2$ 个坐标记为 $z$。在 $S$ 上同步报告
$$
       dO_j=\sqrt{\lambda_j(t)} z_j\,dt+dW_j,\qquad
       K_{ij}(t)=E_t[T_i T_j],\quad
       s_i(t)=\sum_{j\in S} K_{ij}(t),\qquad
       \lambda_i(t)=\frac1{1+s_i(t)}.
$$
$E_t$ 是给出报告历史后的条件平均，$W$ 为独立标准布朗运动。后验只多可见场和负平方势，精度为
$\xi_i(t)=\int_0^t\lambda_i(v)\,dv$，见[报告构造](../../../ising-to-o-n/work/non-gaussianity/replica/weak.md#自适应报告)。特别 $K$ 为逐项非负的矩阵鞅。

对任意有界实标签 $H$，令 $v_t=\operatorname{Var}_t H$。后验的可见协方差块算子范数不超过 $K_{ij}$。因此对任意可见向量列 $g$，
$$
         \operatorname{Var}_t \sum_i\sqrt{\lambda_i}\,g_i\cdot z_i
            \le\sum_i\lambda_i s_i |g_i|^2\le\sum_i |g_i|^2 .
$$
第一步在 $K$ 上用两项均方。由线性回归或 Cauchy，
$$
         -\frac d{dt} E v_t
            = E\sum_i\lambda_i |\operatorname{Cov}_t(H,z_i)|^2
            \le E v_t .
$$
特别对任意 $0<T\le1$，
$$
                 \operatorname{Var}H\le e\, E\operatorname{Var}_T H .
                                                                    \tag{2}
$$
这一步没有使用 $H$ 的振幅与方差之比。

## 每一行的高矩和各点累计精度

由[左右转角估计 (2)](../../../ising-to-o-n/work/non-gaussianity/replica/tilt.md#左右两端分别转动)取 $h=\mathbf1_S$，再对报告轴求和，
$$
       \frac{d[s_i]_t}{dt}
         \le C_N s_i(t)\sum_j\lambda_j(t) K_{ij}(t)s_j(t)
         \le C_N s_i(t)^2 .
$$
这是[行和矩计算](../../../ising-to-o-n/work/non-gaussianity/replica/weak.md#控制行和与矩阵元的大值)的第一步。$q\ge2$ 时 Itô 及 Doob 给
$\|\sup_{t\le T} s_i(t)\|_q\le 2 e^{C_N qT}s_i(0)$。故若 $P\ge2+\log n$ 且 $T=1/P$，
$$
       \left\|\max_{i\in S}\xi_i(T)^{-1}\right\|_P
          \le C P\big(1+\max_{i\in S}s_i(0)\big)
          \le C P n^{2/3}.                                        \tag{3}
$$
最后用[点值红外界](../../../ising-to-o-n/work/continuity/maximal.md)，在固定的有限支撑先取足够大周期。此处无需整张角图上相同的行高矩，只需到这个很短的停止前时段。

## 对数半径的高阶方差递推

设 $F=f(\ell)$ 有界且 Lipschitz，几乎处处 $\sum_i|\partial_i f|^2\le L^2$。记 $Q=E_z(\sum_{j\in S^+}T_j)^2$，给出 $z$ 已包含计算角图所需的一切半径，增加报告不改 $Q$。设 $P\ge 2+\log n$，$\epsilon=1/(4P)$，定义
$$
   W_*=\epsilon^{-1}
         \left[1+(1+Q)^{1/3}
                    \max_{i\in S}\xi_i(T)^{-1/3}
                    \max_{i\in S}r_i^{-4\epsilon/3}\right].
$$
在原自旋及报告的联合律下，
$$
                   \|W_*\|_{P/2}\le C P^C n^{7/9}.                 \tag{4}
$$
确实 $Q$ 由 Jensen 及 Lee–Yang 的磁窗高斯矩界有
$\|Q\|_P\le C P n^{5/3}$，因为 $|S^+|\le7n$。第二项用 (3)，第三项用原单点半径在零处密度 $O_N(r)$，故
$\|\max_i r_i^{-4\epsilon/3}\|_{2P}\le C_N n^{1/(2P)}$。按 Hölder 三项相乘得 (4)。

以 $U=F-EF$，先在 (2) 取 $H=U$，再用[后验投影式 (1)](incident.md#结论)。对 $2<q\le P$ 同理代入 $H=|U|^{q/2}$，
$$
 \begin{aligned}
         \|U\|_2^2&\le C L^2 E W_* ,\\
         \|U\|_q^q-\|U\|_{q/2}^q
             &\le C q^2 L^2 E[W_* |U|^{q-2}]
              \le C q^2 L^2 \|W_*\|_{P/2}\|U\|_q^{q-2}.
 \end{aligned}
$$
所以对二次幂 $P$ 得 $\|U\|_P\le C P^C n^{7/18} L$，只用 $\|U\|_q^2-\|U\|_{q/2}^2$ 至多为第二行右侧除以 $\|U\|_q^{q-2}$。这些矩不等式可按有限支撑弱极限传给原态，零半径为零测集。

最后若 (1) 左侧至少为 $R>0$，取[两种范数的下确界卷积](fourth.md#任意适应整张表的梯度)中的截断距离读数。它在 $A$ 为零、$B$ 为一且 $L^2\le1/(R\delta)$。取 $2+D+\log n\le P<2(2+D+\log n)$ 为二次幂，则 $\|U\|_P\ge \tfrac12 e^{-D/P}$，代回得 (1)。
