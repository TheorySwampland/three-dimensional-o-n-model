# 允许低能余项的圆盘传播

**条件定理，研究推导待复核。** 采用[圆盘判据](disk.md)的真自由平面和物理时间。将[矩形部分和](partial.md#格点定理)中已经达到的误差和能量增长用于圆盘，说明此时还缺相应的空间分解。

## 放宽的假设

仍令 $H_R=-R\log A$，$P_L=\mathbf1_{[0,L]}(H_R)$，$0<v<r$，$v+10\delta<r$。假设有 $B_R,C_R$，满足[两个局部和的支撑条件](disk.md#两个局部和)，系数总变差乘相应算子范数的和允许为 $\exp(C R^\sigma)$，其中 $0<\sigma<1$。此外设
$$
 \begin{split}
   \|P_{\lambda R}(B_R+C_R-H_R)P_{\lambda R}\|&\le e^{-cR^\sigma},\\
   \|P_L B_R P_L\|+\|P_L C_R P_L\|&\le C(L+R^{1-\kappa})
                  \qquad(0\le L\le\lambda R),                       \tag{1}
 \end{split}
$$
$\lambda,\kappa,c>0$ 固定，$\kappa$ 可减小到 $0<\kappa<1$。第二式在每个固定物理能量带上允许按严格低于一次的任意幂增长。

也允许 $B_R$ 的各项支在固定有限个盒内，各盒闭包在 $D_r$ 中。这时要给每个盒选稍宽而闭包仍在 $D_r$ 中的矩形，取 $\delta$ 小于这些[宽矩形](duality.md#矩形)给出的时间宽度的四分之一。$C_R$ 各项仍须在紧环带上为足够小的盒，或整体在一份固定充分大方窗的外部。各项的预先时间平移测度支撑在 $[-\delta,\delta]$。

## 结论

记 $\alpha_t(X)=e^{itH_R}X e^{-itH_R}$。有固定 $\epsilon>0$，使 $D_\epsilon$ 内任意量子收缩 $X$ 与 $D_r^c$ 上带任意辅助的联合收缩 $Y$ 满足
$$
   \sup_{X,Y}\left\|
       P_{R^{1-\kappa}}\left[\int f(t)\alpha_t(X)\,dt,Y\right]
                       P_{R^{1-\kappa}}\right\|
                                =O_{f,p}(R^{-p})                    \tag{2}
$$
对任意 $f\in C_c^\infty(-v,v)$ 和任意 $p>0$。结论因而包括[磁双锥的强实现](disk.md#同一磁子列上的使用)。

先取 $\sigma<\nu<1$，所有短时间窗用阶 $1/\nu$ 的紧支 Gevrey 函数。按前文写 $X_t=\int\varphi(s)\alpha_{t+s}(X)ds$，$\varphi$ 支在 $(-\delta,\delta)$。以同阶同支撑积分一的实窗 $g$ 作 $B_R,C_R$ 的另一次时间平滑，记 $\widehat K,\widehat M$，并以 $Q$ 为能量小于 $\lfloor\lambda R\rfloor$ 的投影，$K=Q\widehat KQ,\ M=Q\widehat MQ$。以下可取 $\varphi$ 为固定 Gevrey 窗乘 $e^{i\omega s}$，$|\omega|\le R^{1-\kappa}$。

## 保留固定原始能带

以 $E_i=\mathbf1_{\{i\le H_R<i+1\}}$ 记能量格投影，$b_R=R^{1-\kappa}$。如[平滑后的估计 (5)](disk.md#低能上的两种交换)，对任意 $N$，
$$
 \|E_i K E_j\|+\|E_i M E_j\|
       \le C_N (b_R+\max(i,j))(1+|i-j|)^{-N}.                       \tag{3}
$$
若去掉 $Q$，以原始范数和最优分部阶数另有
$$
 \|E_i\widehat K E_j\|+\|E_i\widehat M E_j\|
       \le C\exp\{C R^\sigma-c |i-j|^\nu\}.                         \tag{4}
$$
$X_t$ 和伴随同样有 (4)，其中 $C R^\sigma$ 可删去，$|i-j|$ 换成 $|i-j\pm\omega|$。故在相距固定比例 $R$ 的两个能量区之间，均有伸缩指数小界，可以在任何有限次乘积中逐次缩小能带。

由[方窗及矩形的高斯界](duality.md#矩形)、[两小盒的高斯界](../intersect/angle.md#结论)，可取充分小 $\lambda_0>0$，使下式成立，记 $P_0=P_{\lambda_0R}$，
$$
   \|P_0[K,Y]P_0\|+\|P_0[X_0,Y]P_0\|
    +\sup_{|t|\le v}\|P_0[M,X_t]P_0\|
                             \le C e^{-c' R^\nu}.                   \tag{5}
$$
几何取法同[两种交换](disk.md#低能上的两种交换)。现说明高斯如何保留此速率。高斯围道结论还可带模至多 $c_1R$ 的调制频率，见[时间频带](crossing.md#时间零值和频带)，也可直接在带留白的有序表达上使用这一调制后再撤去留白。以 $G_R$ 记物理宽度为 $O(R^{-1/2})$ 的相应高斯，在时间积分内插入 $1=\int G_R(s-y)dy$。仅需 $y$ 在测试支撑的固定开邻域，余下由高斯尾吸收。将窗按 Fourier 积分展开，$|\xi|\le c_1R$ 用调制结论，余下由 $|\omega|=o(R)$ 及 Gevrey 尾给 $O(e^{-c R^\nu})$。这正是[固定低频转移](../energy/frequency.md#频率窗)所用的插入。$R^\sigma$ 的损失由 $\nu>\sigma$ 吸收，(4) 允许最后压至 $Q$。

由于 $g$ 积分一，(1) 在 $Q$ 内对平滑和成立。结合 (4)、(5)，取 $P_1=P_{\lambda_0 R/2}$，得
$$
     \|[K-H_R,X_t]P_1\|+
     \|[K-H_R,X_t^*]P_1\|\le C e^{-c'' R^\sigma}.                  \tag{6}
$$
具体地先在 $P_0$ 内换成 $-[M,X_t]$，两份加法误差只需 (1)。在 $P_0$ 外，一端固定在 $P_1$，两因子乘积至少一次跨过正比例能隙，用 (4)，乘 $H_R$ 也可求和。

## 能量矩只须保持同阶

对任意固定 $m>0$，
$$
       \sup_{|u|\le v}
      \|(b_R+H_R)^m e^{-iuK}P_{b_R}\|\le C_{m,v} b_R^m.               \tag{7}
$$
事实上在[变阶矩 (8)](disk.md#变阶矩)的计算中以 $b_R+j$ 作第 $j$ 格权，取固定阶 $m$。由 (3)，两格权比的 $m$ 次幂与反向比之差，乘 $\max(b_R+i,b_R+j)$ 后至多 $C_m |i-j|(1+|i-j|)^{m+1}$，故取 $N>m+4$ 即可按行列求和。能量矩的导数至多为该矩的固定倍数，积分即得 (7)。

于是 $e^{-iuK}P_{b_R}$ 在任一更小的固定原始带外只有任意幂小的尾，因为 $b_R/R=R^{-\kappa}$。对[移动两个端点 (9)](disk.md#随区域能量移动两个端点)的积分，先在两端都限制到 $P_{\lambda_0R/4}$，所付误差任意幂小。此处 $\|K\|=O(R)$，而 $[H_R,X_t]$ 的范数至多 $\|\varphi'\|_1=O(1+b_R)$。两端限带后，第一项用 (6)，第二项先按 (4) 将 $X_t$ 的输出截到 $P_1$ 再用 (5)。最后零时刻用 (5)，得到 (2) 对上述调制窗的结论，误差对所允许调制一致。

将一般光滑紧支 $f$ 用有限个上述类型的窗 $\varphi_j$ 覆盖，各窗在相应小支撑上取一。以光滑单位分解 $f=\sum f_j$，写 $f_j$ 为 $\varphi_j$ 乘其自身的 Fourier 积分。对 $|\omega|\le b_R$ 用前述估计，余下直接用 $f_j$ 的 Fourier 尾即可。这里不要求 $f$ 本身为 Gevrey 类。
