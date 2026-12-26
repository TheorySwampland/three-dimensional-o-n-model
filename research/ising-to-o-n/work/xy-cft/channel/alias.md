# 两侧真记录下去掉三次及以上角谐波

**条件定理，研究推导待复核。** 取三维自由 XY 在 $\beta_\chi$ 的[非零全格距极限](../normalization.md)。记 $q=2\Delta$，$D_2$ 为[真二荷维数](../pole/exponent.md)，故 $1<q<D_2\le3/2$。本页对真号作附加限制
$$
                         q\le 6/5.                                  \tag{1}
$$
未从全格距前提推出 (1)。两侧给定时使用[标准柱曲率的次线性幂界](../intersect/stiff.md)，不需要它一致有界。

## 报告和附加记录

取 $H$ 为边长同阶于 $R$ 的长方体或固定比例立方壳，$N=|H|\asymp R^3$。以 $S$ 表其上全部真自旋。允许任意额外资料 $E$，假设
$$
                       I(E:S)\le C R^{1-\delta},
                     \qquad 0<\delta<1 .                            \tag{2}
$$
特别地，$E$ 可同时包含与壳有正比例间隙的内盒及全部外部真记录，按[扭转分片](../risk/layer.md#次线性熵)在两道空隙各取一处切口即可。记
$$
           c_R=R^{3-q+o(1)},\qquad \lambda=t/c_R,\quad 1\le t\le R^\xi .
$$
给定 $S$ 后各点报告 $Y_i$ 独立，且与 $E$ 条件独立，分别只读 $s_i$。假设有一致有界、固定维数、Haar 均值为零的 Borel 函数 $F_i$，使对每个单点先验 $\pi$，
$$
         D(\mathcal L_\pi(Y_i)\Vert\nu_i)
             \le C(\lambda|\pi F_i|^2+\lambda^2),                    \tag{3}
$$
$\nu_i$ 为固定概率参考。可取标准高斯加 $\sqrt\lambda F_i$，因为 $1+\chi^2$ 是 $\pi^{\otimes2}$ 下 $\exp(\lambda F_i\cdot F_i')$ 的均值。也可取独立概率至多 $C\lambda$ 读一个预定坐标真号，$F_i$ 为该号，参考为激活后公平。可以混合有限种通道并公开选择。

写 $\widehat{\ }$ 为给定 $E,Y$ 的预测。令 $B_i:S^1\to\mathbb R$ 为任意一组模至多一且第 $0,\pm1,\pm2$ 次谐波为零的函数。存在 $\xi,\eta>0$，使
$$
       \boxed{\qquad
       \lambda\sum_{i\in H}\mathbb E
                     (|\widehat{B_i(s_i)}|^2+|\widehat s_i|^4)
                                     \le C R^{-\eta}.
              \qquad}                                               \tag{4}
$$
若另有
$$
                         D_2(2-q+\delta)>q,                         \tag{5}
$$
则只要求 $B_i$ 的第 $0,\pm1$ 次谐波为零即可。每点可只给 $E,Y$ 的一部分用于预测，允许略去不同资料。

## 任意有界函数的初始预测

任取 $1/2<b<\Delta$，令 $\alpha=b/(1+b)$。对 $Z$ 为任意资料，$T_i$ 为模至多一、Haar 均值零的单点函数，有
$$
       N^{-1}\sum_i\mathbb E|\mathbb E[T_i(s_i)\mid Z]|^2
                     \le C_b[R^{-2b}+(I(Z:S)/N)^\alpha].           \tag{6}
$$
先只保留 $1\le|k|<k_0$ 的频率。每一固定 $k$ 的 $l$ 块均值二阶范数至多 $C_k l^{-b}$，对 $k=1$ 用磁二点，对其余次用[整荷倍数](orientation.md#定向计数)。由[球谐红外界 (8)](polynomial.md#块差及任意资料)逐频率求和即够，最后才乘上各点的 Fourier 系数。

尾部记 $V_i$，模有固定上界。有某个 $\omega>0$ 使全正边界在半径 $l$ 的中心磁化满足 $W_l\le C l^{-\omega}$，由[软场一臂](../charge/soft.md#一臂与软场)及 $T_l\le Cl$。由[任意外角对齐](../entropy/harmonic.md#偶点的真角密度)，只用 $W_l$ 的这个弱幂次，
$$
     \|\mathbb E[V_i\mid Q_l(i)^c]\|_\infty
                   \le C_{k_0} l^{-\omega k_0}.
$$
确实充分大的 $l$ 时逐项求和 $2\sum_{k\ge k_0}W_l^k$，小尺度只用点值界。对 Borel 函数可先作 Fejér 平均，单点条件律有有界密度，再取极限。取 $\omega k_0>3/2$，则任意确定权 $v$ 满足
$$
       \log\mathbb E e^{\sum_i v_i V_i(s_i)}\le C\sum_i v_i^2 .      \tag{7}
$$
为完整起见，在[多尺度局部和](../entropy/harmonic.md#一个局部和的引理)中从点值逐级减去半径 $l=1,2,4,\ldots$ 的盒外预测。相邻两档的差在给定较大盒外后均值为零，仅用到半径 $2l+1$ 邻域。把中心按坐标模 $8l+8$ 分组，每组条件于互不相邻盒的公共外部后可用独立有界和。该组的 $\psi_2$ 范数至多 $C l^{-\omega k_0}(\sum_{\rm 组} v_i^2)^{1/2}$，再对分组作 Cauchy，付 $C l^{3/2}$。各档可和，最外预测按点趋零，由中心化即得 (7)。用熵变分，尾部对 (6) 的贡献至多 $C I(Z:S)/N$，大于一时取平凡界。

特别地，若所有点用**同一个**模至多一的实 Borel 函数 $T$，则由 (7) 及有限次多项式的红外高斯支配，对任意有限支撑表 $v$ 有
$$
      \log\mathbb E e^{\sum_i v_i(T(s_i)-\mathbb E T(s_i))}
                            \le C\langle v,L^{-1}v\rangle .
$$
确实 $L^{-1}\succeq I/12$，不同频率及尾部只用 Hölder，常数与 $T$ 无关。此推论只用弱一臂与固定次数二点衰减。

## 给每个高次谐波另读一份块差

固定 $k$，记 $U_i=(\cos k\theta_i,\sin k\theta_i)$。对于 $3\le k<k_0$ 取 $d=3/2$，因角二点至多为磁二点的三次幂，绝对可和。对 $k=2$ 若满足 (5)，取 $d<D_2$ 充分接近 $D_2$。两种情形每个 $l$ 块上均值的二阶范数至多 $C l^{-d}$，且
$$
                         q(1+1/d)< 3-(1-\delta).                   \tag{8}
$$
对 $d=3/2$，正是 (1) 及 $\delta>0$ 给出严格性。

在二进块差投影 $D_l$ 上采用[虚拟高斯](../risk/infrared.md#另读一次块差)
$$
                         Z=l^{-1}D_l U+W,
$$
$W$ 是另取的独立标准高斯。由[球谐红外界](polynomial.md)，$Z$ 对所有线性探针都有统一的次高斯二次型上界，故
$$
       \mathbb E\|D_l\widehat U\|^2
           \le C l^2 I(Z:E,Y)
           \le C l^2[I(E:S)+I(Z:Y)] .                              \tag{9}
$$
第二步因 $E-S-(Z,Y)$，有 $I(Z:E\mid Y)\le I(S:E\mid Y)\le I(S:E)$。

给定 $S$ 时逐点用 (3) 并对高斯用信号能量，得
$$
       I(S:Z,Y)\le C N(\lambda+l^{-2-2d}).
$$
逐点给出 $Y$，条件于 $Z$ 及已给答案，用 (3) 控制每个相对熵。预测平方可增到给定整表 $Z,Y$，由 (6) 得
$$
 \begin{aligned}
       I(Z:Y)&\le \mathbb E D(\mathcal L(Y\mid Z)\Vert\otimes_i\nu_i)\\
       &\le C N\lambda[\lambda+R^{-2b}+\lambda^\alpha+
                                      l^{-(2+2d)\alpha}].
 \end{aligned}                                                       \tag{10}
$$
这里 $E$ 没有进入。对 $l<r$ 的各档用 (9)，其余只用 $r$ 块均值。由于 $(2+2d)\alpha<2$，求和得到
$$
    N^{-1}\mathbb E\|\widehat U\|^2\le
     C\left[r^{-2d}
         +r^2\left(\frac{I(E:S)}N+\lambda R^{-2b}+\lambda^{1+\alpha}\right)
         +\lambda r^{2-(2+2d)\alpha}\right] .                       \tag{11}
$$
取 $r$ 同阶于 $R^{q/(2d)+\epsilon}$，$\epsilon>0$ 充分小。乘 $N\lambda$ 后，第一项与 (2) 项由 (8) 节省正幂。其余各项在 $\epsilon=\xi=0$ 时的幂依次为
$$
     q(1+1/d)-(3-q)-2b,\quad
     q(1+1/d)-(3-q)(1+\alpha),\quad
     q(1+1/d)(1-\alpha)-(3-q).
$$
由 $q\le6/5$、$d>1$、$\alpha>1/3$ 全部严格负。于是小正 $\epsilon,\xi$ 仍可用。大于等于 $k_0$ 的整个余项用 (7)，只付 $C\lambda[I(E:S)+N\lambda]$。这就给出 (4) 的第一部分。

## 一次谐波的四次和

此处直接用 $I(S:E,Y)\le C(R^{1-\delta}+N\lambda)$。对 $D_l\widehat s$ 用点上均匀概率与真实样本的乘积范数。二阶范数由[红外块差](../risk/infrared.md#块差的原始熵界)至多 $C l\sqrt{R^{-2-\delta}+\lambda}$，任意固定高阶范数至多 $C_p l^{-b}$，因磁块均值有 Wick 上界。后者也适用于最粗一档。取 $b$ 充分接近 $\Delta$，在二阶与高阶间插值到四阶，二阶的权 $\theta$ 可取在 $(b/(1+b),1/2)$。按
$$
    \min\{l^{-b},\,l^{\theta-b(1-\theta)}
                      (R^{-2-\delta}+\lambda)^{\theta/2}\}
$$
求二进和，得到四次均值至多 $C[R^{-4b}+(R^{-2-\delta}+\lambda)^{2b/(1+b)}]$。乘 $N\lambda$，在 $b=\Delta,\xi=0$ 的极限处只须 $q<4/3$，由 (1) 成立。这证明了 (4) 的余项。
