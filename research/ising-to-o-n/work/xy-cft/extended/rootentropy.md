# 带荷环与真空的相对熵只有有界端点误差

**伸缩不动磁聚点上的研究推导，待复核。** 取[完整环](../clock/rate.md#观察和结论)的扩张表 $A_n=(C_n,t)$。$p_n$ 为真空律，$\nu_n=\nu_{\chi,n}^A$ 为正侧带荷平稳律，$d=d_\chi$，$a=-\log\rho$。置
$$
          Q_n=e^{and}\sqrt{p_n\,\tau_\chi p_n},
       \qquad R_n=\frac{d\nu_n}{dQ_n}.
$$
$Q_n$ 是有限正测度，未另归一。按[根积的固定倍数界 (1)](rootbound.md#结论)，其总质量有两个正的常数界。

## 结论

有固定 $C,c>0$，对每个 $t\ge0$ 都有
$$
          \boxed{\begin{aligned}
           \Pr_{\nu_n}(\log R_n>t)&\le C e^{-c t^{3/2}},\\
           \Pr_{\nu_n}(\log R_n<-t)&\le C e^{-t}.
          \end{aligned}}                                          \tag{1}
$$
故 $R_n$ 在 $Q_n$ 下有一切固定正阶矩，一致于 $n$。并有
$$
       \boxed{\qquad
             D(\nu_n\Vert p_n)=and+O(1).
               \qquad}                                            \tag{2}
$$
更明确地，$X_n^\pm$ 表同一试验中的两侧对数似然，即在本侧读 $\log(d\nu_{\chi,n}^A/dp_n)$，在 $t-\chi$ 侧读 $\log(d\nu_{-\chi,n}^A/dp_n)$。则
$$
                \tfrac12(X_n^++X_n^-)=and+\log R_n.                \tag{3}
$$
因而左右平均的中心误差有 (1) 两尾。未给出单侧的有界波动。

## 提取底态和密度尾

给定 $L>d+1$，用[全带的盘模右逆 (1)](../copy/frame.md#结论)，取荷为 $\chi$ 的 $X\in M_1$ 满足
$$
       \mathbf1_{\{D_{\rm p}\le L\}}x_1(X)=v_\chi,\qquad
                            \|X\|\le e^{C(1+L)^2}.
$$
令 $\ell$ 为充分大的正整数。圆环外用一只略大的正则方环，内外边长分别可比 $\rho^n$ 和一，包住原环并保留[转移夹逼 (2)](rootphase.md#夹在两个转移之间)中的全部余量。该处内外制备位置分别为 $\rho^{n+\ell},\rho^{-\ell}$，两端同取 $X/\|X\|$。方环的根积投到原环只会增加为至多原环的根积。于是对任意原环事件 $F$，有
$$
  \left|\langle y,U_n(F)y\rangle\right|
          \le \exp(C(1+L)^2+2a\ell d)\,Q_n(F),
   \quad y=\rho^{\ell(D_{\rm p}-d)}x_1(X),
   \quad U_n(F)=e^{and}T_{\chi,n}(\mathbf1_F).
$$
写 $v=v_\chi$。则 $\|y-v\|\le e^{C(1+L)^2-a\ell(L-d)}$。$U_n$ 的范数至多一，由[整荷收缩](../oddgain/contraction.md#结论)。代入 $\nu_n(F)=\langle v,U_n(F)v\rangle$，得到
$$
          \nu_n(F)\le
                e^{C(1+L)^2+2a\ell d}Q_n(F)
                         +C e^{C(1+L)^2-a\ell(L-d)} .              \tag{4}
$$
两端有限档数允许留给方环夹逼，预定充分大的 $\ell$ 不需依赖 $n$。固定 $L$ 后先送 $\ell\to\infty$ 即得 $\nu_n\ll Q_n$。

对充分大 $t$，先取 $\ell=\lfloor c_1t\rfloor$，使 $2a\ell d\le t/4$；再取 $L=d+2+c_2\sqrt t$，$c_2$ 足够小使 $C(1+L)^2\le t/4$。对 $F=\{R_n>e^t\}$ 用 (4)，首项至多 $e^{-t/2}\nu_n(F)$，余项至多 $C e^{-c t^{3/2}}$，吸收即得第一尾。第二尾只用 $Q_n(1)\le C$。

## 两侧似然和

由[平稳律的两侧交换](../clock/rate.md#概率律和两侧的相容性)，$\tau_{-\chi}\nu_n=\nu_{-\chi,n}^A$。故在本侧坐标中 $X_n^-$ 就是 $\log(d\nu_n/d(\tau_\chi p_n))$。两份对数相加即得 (3)。各自的负尾至多 $e^{-t}$，正部可积也可由 (1)、(3) 及另一侧负尾看出。再由[镜像相容性](../clock/rate.md#概率律和两侧的相容性)，两者分布相同，积分即得 (2)。

同一结论对夹在只差固定档数的两个圆环间的正则方环成立。对 (1)，仍用稍大的方环取端点，把短圆环、待测方环和外部圆环的固定差额计入常数。具体在较大圆环中读取该方环表，再用 (4) 及根积投影单调性，真空和带荷的边缘都取真投影。对 (2)，直接用相对熵的投影单调性夹逼即可，无须要求方环的选取保持镜面对称。
