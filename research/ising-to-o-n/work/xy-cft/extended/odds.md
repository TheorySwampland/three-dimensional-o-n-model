# 长环的两相位对数赔率只有两种波动尺度

**伸缩不动磁聚点上的研究推导，待复核。** 用[两段似然](joinphase.md#结论)的平稳过程 $\nu=\nu_\chi^A$、位移 $\sigma$，及 $\rho,a,d$。在长度为 $n$ 的扩张表读
$$
                 Y_n=\frac12\log\frac{\mu_c(t-\chi)}{\mu_c(t)} .
$$
$Y_n$ 的分布关于零对称。确实将[平面镜像](../clock/rate.md#概率律和两侧的相容性)后再将相位加 $\chi$，带荷平稳律不变，真空律与 $\tau_\chi p_n$ 交换。表中可同时保留镜像实施者。

## 结论

存在 $\varsigma\ge0$，使
$$
     \boxed{\qquad
       \big|\|Y_n\|_{L^2(\nu)}-\varsigma\sqrt n\big|\le C,\qquad
                    Y_n/\sqrt n\ \Longrightarrow\
                           \mathcal N(0,\varsigma^2).
          \qquad}                                                 \tag{1}
$$
故 $\varsigma=0$ 时两标号的对数赔率在二阶一致有界。若 $\varsigma>0$，则
$$
      \boxed{\qquad
         \sup_{u\in\mathbb R}
            \Pr_\nu\{|Y_n-u|\le (\log(2+n))^2\}
                          \le C\,\frac{(\log(2+n))^2}{\sqrt n}.
        \qquad}                                                   \tag{2}
$$
在 (1) 的分布极限中，$Y_n$ 也可以换成 $X_n^+-and$ 或 $X_n^--and$，因为[两侧平均误差](rootentropy.md#结论)在二阶有界，且极限律对称。本页未判定哪一种波动发生。

## 二阶的几乎可加性

令 $s_n=\|Y_n\|_2$，$Y_0=0$。按[加法缺陷 (1)](joinphase.md#结论)，单步差 $Y_j-Y_{j-1}$ 的任一固定阶范数有共同界。它中心化且仅用前 $j$ 层。由[平稳最大相关 (3)](../oddgain/contraction.md#整段相关和端点替换)，
$$
 \left|E_\nu Y_m(Y_n\circ\sigma^m)\right|
   \le C s_n\sum_{j=1}^m e^{-c(m-j)}\le C' s_n .
$$
故 $\|Y_m+Y_n\circ\sigma^m\|_2$ 与 $(s_m^2+s_n^2)^{1/2}$ 之差有界，分母为零时直接成立。再用加法缺陷即得
$$
                 |s_{m+n}-\sqrt{s_m^2+s_n^2}|\le C.                \tag{3}
$$
取 $m=n$ 逐次倍增，$r_n=\lim_{j\to\infty}2^{-j/2}s_{2^j n}$ 存在且 $|s_n-r_n|\le C'$。同乘 $2^j$ 后用 (3)，得 $r_{m+n}^2=r_m^2+r_n^2$。于是 $\varsigma=r_1$ 给出 (1) 第一式，特别 $s_n\le C\sqrt n$。

## 四阶及分布极限

有
$$
                              \|Y_n\|_4\le C\sqrt n .               \tag{4}
$$
证明如下。取 $g=\lceil C_0\log(2+n)\rceil$，将去掉中间 $g$ 层后的两段长度 $m,l$ 取得相差至多一。分别记两段的量为 $U,V$。由两次加法缺陷和单步界，$Y_n-U-V$ 的四阶范数至多 $C(1+g)$。对 $E(U+V)^4$ 展开，混合项可换成两边缘矩的乘积，每一项误差至多 $C(1+n)^4 e^{-c g}$。只需对 $U^j,V^{4-j}$ 用最大相关和 $\|Y_k\|_p\le C_p k$ 的粗界。选 $C_0$ 充分大，余下主项除 $E U^4+E V^4$ 外仅有 $6s_m^2s_l^2\le C n^2$。若两边各有 $\|Y_j\|_4\le B\sqrt j$，则
$$
            \|Y_n\|_4
               \le (B^4(m^2+l^2)+C n^2)^{1/4}+C(1+g).
$$
因 $m^2+l^2\le(1/2+o(1))n^2$，可先对所有充分大的 $n$ 闭合归纳，再增大 $B$ 覆盖有限个起始值，得 (4)。

取 $k=\lfloor n^{1/4}\rfloor$，用 $k-1$ 段长 $g$ 的空白将其余层均分为 $k$ 段，长度 $m_j$ 相差至多一。用 (1) 的二阶界及加法缺陷，$Y_n$ 与这 $k$ 个段量之和的二阶差至多 $C k(1+\sqrt g)=o(\sqrt n)$。和的特征函数与相同边缘的独立乘积之差至多 $C k e^{-cg}$，仍由最大相关逐段得到。固定实参数 $t$，每一独立因子为
$$
           1-\frac{t^2 s_{m_j}^2}{2n}
                         +O_t\big((m_j/n)^{3/2}\big).
$$
用 (4) 即可。相乘趋于 $\exp(-t^2\varsigma^2/2)$，得 (1) 余式。

## 正方差时的小区间

记 $\phi_n(t)=E_\nu e^{itY_n}$。若 $\varsigma>0$，有 $t_0,c_0>0,n_0$，使
$$
               |\phi_n(t)|\le
                 \exp\{-c_0\min(nt^2,1)\}
                       \qquad (|t|\le t_0,\ n\ge n_0).
                                                                    \tag{5}
$$
在 $nt^2$ 足够小时，用对称性、(1) 第一式及 (4) 展开到四阶即得。$nt^2$ 在任意避零紧段内时按分布极限有一致的严格上盖，因 $Y_n/\sqrt n$ 的一阶矩有界而相应特征函数等度连续。

说明其余范围如何保持固定严格余量。选 $h<1$，使 $1/4\le nt^2\le1$ 时 $|\phi_n(t)|\le h$ 对充分大的 $n$ 成立。取固定空白长度 $g_0$，将 $n$ 层去掉中间 $g_0$ 层后均分为 $m,l$。按加法缺陷、最大相关和 $|e^{iv}-1|\le|v|$，
$$
              |\phi_n(t)|\le
                  |\phi_m(t)\phi_l(t)|
                    +C e^{-c g_0}+C(1+\sqrt{g_0})|t|.
$$
先选 $g_0$ 大，再选 $t_0$ 小，使两附加项之和小于 $h-h^2$。在 $nt^2>1$ 且 $|t|\le t_0$ 时，两个子段长度都至少 $n/3$，且大到可用上述紧段界。递归至子段参数落入 $[1/4,1]$ 即得 $h$ 上盖。结合前两种范围得 (5)。

最后改取 $k=\lceil C_1\log(2+n)\rceil$ 块，中间 $g=\lceil C_0\log(2+n)\rceil$ 层，仍均分到长度 $m_j\asymp n/k$。记块量和为 $W$。以至少 $1-O(n^{-2})$ 的概率，
$$
                    |Y_n-W|\le C(\log(2+n))^2 .
$$
确实拼接时至多 $2k$ 次缺陷，按[指数尾](joinphase.md#结论)每次可限在 $C\log(2+n)$。每个空白段本身也可以这样限幅。为看后一项，可对任意长度 $g$ 的 $X_g^\pm$ 用负尾 $e^{-u}$，及[两侧和 (3)](rootentropy.md#结论)的上尾，得 $|Y_g|>ag d+u$ 的概率至多 $Ce^{-cu}$。用并集上盖即得。

$W$ 的特征函数与 $\prod_j\phi_{m_j}(t)$ 在每个实 $t$ 上相差至多 $C k e^{-c g}$。由 (5)，对 $|t|\le t_0$，只须选 $C_0,C_1$ 充分大，即有
$$
            |E e^{itW}|\le e^{-c'\min(nt^2,k)}+O(n^{-2}).
$$
令 $L=C_2(\log(2+n))^2$，$C_2$ 足够大。用 $\big(\sin((W-u)/L)/((W-u)/L)\big)^2$ 上盖区间指标的固定倍数，其 Fourier 变换支在 $[-2/L,2/L]$，模至多 $C L$。故区间概率至多
$$
            C L\int_{-2/L}^{2/L}|E e^{itW}|\,dt
                           \le C' L/\sqrt n .
$$
计入前一项的失败概率即证 (2)。
