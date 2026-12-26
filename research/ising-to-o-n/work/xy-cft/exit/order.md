# 热同伦在各个固定阶上的无维数估计

**研究推导，待复核。** 沿用[双向热同伦](hodge.md)的有限表。下面给出同一原函数算子在若干组不同指数上的同时上界，允许任意小的指数差。其用途是让局部表先嵌入完整球面实验，再作[光滑投影](../isolation/project.md)，避开硬边缘的后验通路。

## 条件

固定次数 $1\le k\le5$ 及指数 $1<r<p<\infty$。用 $s\in[0,T]$，$\lambda=e^{-s/2}$，$Y_s=\lambda X+Z$，$\mu_s$ 为其律，$C_s$ 为给定 $Y_s$ 后 $\lambda X$ 的协方差。信号的指数矩条件同前。假定对任一 $k$ 形式 $u$ 有
$$
     \int\langle u,C_s^{[k]}u\rangle\,d\mu_s
                \le \sigma\int|\nabla u|^2d\mu_s+
                          A(s)\int |u|^2d\mu_s,                     \tag{1}
$$
其中 $[k]$ 对每槽作用再求和。取 $\sigma>0$ 充分小，仅依赖 $p$。只用几乎每个 $s$ 的条件。

另设 $1\le M<\infty$，在 $X$ 的单位精度另增一份单位精度的独立高斯观测，联合密度对纯高斯的二阶矩至多 $e^M$。这等价于给 $X$ 的一份观测乘 $\sqrt 2$ 振幅。若只对部分坐标或正交投影作这项实验，密度二阶矩不会增加。

设终点 $K_k$ 有 $\|K_k a\|_{r,\mu_T}\le B\|a\|_{p,\mu_T}$。则[同一热同伦 (5)](hodge.md#分开的两个方向)有
$$
       \boxed{\qquad
          \|H_k\omega\|_{r,\mu_0}
                  \le C_{p,r,k}(B+\sqrt M)
                        e^{\int_0^T A(s)\,ds}\|\omega\|_{p,\mu_0}.
                         \qquad}                                   \tag{2}
$$
和二阶结论同时使用时，均可取同一终点的高斯旋转。同伦不依赖所选指数。

## 形式的 $p$ 阶演化

写 $u_s$ 为[反向方程 (3)](hodge.md#分开的两个方向)的解。$\nabla b_s=C_s-I/2$。逐项用 $|u_s|^p$ 作能量得
$$
 \begin{split}
     \frac d{ds}\int |u_s|^p\,d\mu_s
         &\le -c_p\int |u_s|^{p-2}|\nabla u_s|^2d\mu_s
                     -\frac{pk}{2}\int |u_s|^p d\mu_s\\
         &\quad +p\int
                  \left\langle |u_s|^{p/2-1}u_s,\,
                         C_s^{[k]} |u_s|^{p/2-1}u_s\right\rangle d\mu_s ,
           \qquad c_p=\tfrac p2\min(1,p-1).
 \end{split}
$$
梯度项来自 $|u|^p$ 的 Hessian 乘 $-1/2$。严谨地先把每个范数幂中的 $|u|$ 换成 $(|u|^2+\delta)^{1/2}$，后两项的 $|u|^p$ 取 $(|u|^2+\delta)^{p/2-1}|u|^2$。末项中形式的梯度模至多 $\max(1,p/2)(|u|^2+\delta)^{(p-2)/4}|\nabla u|$。由 (1)，选 $p\sigma\max(1,p/2)^2\le c_p/2$，吸收梯度后积分并送 $\delta\to0$，有
$$
        \|u_s\|_{p,\mu_s}\le
               e^{-ks/2+\int_0^s A(\tau)d\tau}\|\omega\|_{p,\mu_0}.
                                                                    \tag{3}
$$
截断与分部积分如[有限表论证](hodge.md#有限表中的解和交换)。$1<p<2$ 时先在正的 $\delta$ 处吸收，再送极限，避免零点求导。

## 前向一步的高斯分部积分

给定 $s>0$，另取 $Z'$ 独立标准高斯，写
$$
       Y_0=X+Z,\qquad W=\lambda Y_0+\sqrt{1-\lambda^2}Z',
                         \qquad m_s=E[\lambda X\mid W].
$$
这次 $W$ 具有 $\mu_s$ 律。在[正向平均](hodge.md#分开的两个方向)中分部积分，得到
$$
       (P_s d_s^*u_s)(Y_0)
           =E\left[
           \iota_{\,W-m_s-Z'/\sqrt{1-\lambda^2}} u_s(W)
                                             \ \middle|\ Y_0\right].
                                                                    \tag{4}
$$
这里 $P_s$ 只逐系数作用，外乘次数因子随后补回。内乘的向量可写为
$$
        \lambda X-m_s+\frac{\lambda}{\sqrt{1-\lambda^2}}Z'',
                       \qquad Z''=\sqrt{1-\lambda^2}Z-\lambda Z' .
$$
$Z''$ 独立于 $(X,W)$。若在 (4) 中先按向量范数估计，会多出坐标数的平方根。只须估计在看过 $W$ 后再选的一维投影。

令 $h_W$ 是 $X+\xi$ 给定 $W$ 后对标准高斯的密度，$\xi$ 为新噪声，$G=\|h_W\|_{2,\gamma}\ge1$。由 $M$ 的条件及 Cauchy，$E G\le e^{M/2}$。对 $W$ 给定后任意选择的单位向量 $v$，
$$
          \Pr(|v\cdot X|>a\mid W)
           \le 2\Pr(|v\cdot(X+\xi)|>a\mid W)
           \le C G e^{-a^2/4}.
$$
第一步只须新增噪声符号与已知信号相同。故 $v\cdot X$ 的每个固定条件矩的根至多为 $C_r(1+\log G)^{1/2}$，后者的任意固定阶普通范数至多 $C'_r\sqrt M$。减去条件均值仅多付二倍。

对给定 $W$ 的 $u_s(W)$，映射 $z\mapsto\iota_z u_s(W)$ 的 Hilbert–Schmidt 范数平方是 $k |u_s(W)|^2$。取此矩阵的奇异值分解，先对不小于二的固定阶在平方和上用 Minkowski，二以下直接用二阶。这就只用前段的一维矩和 $Z''$ 的一维高斯矩。用条件 Jensen、$1/r=1/p+1/a$ 的 Hölder 以及 (3)，得到
$$
  \|P_s^{(k-1)} d_s^*u_s\|_{r,\mu_0}
       \le C_{p,r,k} e^{-(k-1)s/2}\lambda
          \left(\sqrt M+(1-\lambda^2)^{-1/2}\right)
                                       \|u_s\|_{p,\mu_s}.
$$
在 (5) 的时间积分中，$s\downarrow0$ 时只有 $s^{-1/2}$，$s\to\infty$ 时有指数衰减。终点一项直接用 (3) 和 $B$ 即得 (2)。对弱输入的延拓与[二阶版本](hodge.md#有限表中的解和交换)相同，可先在所有所用指数中同时作光滑逼近。
