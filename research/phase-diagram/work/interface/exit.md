# 把边强增量用作测角的额度

**研究推导，待复核。** 对零场 XY，用逐边 Brown 运动读出两端自旋的有向角差。到达指定半径时停止。给定记录的自旋律恰是增量用尽的带偏角模型。与[双副本观测](../gauge/channel.md)不同，下面直接观测原模型，强度比较来自任意偏角的双角不等式。

## 给定停时记录

取有限连通图，给各边固定书写方向 $e=(i,j)$。写 $v_e=(\cos(\theta_i-\theta_j),\sin(\theta_i-\theta_j))$，$E_q=e^{\mathrm i q\cdot\theta}$。初始自旋取边强 $K_e>0$ 的铁磁律 $\pi_K$，$G_K(q)=\pi_K(E_q)$，$q$ 为中性整数荷。取终值 $J_e\ge K_e$。给定自旋，逐边独立观测
$$
     Y_e(s)=K_e e_1+s v_e+B_e(s),\qquad
     T_e=\inf\{s\ge0:|Y_e(s)|\ge J_e\},
$$
其中 $e_1=(1,0)$，$B_e$ 是标准二维 Brown 运动，$s$ 只读到 $T_e$。若 $K_e=J_e$，则 $T_e=0$。所有 $T_e$ 有限，给定自旋后有非零的恒漂移。无漂移时也几乎必然退出有限圆盘，可逐单位时间用正的一致退出概率。

以 $\mathcal Y$ 表示全部停时信息。则
$$
 \boxed{\quad
     \Pr(d\theta\mid\mathcal Y)
       \ \propto\ \exp\left(\sum_e Y_e(T_e)\cdot v_e\right)d\theta,
   \qquad
     |\mathbb E[E_q\mid\mathcal Y]|\le G_J(q).
 \quad}                                                             \tag{1}
$$
相对于零漂移的 Brown 律，读到 $T_e$ 的密度是
$\exp[(Y_e(T_e)-K_e e_1)\cdot v_e-T_e/2]$。这是常漂移的高斯密度比鞅，停止后由 $e^{J_e+K_e}$ 支配，可先取有界时间再放开。因而补偿不读自旋，初值抵消原边作用，即得条件密度。第二项是[任意相位比较](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)。具体地，用额外一项 $t\cos(q\cdot\theta+\alpha)$，在零处对 $t$ 求右导数。该页逐项平方只用荷为整数，因而使有偏角图在此项的期望至多为无偏角图的 $G_J(q)$，再对 $\alpha$ 优化。也可保留部分尚未到达终值的观测，只要当前各 $|Y_e|\le J_e$，在这份信息上同一上界成立。

## 复密度的二阶估计

令 $P$ 是记录律，$P_q$ 为在原自旋期望中插入 $E_q/G_K(q)$ 所得的复记录测度。后者总质量为一，不假设是概率。写 $F_q=dP_q/dP$。则
$$
  \boxed{\quad
       |F_q|\le G_J(q)/G_K(q),\qquad
       \mathbb E_P|F_q-1|^2
                 \le \left(\frac{G_J(q)}{G_K(q)}\right)^2-1 .
  \quad}                                                            \tag{2}
$$
第一项是 (1)，第二项由均值一。特别对任意复记录测试 $H$，
$$
       |P_q H-P H|^2\le
             \left[\left(\frac{G_J(q)}{G_K(q)}\right)^2-1\right]
                              P|H-PH|^2 .
$$
可将 $E_q$ 换成任意非负系数的有限和，再用相应和式的无偏角期望代替 $G_K,G_J$。此处归一前的系数非负足够，不要求和式逐角非负。

若所有边按同一个时间 $s$ 往外读，令 $\mathcal Y_s$ 为当时信息，$m_s=\mathbb E[E_q\mid\mathcal Y_s]$，则有
$$
 \boxed{\quad
  \int_0^\infty\sum_e\mathbb E\left[
       \mathbf1_{s<T_e}\left|
          \mathbb E[(E_q-m_s)v_e\mid\mathcal Y_s]\right|^2\right]ds
           =G_K(q)^2\mathbb E_P|F_q-1|^2
           \le G_J(q)^2-G_K(q)^2 .
 \quad}                                                             \tag{3}
$$
事实上 $m_s$ 是有界连续鞅，按当前各 $Y_e(s\wedge T_e)$ 的条件密度公式，未停边的两个实导数正是式中的向量。Itô 公式给二次变差，逐边独立噪声使非对角项为零。积分并用鞅等距公式，终值取 (2)。同一式可在任意按固定顺序逐边或分批读出的过程中沿各自边时钟积分。

## 两个应用范围

先考虑[假定的温带](raise.md)，固定温度 $\beta$，取 $J_e=\beta$，$K$ 是有限处削弱。对 $q=\delta_0-\delta_y$，在全格自由态上同样有 (2)，因只改有限处，先在大自由图检验有界记录测试再取极限。再令 $|y|\to\infty$，记
$$
    \lambda(K)=\lim_{|y|\to\infty}G^K(0,y)/G_\beta(0,y).
$$
对任何 $K>0$，$\lambda(K)>0$，由[有限降耦代价](../../../ising-to-o-n/work/embedding/association/tail-cost.md#耗尽次序)。对应的复记录密度沿此极限存在，仍满足
$$
             \mathbb E_P|F-1|^2\le \lambda(K)^{-2}-1 .               \tag{4}
$$
给出取极限的细节。对任意有界记录测试，给定自旋后先在零漂移记录上乘上述停时密度，得到至多依赖有限多个角差的函数。它乘回 $K$ 相对于齐次图的有限配分改动后，有绝对可和的 Fourier 展开，系数绝对值乘荷腿总数仍可和。因为只出现有限个有界的边指数和不读角的停时补偿，逐项取绝对值可用参数模的指数级数估计。对每个整数模板用[一荷极限](../../../ising-to-o-n/work/xy-threshold/separation.md#结论)。对级数用该页单次跨组比较，$|y|$ 很大时由模板腿数乘固定常数支配。固定 $K$ 后这给所有有界记录测试的极限，(2) 给一致的二阶矩，故极限有 $P$ 下的密度并满足 (4)。

由[向下包络](../../../ising-to-o-n/work/xy-threshold/dormant/envelope.md#结论)，若 $\sum f(2^j)<\infty$ 且 $f\ge0$ 不增，则温带内几乎每个 $\beta$，对所有只在 $|e|\ge R$ 有限处满足 $0\le\beta-K_e\le f(|e|)$ 的表，(4) 右侧一致趋零。这里 $P$ 本身按削弱后的 $K$ 取，允许各次试验的支撑和测试依赖 $R$。

另一范围直接以齐次 $K=\beta$ 为初值。用[有限距离的升温预算](raise.md#待证的上侧估计)，若 $R_n=\lceil\exp(2^n)\rceil$，预先指定 $|y_n|\le R_n^C$，则几乎处处，对 $q_n=\delta_0-\delta_{y_n}$ 和任意 $|e|\ge R_n$ 上的有限增量 $0\le J_e-\beta\le f(|e|)$，均有 $P|F_{q_n}-1|^2\to0$，一致于这些选择。这一结论还可把 $J_e-\beta$ 放宽成全格任意有限支撑的 $[0,f(R_n)]$ 内取值，直接使用同一齐次比较。

## 与固定时间的独立高斯观测

固定 $u_e>0$，先在未停止的坐标上取 $Y_e(u_e)$。给定自旋后，这等价于读独立的 $\sqrt{u_e}v_e+Z_e$，其中 $Z_e$ 为标准二维高斯。若 $0<u_e\le (J_e-K_e)/2$，则
$$
             \Pr(T_e<u_e\mid\theta)
                     \le 8\exp[-(J_e-K_e)^2/(16u_e)] .
$$
确实提前出圈需要 Brown 位移达到至少 $(J_e-K_e)/2$，对两个分量用反射原则和一维高斯尾界即可。在有限端点 $q$ 的试验中，给定自旋后的统一尾界也控制复记录的差，代价为除以 $G_K(q)$。例如在后一种有限距离范围，读至多 $R_n^B$ 条边，取 $J_e-K_e=f(R_n)>0$、$u_e=c f(R_n)^2/\log R_n$，$c$ 仅由 $B,C$ 及温带选得足够小。按联合耦合和 $G_K(q_n)\gtrsim R_n^{-3C/2}$，将角差加独立高斯噪声后的两份记录测度之差的总变差范数也趋零。这个固定时间的说法只对有界测试，不直接给二阶密度差，也不能把代价统一传到先送 $y$ 远去的 (4)。

所有观测只读旋转不变的边角差。它们不能单独实现[单轴报告](../../../ising-to-o-n/work/xy-threshold/dormant/linear.md)的总荷二信号。
