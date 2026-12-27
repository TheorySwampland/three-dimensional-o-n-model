# 同一片的柱坐标和极小速度时刻

**研究推导，待复核。** 沿[中心展开 (6)](center.md#用真实柱作坐标)。取 $K$ 的一个无非磁三次正底的相对开片，$K$ 是[全部磁聚点](../equator/global.md)。可在指定的充分小区内用[共同规则](../analytic/cover.md)及[中心空格](metric.md)。记 $Q\in K$ 的固定报告律为 $q_Q$。各固定盒概率连续，$Q\mapsto q_Q$ 单射，见[终点辨认](../relative/step.md#在同一邻域重启)。在一点 $P$，取 $q=q_P$ 及 $r_P$ 枚在 $P$ 处检测磁三次层的柱，$x_*=(q X_i)_i$。记
$$
                x(Q)=(q_Q X_i)_i,\qquad x_j=(p_j X_i)_i .
$$
本页以未中心化的 $x$ 表实际坐标，展开自变量一律为 $\xi=x-x_*$。

## 邻近的两个不动律

当 $Q\to P$，令 $d=d(q_Q,q_P)$ 是[带权距离](../precision/input.md#共同上盖)。则
$$
 \boxed{\begin{aligned}
      d&\asymp|x(Q)-x_*|,\qquad \xi=x(Q)-x_*,\\
      [F_P]_N(\xi)&=O_P(|\xi|^{N+1}),\\
      q_Q X&=[\mathcal Q_P]_N(\xi)X+
                 O_P\big((1+r_X)^{C_N}|\xi|^{N+1}\|X\|_\infty\big).
 \end{aligned}}                                                       \tag{1}
$$
$N$ 是任意预定正整数，$X$ 为任意半宽 $r_X$ 的柱。每个 $P$ 的形式式可单独计算，常数允许依赖于 $P,N$。

固定充分邻近的 $Q\ne P$，先留[高幂误差](../precision/ratio.md)及阶数 $N$ 所需的窗口。按[全部聚点不动](../equator/global.md)及[固定规则的终端极限](../analytic/cover.md#沿真实原格选步)，可取趋于 $Q$ 的等比轴时间，使该有限段每个 $p_j$ 都趋于 $q_Q$，到访问两端余量趋于无穷。距离在柱概率的收敛下连续，因大半宽的权统一趋零。故可用 $2d$ 为上盖，实际零层距离至少 $d/2$。所有估计可在 $P$ 的固定邻域内用，物理侧的余量只用于两端传播及单律报告。对应固定 $Q$ 时可先取窗口以后再放大原格实现深度。用[有限柱检出距离 (3)](../precision/tangent.md#由有限柱检出同参距离)及[实际展开 (6)](center.md#用真实柱作坐标)，最后取极限便有 (1)。也可在反例列 $Q_i\to P$ 上逐个选足够晚的实现来完成同一证明。

可先在片内做一次 Baire 选择，使坐标 $x$ 在一个非空相对开片上共同、单射，并且距离上盖一致。确实由[正底能的极限](../analytic/threshold.md#正底能的极限)无三次正底是相对开条件。[磁带秩](../analytic/spectrum.md#低磁谱的秩也由更新式控制)使恰在三的磁重数上半连续，先取最小值的相对开片。有限柱可取单个原子指标。对可数多组柱和整数 $l$，要求对点 $P$ 和所有同片的 $Q$ 满足
$$
          d(q_Q,q_P)<1/l\ \Longrightarrow\
                    d(q_Q,q_P)\le l\,|x(Q)-x(P)|.
$$
各组条件相对闭，按 (1) 给出覆盖。取相对内点再缩片即可。

这次闭集选择只给单射，不担保这同一组柱在每点对全部中心满秩。为直接使用[各点各自的表 (12)](../relative/direction.md#允许各点使用各自的表)，也可把同一规则下全部柱原子概率乘严格正权放入 $\ell^2$，每个半宽 $r$ 上**全部权平方和**至多 $e^{-1-r^2}$。得连续单射 $\mathcal X$。由 (1) 的 $N=1$，在每点有
$$
     \mathcal X(Q)-\mathcal X(P)
            =J_P(x(Q)-x_*)+O_P(|x(Q)-x_*|^2)
$$
其中该点的 $x$ 取它自己的满秩组，$J_P$ 单射，因这几枚柱本身就在 $\mathcal X$ 中。$r$ 的多项式费用在平方和中可积。

## 时间尾占优时不丢掉步

令 $t_i=t_0+i\log b$，$s_i=e^{-t_i^\beta}$，$w_i=H_\nu(t_i)+s_i$ 用[双向余量](../precision/depth.md)。沿 $t_i\to\infty$、磁律趋于 $P$ 的任一列，令 $u_i=x_{i+1}-x_i$，$\xi_i=x_i-x_*$。当 $H_\nu(t_i)\ge s_i$ 时
$$
             |u_i|\asymp w_i,\qquad
             u_i=[F_P]_N(\xi_i)+O(|\xi_i|^{N+1})                    \tag{2}
$$
由[固定柱检测](../precision/speed.md)及[中心一步](center.md#用真实柱作坐标)得出。每个固定阶沿全列都有
$$
 \boxed{\quad
        |u_i|\le C w_i,\qquad
          u_i=[F_P]_N(\xi_i)+
                        O\big(|\xi_i|^{N+1}+s_i^{(N+1)/2}\big).
            \quad}                                                  \tag{3}
$$

剩余情形 $H_\nu(t_i)<s_i$。以 $d=\max(d(p_i,q),\sqrt{s_i})$ 为上盖的基数。按[短段实际速度 (3)](../precision/depth.md#实际速度的有效段)，任意指定倍 $\log(e/d)$ 步的速度至多 $s_i^{1-o(1)}$，两端有全部所需余量。故在这一段由[相邻步 (2)](../analytic/chain.md#结论)叠加可用 $2d$ 为共同上盖，当前一步上盖为 $Cw_i$。若 $d(p_i,q)\ge\sqrt{s_i}$，再由[有限柱](../precision/tangent.md#由有限柱检出同参距离)得 $d\le C|\xi_i|$。否则直接用 $d=\sqrt{s_i}$。由中心展开即得 (3)。

特别，对每个固定整数 $m\ge2$，(3) 用 $N=m$ 时误差是 $o(|\xi_i|^m+w_i)$。若 $w_i=o(|\xi_i|^m)$，则 $[F_P]_m(\xi_i)=o(|\xi_i|^m)$。$H_\nu(t_i)<s_i$ 时并没有给出正性下界。后面按可求和的时间尾另行计费。
