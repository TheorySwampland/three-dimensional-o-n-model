# 用有限个缩放比例把无界算子送到分裂真空

**研究推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的任一共形不动场，用[完整物理共形表示](../fixed/group.md)、[径向热迹](../copy/purity.md)及[盘模的四分之一幂](../screening/low.md)。以下不涉及两场比较。记 $M$ 为水平单位盘代数，$L_s$ 为长度放大 $s$ 倍的酉，$\Omega$ 为物理真空。对 $0<s<1$，以 $\mathcal B=M\bar\otimes M'$ 和[分裂](../pulserow/annular.md#两个严格分开的边界)置
$$
       \pi_s(A\otimes B)=L_s A L_s^* B,\qquad
          \omega_s=\omega\circ\pi_s,\qquad
          \omega_0=\omega\otimes\omega .
$$
可将任一槽限制到更小的局部代数。外槽不随 $s$ 移动。这里 $\pi_s$ 对有界元为同构，对从属闭算子按其图投影或有界变换推前。

## 一条带任意高次余量的公式

对任一 $L>0$ 有有限个比例 $0<a_j\le1$ 和实系数 $c_j$，使
$$
        \boxed{\qquad
         \left\|\omega_0-\sum_j c_j\,\omega_{a_j s}\right\|_{\mathcal B_*}
                         \le C_L s^L\qquad(0<s\le1/2).
                       \qquad}                                    \tag{1}
$$
可使各 $a_j$ 在 $[1/2,1]$。系数可依赖于本场，不需对所有场的谱间距作下界。

写 $J,\Delta$ 为单位盘模对象，$\mathcal J=\Delta^{1/4}$，$D$ 为径向能量。由[缩盘 (2)](../screening/low.md#全部荷上的四分之一模幂)及 Tomita 公式，内积第二槽线性时，
$$
       \omega_s(A\otimes B)=
           \big\langle\mathcal J (JBJ)\Omega,\,
                                 s^D\mathcal J A\Omega\big\rangle .
                                                                    \tag{2}
$$
对一枚单位本征向量 $v$，两槽各自的系数为正规泛函，范数至多一，因 $\|\mathcal J A\Omega\|\le\|A\|$。其正规性可先把 $v$ 对 $\mathcal J$ 截谱，成为普通向量泛函，再用上述界取范数极限。故每个本征向量给出一份范数至多一的正规乘积泛函。正热步迹有限使总和在前对偶绝对收敛。零能层只有真空，余下能量 $\lambda\ge L$ 的和在 $s\le1/2$ 时至多 $C_L s^L$。取不同能量 $0=\lambda_0<\cdots<\lambda_m<L$，令 $a_j=\exp(-j b)$，$0\le j\le m$，$b>0$ 足够小。用有限多项式
$$
           \sum_j c_j x^j=\prod_{l=1}^m
                          \frac{x-e^{-b\lambda_l}}{1-e^{-b\lambda_l}}
$$
即可保留常数、同时去掉其余各层，得到 (1)。

## 从缩放多项式控制到任意矩

令 $X$ 为从属于 $\mathcal B$ 的闭稠定算子，也可为有限个算子的列。若对每个正整数 $p$ 有有限的 $b_p,C_p$ 使
$$
            \omega_s(|X|^{2p})\le C_p s^{-b_p}
                                   \qquad(0<s\le1/2),              \tag{3}
$$
则乘积真空 $o=\Omega\otimes\Omega$ 满足
$$
            \boxed{\quad o\in\bigcap_{k\ge1}\operatorname{Dom}|X|^k .
                       \quad}                                     \tag{4}
$$
同一结论适用于 (3) 对一族算子有共同常数时的各阶一致界。

确实取 $E_N=\mathbf1_{\{|X|>N\}}$，$N\ge2$。对给定 $q>0$ 先取 $2p>q$，再取 $\eta>0$ 使 $2p-\eta b_p>q$，最后取 $L>q/\eta$。在 (1) 取 $s=N^{-\eta}/2$，得
$$
       \omega_0(E_N)\le C_{p,L}\big(N^{-2p+\eta b_p}
                                            +N^{-\eta L}\big).
$$
积分即得 (4)。此处先选有限的 $p$，允许 $b_p$ 增长任意快。若只要二阶真空向量，一个固定 $p>1$ 的 (3) 就够。只有 $\omega_s$ 向 $\omega_0$ 的单一幂次估计，在 $b_p$ 未知时不能如此使用。
