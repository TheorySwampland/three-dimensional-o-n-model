# 大振幅附近的尺度平均给出四次角流核

**研究推导，待复核。** 沿用[振幅极大值](peak.md)的 $Y_s,M_s,D_s$，取任意 $R\to\infty$ 且 $Y_R\to\infty$，例如[同一列上纪录](charge.md)。取正数 $\epsilon=\epsilon_R\to0$ 充分慢，令
$$
       w_R(s)=\exp(-\epsilon|\log(s/R)|),\qquad
       H_R=\int_1^\infty w_R(s)Y_s\,\frac{ds}{s},\qquad
       d\pi_R(s)=\frac{w_R(s)Y_s}{H_R}\,\frac{ds}{s}.
$$
由 $Y_s\le s^{o(1)}$，$H_R$ 有限。$b(s)$ 的固定倍率比较给 $H_R\gtrsim Y_R$。可要求 $\epsilon H_R\to\infty$，且在 $\pi_R$ 下
$$
       \frac{\log s}{\log R}\to1,\qquad Y_s\to\infty
                               \qquad\text{依概率}.                 \tag{1}
$$
第一条用固定 $\epsilon$ 时两边 $s<R^{1-\delta}$、$s>R^{1+\delta}$ 的未归一积分都趋零，再慢慢减小 $\epsilon$。第二条用 $\pi_R(Y_s\le C)\le2C/(\epsilon H_R)$。

## 精确系数

在各自的离零紧集上局部一致地有
$$
 \boxed{\begin{aligned}
       \int M_s(p)\,d\pi_R(s)&\longrightarrow
                       |p|\left(I-\frac{p p^{\mathsf T}}{|p|^2}\right),\\
       \int (D_s)_{ij}(x)\,d\pi_R(s)&\longrightarrow
               \frac{2}{\pi^2|x|^4}
                       \left(2\,\frac{x_i x_j}{|x|^2}-\delta_{ij}\right).
 \end{aligned}}                                                     \tag{2}
$$
这是整数流协方差，取真角流的分离点平均时有整体负号。权重中用了 $Y_s$，所以 (2) 不能作为原来任一固定尺度上 $m(|p|)=|p|$ 的证明。对任何固定磁窗词，将单个真实角流按 $s^2/\sqrt{Y_s}$ 归一，平均后的配对仍趋于零。事实上[单键面积因子](../../ising-iii/current.md#单键的面积因子)使其绝对值至多为 $C/\sqrt{Y_s}$，而 $\int Y_s^{-1}d\pi_R(s)\le2/(\epsilon H_R)\to0$。

## 证明

每个固定 $a>0$ 均有
$$
              \frac1{H_R}\int_{s\ge\max(1,1/a)}
                           w_R(s)Y_{a s}\,\frac{ds}{s}\to1.         \tag{3}
$$
换元后权重之比在 $e^{\pm\epsilon|\log a|}$ 之间，任何漏掉的固定有界区间只付 $O_a(1)/H_R$。因此按[极大值列的证明](peak.md#紧性与旋转)，平均核在离零紧集上相对紧，空间极限有 $C |x|^{-4}$ 界，频率极限有 $C |p|$ 界。说明三处细节。

* 未平均的核已有各紧集的统一上界及等度连续估计，因 $b(t)$ 不增，且 $b(c t)\lesssim c^{-2}b(t)$ 于 $c<1$。这是[单步极限的紧性](../../ward/step.md#角流的单步极限)部分。空间插值中的阶梯误差由 $s\to\infty$ 依概率消去，频率核仍有一致的二次多项式界。故两个极限仍互为 Fourier 变换，空间侧只取离零部分。
* 在前页 (3) 的第一步上界中，将 $Y_{a s}/Y_s$ 用 (3) 平均得到所需的两个幂界。固定小 $s$ 的部分按 (1) 消失。沿任一横轴，频率核有准确读数
$$
      (M_s)_{00}(0,u,0)=uY_{s/u}/Y_s
                                     -(2-2\cos(u/s))/b(s).
$$
   此处只写 $s\ge\max(1,u)$。按 (3) 首项平均趋于 $u$，第二项平均至多是 $C_u H_R^{-1}\int_1^\infty s^{-2} ds$，趋零。
* 分离点反射正性在平均下保留。对极限点核的有限次测试，逐 $s$ 用相应格点镜像逼近，误差由离零紧集的连续性控制。于是与前页相同，极限旋转协变。零散度在频率侧由格点守恒和紧集上的一致近似得到。

故整个频率极限由轴值唯一确定。最后在 $\widehat f(p)=\int e^{-ip\cdot x}f(x)\,dx$ 的约定下，$|p|^{-1}$ 的逆变换为 $(2\pi^2|x|^2)^{-1}$，可先乘 $e^{-t|p|}$ 作径向积分再送 $t\downarrow0$。作用 $-\delta_{ij}\Delta+\partial_i\partial_j$ 即得 (2) 的空间核。
