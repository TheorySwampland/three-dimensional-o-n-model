# 真量子细条对分离半面的迹距和互信息

**研究推导，待复核。** 三维零场自由 XY 的 $\beta_\chi$，在同一时间零面的平方根态读量子算子。只用[全能量横向核性](../action/rank.md#定理)的带权二进压强条件，即[式 (1a)](tree.md#板核前提和结论)。此处不需要磁场极限。以下的常数可依赖固定物理几何和该压强界。

## 结论

固定有界矩形 $Q$，在其内取任意格点集 $A$。$B$ 是与 $Q$ 有固定正间距的坐标半面内的任意有限集，允许物理半径任意大。记真自由平面的量子边缘为 $\rho_{AB}$，记
$$
 e=\sup_{\|X\|,\|Y\|\le1}
       |\operatorname{Tr}[(X\otimes Y)
           (\rho_{AB}-\rho_A\otimes\rho_B)]|.
$$
对每个 $0<q<1$ 有
$$
 \boxed{\quad
   \|\rho_{AB}-\rho_A\otimes\rho_B\|_1+I(A:B)\le C_q e^q .
 \quad}                                                             \tag{1}
$$
对整个分离半面可取有限集的上确界。虽然 $B$ 的边缘熵可以任意大，常数不依赖 $B$。

特别地，若 $A$ 支在坐标长轴格长至多 $2R$、短轴格宽至多 $2s+1$ 的细条内，$aR$ 为固定物理尺度，$0\le s\le R$，则由[量子细管的最大相关](../../ising-ii/tube.md#结论)，
$$
  \|\rho_{AB}-\rho_A\otimes\rho_B\|_1+I(A:B)
                   \le C_q\big(\log(2+R/(1+s))\big)^{-q/2}.           \tag{2}
$$
法向可沿细条的长轴或短轴。若 $A$ 是半径 $s$ 的小方窗、$B$ 在距离至少 $cR$ 的坐标半面，(1) 右侧还可换为 $C_q((1+s)/R)^{q/2}$。确实，对任一自伴测试，沿远侧半面作反射 Cauchy，一侧反射平方范数由普通量子方差控制，近侧用[量子小块反射界](../../ising-ii/maximal.md)在 $A$ 的镜像对上估计。中心化再取平方根给所需的乘积测试。一般测试按实虚部分开。

## 单侧核性

将分隔方向记为 $y$，在 $A$ 的板上保留固定正比例缓冲。在 $B$ 上只用[真板收缩](plane.md#横向板只付原算子范数)，允许其任意宽。故
$$
                   \rho_{AB}=\sum_i f_i\otimes g_i,\qquad
        \sum_i (\|f_i\|_1\|g_i\|_1)^p\le C_p \quad(p>0).              \tag{3}
$$
事实上以两侧的矩阵分别作变量，在真空中沿 $y$ 合成两张板，空段为正收缩。对第一张板使用[正规坐标展开](../action/rank.md#定理)，另一侧的矩阵元是正规泛函且范数至多为相应系数的算子范数。正规性也可先用第二侧端向量的柱函数逼近，按固定 $B$ 的[板核公式](plane.md#横向板只付原算子范数)取极限。所有张量项按迹范数求和。保持 (3) 只须第一侧具有统一的物理尺寸。

对 $\rho_A\otimes\rho_B$ 另加一项，按两侧迹范数乘积降序排列，前 $k$ 项给 $Z_k$。对任意 $m>0$，取 $p<1/(m+1)$ 便有
$$
              \|\rho_{AB}-\rho_A\otimes\rho_B-Z_k\|_1\le C_m k^{-m}.
$$
对第一侧线性包用 Auerbach 基，坐标泛函用算子收缩测试，第二侧的系数迹范数各至多 $e+C_m k^{-m}$，见[有限秩上界](nuclear.md#有限秩和尾部)。因此迹距离至多 $k e+(1+k)C_m k^{-m}$，取 $k$ 为 $e^{-(1-q)}$ 的相邻正整数并取足够大的 $m$ 即得所需界。$e=0$ 时直接令 $k$ 趋无穷。

## 归一乘积支配

用 $\rho_{AB}$ 自伴，将 (3) 每对分为实部与虚部的两份自伴单张量。对自伴矩阵 $f,g$ 有 $f\otimes g\le |f|\otimes|g|$。忽略零项，令 $w_i=\|f_i\|_1\|g_i\|_1$，$\alpha_i=|f_i|/\|f_i\|_1$，$\beta_i=|g_i|/\|g_i\|_1$，则
$$
 \rho_{AB}\le\sum_i w_i\,\alpha_i\otimes\beta_i
             \le M\,\alpha\otimes\beta,\qquad
                         M=(\textstyle\sum_i\sqrt{w_i})^2\le C .
$$
$\alpha,\beta$ 分别以 $\sqrt{w_i}$ 为权平均后归一。因而 $I(A:B)\le\log M$。要使互信息趋零，不需分别估计三份 von Neumann 熵的连续模。

写 $d=\|\rho_{AB}-\rho_A\otimes\rho_B\|_1$，取 $0<\lambda<1/2$，置
$$
   \sigma=[(1-\lambda)\rho_A+\lambda\alpha]
              \otimes[(1-\lambda)\rho_B+\lambda\beta],\qquad
   \rho'=(1-\lambda)\rho_{AB}+\lambda\sigma .
$$
由 $\rho_{AB}\le M\lambda^{-2}\sigma$，有
$$
      \|\log\rho'-\log\sigma\|\le\log(2M/\lambda^2)
$$
在共同支撑上成立。令左侧对数差为 $J$。由 $\rho'\ge(1-\lambda)\rho_{AB}$ 及相对熵非负，
$$
 \begin{aligned}
 I(A:B)&\le D(\rho_{AB}\Vert\sigma)
       \le \operatorname{Tr}\rho_{AB}J-\log(1-\lambda)\\
 &\le D(\rho_A\otimes\rho_B\Vert\sigma)
           +d\log(2M/\lambda^2)-\log(1-\lambda)\\
 &\le d\log(2M/\lambda^2)-3\log(1-\lambda).
 \end{aligned}
$$
以上可先对两侧施有限秩投影并附加余项标号，乘积支配不变，最后用相对熵下半连续。取 $\lambda=d$ 于小 $d$，略减上节的幂次即证 (1)。

特别地，即使先在 $A$ 或 $B$ 各作任意测量，同时保留记录，测量后剩余系统在给定记录下的平均互信息也至多为原 $I(A:B)$，用数据处理及两次链式公式。若额外测量的区域本身横跨两个原先的分离带，不能以此删去该测量。
