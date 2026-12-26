# 正向消去与反向带场的普通路

**研究推导，待复核。** 在[一阶系统](radial.md)上，沿点 $i$ 解常微分方程后，将 $z_i$ 缩小，再移动到邻点。所得算子逐项非负。它对标有纵向信号的真空积分有精确的次不变测度。下文 $h_i\ge0$ 至少有一处正，$J$ 有限连通。写 $\rho$ 为可见表 $z$ 的实际概率，$F_i=\sum_j J_{ij}z_j$。

## 正算子

记 $z^{i,t}$ 为只把 $z_i$ 换成 $t z_i$ 的表。对点表函数 $f$ 置
$$
   (A f)_i=z_i\int_0^1 e^{-(1-t)z_i F_i}
                                      f_i(z^{i,t})\,dt,\qquad
   (K f)_i=z_i(A f)_i,\qquad P=J K .
$$
$K,P$ 都保非负。用 $c_i=\sum_j J_{ij}(\lambda_i-\lambda_j)z_j$。按 $z_i$ 微分有
$$
        (\partial_i+F_i)(A f)_i=f_i,\qquad
                               g(Af)=(I-P)f .
$$
故对 $n\ge0$ 有
$$
 \boxed{\quad w^{[n]}=\lambda-A\sum_{u=0}^{n-1}P^u c,\qquad
                           g(w^{[n]})=P^n c .\quad}                  \tag{1}
$$
$n=0$ 为空和，$g(w^{[0]})=c$。在任一固定有限图上 $n\to\infty$ 即得[整函数解](radial.md#一个带边界值的一阶系统)。

说明这一收敛。每次 $K$ 将 $x_i=z_i^2$ 换成 $x_i'\in[0,x_i]$，测度为
$$
        \frac12\sqrt{x_i/x_i'}\,dx_i' ,
$$
指数的乘积恰为 $e^{H(z')-H(z)}$。一条格路在 $j$ 共用 $n_j$ 次 $K$，去掉指数后权为 $z_j^{2n_j}/(2n_j-1)!!$。因此在复紧集上，一致上界只要乘固定常数、按总步数的固定指数和 $\prod_j ((2n_j-1)!!)^{-1}$，和绝对收敛，导数在稍小紧集同理。

## 真空的次不变测度

对任意有界点表 $f$，
$$
 \boxed{\quad
       \mathbb E_\rho\sum_i m_i (P f)_i
          =\mathbb E_\rho\sum_i m_i f_i
                       -\mathbb E_\rho\sum_i h_i (K f)_i .
       \quad}                                                        \tag{2}
$$
先取光滑函数。用[两次分部](../../longitudinal-zero/vector-height.md)中第一次，对常数测试和 $w=A f$ 得
$\mathbb E m^{\mathsf T}g(Af)=\mathbb E\sum_i h_i z_i (A f)_i$，
即 (2)。再用有限测度的唯一性延到有界测试。特别，[一阶解](radial.md)对任意实 $f$ 另有
$$
 \begin{aligned}
    \mathbb E\sum_i m_i |(P^n f)_i|&\le\mathbb E\sum_i m_i |f_i|,\\
    \sum_{n\ge0}\mathbb E\sum_i h_i
                           |(K P^n f)_i|&\le \mathbb E\sum_i m_i |f_i|.
 \end{aligned}                                                       \tag{3}
$$
第二行对非负 $f$ 取等。

## 每条路分别取伴随

给定 $z$，其余 $N-1$ 维的条件模型各点半径为 $\sqrt{1-z_i^2}$，带场 $h_i T_i$。在这份模型上，从无场轴 $Y_j$ 沿普通标记路走到 $Y_i$，保留一条指定点列
$\gamma=(j=i_n,i_{n-1},\ldots,i_0=i)$ 的部分，记其归一二点为 $B_\gamma(z)$，包括零步。以 $K_i$ 记按一个点作的上述收缩积分，乘子在算子以外。有
$$
  \boxed{\quad
       \mathbb E_\rho\bigg[
          \bigg(\prod_{a=0}^{n-1}J_{i_a i_{a+1}}\bigg)
                         (K_{i_0} K_{i_1}\cdots K_{i_n} f)(z)
                    \bigg]
                     =\mathbb E_\rho B_\gamma(z) f(z) .
           \quad}                                                   \tag{4}
$$
$f$ 为任意有界标量测试。事实上 $\rho$ 相对 $dz$ 的密度正比于
$$
          e^{H(z)}\prod_v(1-z_v^2)^{(N-3)/2}
                                  Z_{\rm hid}(1-z^2),
$$
其中 $Z_{\rm hid}$ 用球面方向概率先验和相应的平方半径表。在每个点固定 $z_v$ 的符号，$dz_v$ 给 $dx_v/(2\sqrt{x_v})$。把 $K$ 逐次作用，所有平方根都抵消到最后一次，所有指数也都收到最后的 $H$。改用最后的各点 $z_v'$ 与每一步 $u=x_v-x_v'$ 的降幅作变量，这一步的 $x_v'$ 指该步输出。
每份降幅的测度为 $du/2$，每点的条件半径平方变为 $1-(z_v')^2-\sum_{a:i_a=v}u_a$，其余量保持非负。正是[裸普通路的绝对时间](../traceaxis/active.md)在条件模型中插入一条 $Y$ 路并按实际单实轴归一化的权。积分点列倒序并不影响余量，由此得 (4)。

因此 $P$ 对 $\rho m$ 的反向一步可这样读。给定 $z$ 和位置 $j$，从 $T_j$ 出发，取到任一场腿的真实路，用场腿数及所有接法的真实相对权。该路恰给 $m_j$，因为反读到场以前可用 $Y$ 路，末端再乘 $h_i$。若马上走到本点的场腿，则终止。否则沿真实路走一步到 $i$，把 $|z_j|^2$ 增加该步的实际停留，保留原符号。剩下的正是新半径下从 $i$ 到场的同一问题。所以 (2) 末项就是首步终止质量。

两条或更多给定点列串接收缩时，同一变换得到同时扣除全部相应路的版本。这里必须按**算子合成**读取，每一步用上一步输出的实值表。它没有给出把 (3) 中的绝对值换成平方的收缩，两个简单乘积会各自从原表出发。
