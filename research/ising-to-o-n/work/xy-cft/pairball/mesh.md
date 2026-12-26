# 螺旋度的多种采样步长

**条件推导，待复核。** 采用[螺旋度估计](helicity.md)的条件和记号。这里将该文 (1) 提高为
$$
        \sum_{R(M,N)}|u_{h,k}|^2
          \le C\,\frac{N}{M}\frac{M_X}{\Gamma(2a)\Gamma(2b)}
                             \qquad(M\ge N\ge1),                    \tag{1}
$$
另有反向权序的同一结论。先给一个固定动量上的更强形式，保留静止系中 $s=0,\pm1,\pm2$ 之间的抵消。

## 低次多项式的中心微分

取[权重 (5)](helicity.md#在静止系计算权重)及任一复多项式 $p$，
$$
             \deg p\le 4N,\qquad j\ge J_0 N,\qquad
                      0\le\alpha=d-1-j\le2N .
$$
$J_0$ 为充分大的绝对常数。则对任一固定非负整数 $a$，
$$
     \boxed{\quad
         w_0\max_{|s|\le 2}|p^{(a)}(s)|^2
               \le C_a(N/j)^{2a+1}
                            \sum_{s=-j}^j w_s |p(s)|^2 .
           \quad}                                                   \tag{2}
$$
左边允许实的 $s$。$\alpha=0$ 时 $w_0=0$。令 $\alpha>0$，则在 $|s|\le j/2$ 的整数上，
$$
       w_s/w_0\ge \exp(-C N s^2/j^2).
$$
事实上权重正比于
$\Gamma(j+s+\alpha)\Gamma(j-s+\alpha)/(\Gamma(j+s+1)\Gamma(j-s+1))$。
由对称性只需看 $s>0$，相邻比为
$$
       \frac{w_s}{w_{s-1}}
                       =1-\frac{(\alpha-1)(2s-1)}
                                 {(j+s)(j-s+\alpha)} .
$$
取对数求和即得下界。对 $|s|\le2$，同一公式还给 $w_s\le C w_0$。

取整数 $K=\lceil16N\rceil$，令 $R=\lfloor c j/K\rfloor$，$c>0$ 充分小，随后 $J_0$ 充分大使 $R\ge32$。同时使用整数步长 $R\le r\le 2R$，每种步长的采样点为 $rn,\ 1\le|n|\le K$。它们都在 $[-j/2,j/2]$，且
$$
                      w_{rn}\ge w_0 e^{-n^2/(4K)} .                \tag{3}
$$

取一个奇整数 $K/8\le l\le K/4$，用多项式
$$
                   g(z)=
        \left(\frac{\sin(l\arcsin(z/K))}{l z/K}\right)^2 .
$$
其次数为 $2(l-1)$，因为 $l$ 为奇数，正弦展开中的余弦都是偶次幂。$g(0)=1$，且当 $|z|\le1/2$ 时 $|g(z)|\ge c_0>0$，由 $\arcsin$ 在零附近的级数得出。在非零采样整数 $n$ 上，$|g(n)|\le C/n^2$。

对 $g(z)p(rz)$ 用节点 $\pm1,\ldots,\pm K$ 作 Lagrange 插值。总次数小于 $2K$，故插值精确。节点 $n$ 的基多项式为
$$
      \prod_{m=1}^K(1-z^2/m^2)\;
         \frac{n}{n-z}(-1)^{n+1}
                        \frac{\binom{2K}{K+n}}{\binom{2K}K} .
$$
在 $|z|\le1/2$ 上，前两个因子有统一上界，二项比至多 $e^{-n^2/(2K)}$，可逐项用
$(K-j'+1)/(K+j')\le \exp(-(2j'-1)/(2K))$。由 Cauchy 不等式和 (3) 得
$$
      w_0\max_{|s|\le r/2}|p(s)|^2
            \le C\sum_{1\le |n|\le K} n^{-2} w_{rn}|p(rn)|^2.
$$
这里左边是复圆盘。对步长求和，同一非零整数 $s'$ 作为 $rn$ 出现时所用 $n$ 两两不同，故累计权不超过 $\sum_{n\ne0} n^{-2}$。左边除去步长数目后仍控制半径 $R/2$ 上的最大值平方，代价 $C/R$。用 Cauchy 导数界及 $R\asymp j/N$ 即得 (2)。

## 用到真实应力

在[平面初级来源 (2)](helicity.md#一个平面初级可能来自哪里)的每一组三维初级上有 $d-j\le2k\le2N$，因而可直接应用 (2)。取 $a=0$ 即可将[原来的中心五个螺旋度](helicity.md#中间五个螺旋度)的系数改为 $C N/j$，其余证明不动，得到 (1)。当 $M$ 仅为 $N$ 的固定倍数时用[平面 Gram 界 (6)](plane.md#带迹端的费用)。

特别地，若同一静止系内要控制的是 (6) 去掉相位和平方根权以后 $s=2,-2$ 的差，用 (2) 的 $a=1$ 得
$$
          w_2|p(2)-p(-2)|^2
                \le C (N/j)^3 \sum_{s=-j}^j w_s |p(s)|^2.          \tag{4}
$$
必须让所测极化与高频端使用同一基点，才可以去掉上述相位。
