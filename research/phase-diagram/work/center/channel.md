# 通过高斯观测计算合并坐标所损失的熵

**研究推导，待复核。** 沿用[合并记录](merge.md)的假设。下文只用通常相对熵。给出一项在较长自由柱自身上检验的充分条件，还给出只在两根实际柱的有噪记录上计算的必要下界。这里出现的观测是证明时的辅助高斯变量，不给原图增加耦合。

## 记录、预测与所需下界

固定 $r\in I_L$，$V=|S_r|$。$P$ 取短柱，$Q$ 取长柱。记
$$
             U=(s_{xa}^2)_{x\in S_r,1\le a\le N},\qquad
             d_*=D(P_U\Vert Q_U)=D(r).
$$
用 $Z$ 表示独立标准高斯向量。对 $t>0$ 观察
$$
             Y_t=\sqrt t\,U+Z,\qquad
             D(t)=D(P_{Y_t}\Vert Q_{Y_t}).
$$
令 $k=\lceil N/4\rceil$。将一份恰分为 $k$ 组、每组至多四个元素的分划在坐标上作均匀随机置换。记 $A$ 为在每一组内取平均并复制到该组所有位置的正交投影，逐格点作用。对这些置换的均匀平均记为 $\mathbb E_A$。写
$$
       D_A(t)=D(P_{A Y_t}\Vert Q_{A Y_t}),\qquad
       d(t)=D(t)-\mathbb E_A D_A(t).
$$
令 $m^R(Y_t)=\mathbb E_R(U\mid Y_t)$，$m_A^R(A Y_t)=\mathbb E_R(AU\mid A Y_t)$，其中 $R=P,Q$。定义
$$
 \begin{aligned}
   B_A(t)&=\tfrac12\mathbb E_P\left|
       \mathbb E_P[A m^Q(Y_t)\mid A Y_t]-m_A^Q(A Y_t)\right|^2,\\
   B(t)&=\mathbb E_A B_A(t).
 \end{aligned}
$$
这里比较的是同一份长柱预测在给定合并观测后的两种平均。两种平均分别按短柱和长柱补出未读的高斯数据。

若固定中心异常，则在产生该异常的尺寸列上，除了 $O((\log L)^{-1/4})$ 比例的 $r\in I_L$，以 $\delta=(\log L)^{-1/4}$ 有
$$
 \boxed{\begin{aligned}
       \int_{L^{-2}}^{L^4} B(t)\,dt
              &\ge c d_*\ge c' L\log L,\\
       \int_{L^{-2}}^{L^4}
                  \frac{B(t)}{d(t)+\delta d_*}\,dt
              &\ge \tfrac18\log\log L-C .
 \end{aligned}}                                                     \tag{1}
$$

## 比较两种观测的导数

对有界输入的两种律，有限维高斯通道给出
$$
   D'(t)=\tfrac12\mathbb E_P|m^P(Y_t)-m^Q(Y_t)|^2 ,
$$
合并后也成立。为明确所用版本，可在时间 $s=1/t$ 看 $U+\sqrt s\, Z$，此时两边密度 $p,q$ 都满足 $\partial_s p=\Delta p/2$。对 $\int p\log(p/q)$ 微分并分部，得 $-\tfrac12\int p|\nabla\log(p/q)|^2$，而对数比梯度是两种后验均值之差除以 $s$。有界输入保证在每个 $s>0$ 的内紧区间可对高斯尾积分这样操作。再改变变量，得到上式。合并后只在 $A$ 的像上取正交坐标即可。

记 $\Delta=m^P-m^Q$，则每个点的 $N$ 个分量之和为零。所以
$$
       \mathbb E_A |A\Delta|^2
             =\frac{k-1}{N-1}|\Delta|^2\le\tfrac14|\Delta|^2 .
$$
确实置换平均矩阵在常向量上取一，在其正交补为标量，由迹得出该数。另一方面
$$
 m_A^P-m_A^Q=
          \mathbb E_P[A\Delta\mid A Y_t]
      +\mathbb E_P[A m^Q\mid A Y_t]-m_A^Q .
$$
用两倍平方和、条件 Jensen，随即有
$$
          \mathbb E_A D_A'(t)\le\tfrac12 D'(t)+2 B(t),
 \qquad  d'(t)\ge\tfrac12 D'(t)-2 B(t).                            \tag{2}
$$
特别地，在已知同样多信息的极限中，缺少 $B(t)$ 这项会使两种导数的时间平均相差至少固定比例。

## 有限观测强度的两端

置 $t_0=L^{-2}$、$T=L^4$。在小端，任取两种输入的一份耦合，再用同协方差高斯的相对熵及数据处理，
$$
          D(t_0)\le \tfrac12 t_0\mathbb E|U-U'|^2\le C L.
$$
在大端，不论用单个坐标还是合并后的记录 $A U$，记无噪记录为 $u$，则
$$
       0\le D(P_u\Vert Q_u)-D(P_{\sqrt T u+Z'}\Vert Q_{\sqrt T u+Z'})
                  \le C_{N,\beta} V/\sqrt T\le C'_{N,\beta} L ,     \tag{3}
$$
$Z'$ 在相应空间为标准高斯。

为证 (3)，先说明 $\ell=\log(dP_u/dQ_u)$ 对所有组长度平方是统一的逐坐标 Lipschitz 函数。两种分布的共同 Dirichlet 先验相消。固定每点各块长度以后，每个组内方向可用单位球面坐标表示。将外部也固定长度再积分。对某点某组取半径 $b$，给定其余全部方向，该方向积分为 $\int e^{b H\cdot v}d\sigma(v)$，$|H|\le6\beta$。其对数对 $b$ 的导数在零处为零，二阶导数至多 $|H|^2$。故对 $b^2$ 的对数导数有统一界。此结论经过其它方向和外部数据平均仍成立。可在乘积立方体上把各个长度独立延拓，再限制在各点和为一的单纯形上。合并记录中所用的组平均数和组长度平方只相差至多四的系数。故 $\ell$ 对 $\ell^1$ 距离为 $C_{N,\beta}$-Lipschitz。

将 $\ell$ 以同一常数延拓至整个欧氏空间，例如取 $\inf_v(\ell(v)+C_{N,\beta}\|u-v\|_1)$，下确界中 $v$ 在原支撑。用该延拓作用在 $u+Z'/\sqrt T$ 上做熵变分。第一项与 $\mathbb E_P\ell$ 相差至多 $C V/\sqrt T$，第二项由 $\mathbb E_Q e^\ell=1$ 至多为 $\log\mathbb E e^{C\|Z'\|_1/\sqrt T}\le C'V/\sqrt T$。合并后可在每点每组取一个标准高斯，故最后一步只需一维高斯的指数矩。由此得到 (3)。

在[合并记录 (1)](merge.md#记号与结论)使用 Markov 不等式及 (3)，所列例外之外均有
$$
        d(T)\le C\delta d_*,\qquad
        D(T)-D(t_0)\ge d_*/2 .
$$
直接积分 (2) 即得第一项 (1)。再令 $w(t)=d(t)+\delta d_*>0$。由
$$
    w'(t)+2\frac{B(t)}{w(t)}w(t)\ge\tfrac12 D'(t)
$$
乘积分因子可知 $w(T)\ge\tfrac14 d_* \exp[-2\int_{t_0}^T B(t)/w(t)\,dt]$。使用 $w(T)\le C\delta d_*$ 得到第二项 (1)。

## 一根柱上的充分条件

只取长柱 $Q$。定义 $K(t)$ 为以下条件指数矩所需的最小公共常数。对所有上述 $A$，几乎每个 $A Y_t$ 以及所有确定向量 $v$，
$$
    \mathbb E_Q\!\left[
         \exp\!\left(v\cdot(A m^Q(Y_t)-m_A^Q(A Y_t))\right)
                              \,\middle|\,A Y_t\right]
                          \le \exp\!\left(\tfrac12 K(t)|v|^2\right).
$$
有界性使固定图上的 $K(t)$ 有限。可用连续密度及可数稠密的 $v$ 定义同一上确界。给定 $A Y_t$，以补全 $Y_t$ 的两种条件律使用熵变分并优化 $v$，即得
$$
               B_A(t)\le K(t)(D(t)-D_A(t)).
$$
所以 (1) 迫使
$$
        \int_{L^{-2}}^{L^4} K(t)\,dt
                       \ge \tfrac18\log\log L-C                     \tag{4}
$$
在上述同一批带宽上成立。若能在固定正比例的带宽上得到比 (4) 小的上界，即可排除异常。这里需要的指数矩只读补充观测对已观测方向的预测改变量，可以比 $A U$ 本身的条件指数矩更小。尚未得到这一上界。
