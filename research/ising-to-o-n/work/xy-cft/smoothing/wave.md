# 所有有号磁源的真协方差型亚高斯界

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。假设[标准柱曲率](../../os/vector/twist.md)一致有界。沿一条格距列，设磁场及各阶矩收敛，二点为 $\delta_{ab}|x-y|^{-2\Delta}$，无接触项，$1/2<\Delta<3/2$。这里只要求二点的精确形状；高阶矩不必已知尺度协变。以 $\Phi$ 表示极限实二分量场。

对每个实向量值 $f\in C_c^\infty(\mathbb R^3)$，
$$
 \boxed{\qquad
       \log E e^{\Phi(f)}\le C\,E|\Phi(f)|^2
             =C\iint\frac{f(x)\cdot f(y)}{|x-y|^{2\Delta}}\,dx\,dy.
         \qquad}                                                     \tag{1}
$$
常数与形状、符号变化、支撑直径和所含的尺度数无关。特别是右边保留所有源之间的抵消。与[逐色 Wick](../../os/cluster.md)直接展开取绝对值不同，证明需要对所有尺度共同使用[重叠磁窗的亚高斯定理](cloud.md)。没有证明这里的 $C$ 可以取 $1/2$。

## 一张零平均窗表

设 $u_i$ 是实向量值光滑窗，支在 $x_i+Q_{r_i}$，且
$$
        \int u_i=0,\qquad \|u_i\|_\infty\le C_0 r_i^{\Delta-3}.
$$
每个二进档内支撑盒的重叠次数至多 $C_0$。对任意实系数和任意有限表，先证
$$
     E\left|\sum_i a_i\Phi(u_i)\right|^2\le C\sum_i a_i^2.         \tag{2}
$$

置 $r=r_i\le r_j=R$，$D=|x_i-x_j|_\infty$。固定
$$
        3/2<\alpha<\min(1+\Delta,3-\Delta).
$$
由二点核有
$$
   |E[\Phi(u_i)\Phi(u_j)]|
         \le C (r/R)^\alpha (1+D/R)^{-2-2\Delta}.                  \tag{3}
$$
$D>8R$ 时，对两槽分别扣掉中心值，核混合导数给 $C(rR)^{1+\Delta}D^{-2-2\Delta}$。近时只扣小槽中心。在该中心半径 $4r$ 内，大窗一端的核差之绝对积分在乘大窗上界以前至多为 $C r^{3-2\Delta}$，外部至多为 $Cr\int_r^{20R}u^{1-2\Delta}du$。两项乘上 $C r^\Delta R^{\Delta-3}$ 即得。$\Delta=1$ 的对数由 $\alpha$ 的严格余量吸收。

在一对半径档上，(3) 沿大窗求和至多 $C(r/R)^\alpha$，沿小窗求和至多再乘 $C(R/r)^3$。这里 $2+2\Delta>3$ 使远距求和一致有限。两行和的几何平均控制该块的二阶算子范数，得到 $C(r/R)^{\alpha-3/2}$。最后在尺度编号上求几何级数，得 (2)。

## 从真格点提升

上述表还有
$$
      \log E\exp\!\left(\sum_i a_i\Phi(u_i)\right)
                                              \le C\sum_i a_i^2 .   \tag{4}
$$
说明如何使用仅有的磁场子列。固定一张有限表，在格距 $a$ 上以原格磁单位 $z(a)$ 取窗权 $z(a)a^3 u_i(a x)$。令 $q_i=\lceil 2r_i/a\rceil$，中心取最近格点。由二点收敛及无接触，
$$
                    X_{q_i}\asymp q_i^3 z(a)^{-2} r_i^{-2\Delta}
$$
对固定表和充分细格距成立，比较常数可独立于表。事实上，用一个半径 $r_i$ 的体窗及一个半径 $10r_i$ 的体窗的二阶矩分别从两侧比较。每处可用支于相应球内的光滑非负窗，较大的窗在半径 $6r_i$ 内至少为一。较小窗的双和至多为 $C z(a)^2 a^6 q_i^3 X_{q_i}$，较大窗至少为其常数倍，两种极限都与 $r_i^{6-2\Delta}$ 同阶。

故每个原格读数的点权均满足[磁窗单位](load.md#窗与费用) $C/\sqrt{q_i^3 X_{q_i}}$，同档覆盖仍有统一界。表内各尺度 $X_{q_i}$ 正比于 $r_i^{3-2\Delta}$ 至共同倍数及一致比较常数，因而相交处的倒数和条件也成立。再取细到原格窗口协方差矩阵与极限矩阵的算子范数差至多一。将每张有限表中达到上述精度的所有格点近似合成一族，(2) 就给其统一紧性。[重叠磁窗定理 (1)](cloud.md#允许跨尺度任意重叠的磁窗表)适用，中心化来自反号。逐表送格距趋零即得 (4)。此处容许充分细的门槛随整张表变化。

## 分解任意源

令 $s=3/2-\Delta$。取紧支光滑标量函数 $\varphi$，积分一，记 $\varphi_r(x)=r^{-3}\varphi(x/r)$。在二进尺度 $r=2^j$ 上写
$$
         \psi_r=\varphi_r-\varphi_{2r},\qquad
         g_r=(\varphi_r+\varphi_{2r})*f .
$$
每一尺度把空间分成边长 $r$ 的半开立方 $B$。在该尺度上用
$$
        v_{r,B}=\psi_r*(g_r\mathbf1_B),\qquad
        a_{r,B}=r^s\|g_r\|_{L^2(B)}.
$$
$u_{r,B}=v_{r,B}/a_{r,B}$ 满足 (2) 所用的零平均、支撑和大小条件，零项略去。确实 $\|\psi_r\|_2\le C r^{-3/2}$。由 Plancherel 和光滑窗的 Fourier 衰减，
$$
   \sum_{r,B}a_{r,B}^2=\sum_r r^{2s}\|g_r\|_2^2
       \le C\int |p|^{-2s}|\widehat f(p)|^2\,dp
       =C' E|\Phi(f)|^2 .                                         \tag{5}
$$
最后一步是 Riesz 核的 Fourier 公式，也可将 $|x|^{-2\Delta}$ 写成 $\Gamma(\Delta)^{-1}\int_0^\infty t^{\Delta-1}e^{-t|x|^2}dt$ 后直接积分。前一步按 $r|p|\le1$ 和 $r|p|>1$ 求和，$s>0$。

在每个尺度 $\sum_B v_{r,B}=\varphi_r*\varphi_r*f-\varphi_{2r}*\varphi_{2r}*f$。按二进尺度望远镜，相应的磁读数由 Fourier 公式和支配收敛在二阶趋于 $\Phi(f)$。对有限段用 (4)、(5)，取几乎处处收敛子列并用 Fatou，证明 (1)。

因此 $\Phi$ 由连续延拓成为从齐次 $\dot H^{-s}(\mathbb R^3;\mathbb R^2)$ 到实随机变量的线性映射，且
$$
                \|\Phi(f)\|_p\le C\sqrt p\,\|f\|_{\dot H^{-s}},
                              \qquad 1\le p<\infty .
$$
同样有号上界也适用于任意事件域下的条件均值，由 Jensen 即得。这里没有断言任意指定背景下的后验涨落满足相同不等式。
