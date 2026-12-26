# 给定宏观端点及弱报告后的逐点四次和

三维最近邻自由 XY，取 $\beta_\chi$，假设[非零全格距磁极限](../normalization.md)。用[严格指数](../endpoint/strict.md) $1/2<\Delta<3/4$。这里不要求标准柱曲率有界。关键是对每个尺度添一份只为估计服务的高斯读数，仅向这份读数支付弱报告的互信息，而不用全部弱报告与真自旋的互信息。以下为研究推导，待复核。

## 结果

令 $H$ 为边长与 $L$ 同阶的长方体或固定比例立方壳内的全部真自旋，$N=|H|\asymp L^3$。取任意附加记录 $E$。另给 $Y=(Y_i)_{i\in H}$，给定真自旋后各点独立，$Y_i$ 只依 $s_i$，且私有随机数独立于 $E$。假定每个点有固定参考 $\nu_i$，对任意单点先验 $\pi$ 都有
$$
           D(\mathcal L_\pi(Y_i)\Vert\nu_i)
                  \le C\big(\lambda |\mathbb E_\pi s_i|^2+\lambda^2\big),
                      \qquad 0<\lambda\le1 .                        \tag{1}
$$
允许不同点选用不同通道，也允许各点独立选择通道并给出选择。例子有

* 标准高斯加 $\sqrt{\lambda_i}s_i$，$0\le\lambda_i\le\lambda$。相对纯噪声的 $1+\chi^2$ 为 $\mathbb E_{\pi^2}e^{\lambda_i s\cdot s'}$，二阶展开即得。
* 以概率 $p_i$ 激活，激活时均匀选坐标 $j$ 并只读均值为 $\alpha_i s_i^j$ 的二值回答。若 $p_i\alpha_i^2\le C\lambda$，在相同计划和公平回答的参考下 $\chi^2=p_i\alpha_i^2 |\mathbb E_\pi s_i|^2/2$。

记 $m_i=\mathbb E[s_i\mid E,Y]$。对每个 $1/2<d<\Delta$ 和 $d/(1+d)<\theta<1/2$，有
$$
 \boxed{\qquad
     \frac1N\sum_{i\in H}\mathbb E|m_i|^4
       \le C_{d,\theta}\left[
         L^{-4d}+\left(\frac{I(E:H)}N+
                      \lambda^{(1+2d)/(1+d)}\right)^{2d/(1+d)}
                         +\lambda^{2\theta}\right] .
       \qquad}                                                       \tag{2}
$$
特别地，若 $I(E:H)\le C L^{a_*}$ 且 $a_*<2-\Delta$，则有 $\xi,\eta>0$，在 $\lambda=t/c_a$、$1\le t\le L^\xi$ 时
$$
                \boxed{\quad
                      \lambda\sum_i\mathbb E|m_i|^4\le C L^{-\eta}.
                       \quad}                                        \tag{3}
$$
这里 $c_a=b(a)^2L^3$，$a=1/L$。允许 $a_*=5/4$。若 $E$ 是与报告壳各隔正比例距离的内外两端全部真记录，[扭转上界及分片](layer.md#次线性熵)已经给 $I(E:H)=o(L)$。因此 (3) 在这组几何上无额外曲率输入。

## 块差的原始熵界

将长方体按坐标二等分到单格，壳先分成有界多个长方体。用 $P_r$ 表边长约 $r$ 的块平均，$r$ 沿二进尺度从一到 $\asymp L$。取整时各层沿原有划分细分，直到各块边长在一与二之间再分成单格，使各非空块在自身尺度上有一致宽高比。置 $D_r=P_r-P_{2r}$，为正交投影。对任意实向量表 $f$，
$$
           \log\mathbb E e^{\langle f,D_r H\rangle}
                            \le C r^2\|f\|_2^2 .                    \tag{4}
$$
用[平移不变态的高斯支配](../../continuity/ergodic.md#一任何平移不变态的高斯支配)。场 $D_r f$ 在每个 $2r$ 块内和为零，因此无常量项。对任意有限支撑势 $g$，
$$
       |\langle D_r f,g\rangle|
            \le\|f\|_2\|g-P_{2r}g\|_{2,H}
            \le C r\|f\|_2\|\nabla g\|_2 .
$$
最后一步是矩形块内的 Poincaré 界，可逐轴沿线段求差。由格点格林核二次型的对偶表示得 (4)。

若 $Z$ 是任意资料，$m(Z)=\mathbb E[H\mid Z]$，则相对熵变分公式对 (4) 逐 $Z$ 优化给出
$$
                     \mathbb E\|D_r m(Z)\|_2^2\le C r^2 I(Z:H).     \tag{5}
$$
另一方面，任一块均值在固定阶 $k$ 下的 $k$ 范数至多 $C_k r^{-d}$。由[磁窗矩](../arm/power.md#结果)或二点正则变化和 Wick 上界即得。条件预测保留同一上界。故由正交性
$$
       \frac{\mathbb E\|m(Z)\|_2^2}{N}
         \le C\left[L^{-2d}+\sum_r\min\{r^{-2d},r^2 I(Z:H)/N\}\right]
         \le C'\left[L^{-2d}+(I(Z:H)/N)^{d/(1+d)}\right].
                                                                    \tag{6}
$$
若直接以 $Z=(E,Y)$ 代入 (5)，报告的熵代价可以达到 $N\lambda$。下面将它降低。

## 另读一次块差

在每个尺度单独考虑 $Z=r^{-1}D_r H+W$，$W$ 为独立标准高斯。由 (4)，$Z$ 有一致的次高斯协方差上界 $C I$，故再用相对熵变分有
$$
    \mathbb E\|D_r m(E,Y)\|_2^2
         =r^2\mathbb E\|\mathbb E[Z\mid E,Y]\|_2^2
         \le C r^2 I(Z:E,Y)
         \le C r^2 [ I(E:H)+I(Z:Y)] .                              \tag{7}
$$
末步用 $E-H-(Z,Y)$ 及 $I(E:Z\mid Y)\le I(E:H\mid Y)\le I(E:H)$。

由 (1) 及相对熵链式公式，按任意固定顺序给出 $Y$，有
$$
 \begin{aligned}
       I(Z:Y)
         &\le \mathbb E D(\mathcal L(Y\mid Z)\Vert\textstyle\bigotimes_i\nu_i)\\
         &\le C N\lambda^2+
                     C\lambda\sum_i\mathbb E
                       |\mathbb E[s_i\mid Z,Y_{<i}]|^2\\
         &\le C N\lambda^2+C\lambda\mathbb E\|m(Z,Y)\|_2^2 .
 \end{aligned}                                                       \tag{8}
$$
此时 $Z$ 是独立噪声的块差，没有带入 $E$。由 (1) 在真自旋固定时的上界及高斯通道的能量界，
$$
         I(H:Z,Y)\le C N\lambda+\tfrac12 r^{-2}\mathbb E\|D_r H\|_2^2
                    \le C N(\lambda+r^{-2-2d}).
$$
将它代入 (6)，再回代 (8)，得到
$$
           I(Z:Y)\le C N\big[\lambda^{(1+2d)/(1+d)}
                                      +\lambda r^{-2d}\big].
$$
因此写 $B=I(E:H)/N+\lambda^{(1+2d)/(1+d)}$ 即有
$$
       N^{-1}\mathbb E\|D_r m(E,Y)\|_2^2
                \le C\big[r^2 B+\lambda r^{2-2d}\big].              \tag{9}
$$

## 插值

用点上均匀概率和原样本的乘积记各阶范数。取固定 $k>4$ 使 $1/4=\theta/2+(1-\theta)/k$。将 (9) 与 $k$ 范数的 $C_k r^{-d}$ 界插值，并保留二范数同样可用 $C r^{-d}$，得
$$
  \|D_r m(E,Y)\|_4
     \le C\min\{r^{-d},B^{\theta/2} r^{\theta-d(1-\theta)}\}
                            + C\lambda^{\theta/2}r^{\theta-d}.
$$
第一个上升幂严格为正，最后一项的尺度幂严格为负。用 Minkowski 求和，加最粗一档得
$$
                \|m(E,Y)\|_4
                  \le C\left(L^{-d}+ B^{d/(2+2d)}+\lambda^{\theta/2}\right).
$$
这给 (2)。

最后 $c_a=L^{3-2\Delta+o(1)}$。先令 $d$ 在幂次计算中取极限值 $\Delta$，$\theta$ 取 $1/2$，$t=1$。乘上 $N\lambda$ 后，互信息项的幂为 $2\Delta(a_*+\Delta-2)/(1+\Delta)<0$，最末一项的幂为 $4\Delta-3<0$。$B$ 中另一个来源的幂为
$$
      2\Delta-(3-2\Delta)\frac{2\Delta(1+2\Delta)}{(1+\Delta)^2}<0,
$$
因为 $2+2\Delta-5\Delta^2>0$。最粗档也节省正幂。故可依次选 $d<\Delta$、$\theta<1/2$ 充分接近相应端点，再取 $\xi>0$ 充分小，得到 (3)。
