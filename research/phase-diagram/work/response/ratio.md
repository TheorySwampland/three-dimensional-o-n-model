# 零场盒和、真实场与面积项的比值

**研究推导，待复核。** 固定 $N\ge2$，三维最近邻，取零场周期极限 $\pi$，假定 $m_*=0$。写 $G(x)=\pi(s_0\cdot s_x)$，
$X_L=\sum_{x\in Q_L}G(x)$，并用[条带估计](stripe.md)的实场体增压 $P$、表面压强 $\Sigma$ 和[化学势](../rootwave/upper.md) $g$。在每个整数 $L\ge1$ 取
$$
     h_L=(L^3 X_L)^{-1/2},\qquad
     A_L=L^3 P(h_L),\qquad S_L=L^2\Sigma(h_L),\qquad
                          a_L=L^3g(1/L).
$$
这里的场尺度由严格零场决定，不需要对场强作隐式选择。

## 三个同尺度量

有
$$
 \boxed{\qquad
       1\lesssim A_L\asymp \chi(h_L)/X_L,\qquad
       A_L^{3/2}\lesssim 1+ S_L\lesssim 1+a_L ,
       \quad \chi(h)=M(h)/h .
      \qquad}                                                        \tag{1}
$$
还可以用一个任意给定的固定倍数 $K\ge1$ 检验。令 $B$ 是边长 $4K L$ 的立方盒，$U=\sum_{i\in B}s_i^1$ 表示单轴和，$K$ 为整数。记 $\sigma^2=\pi U^2$，
$\Delta_B=1-\pi U^4/(3\sigma^4)$。若 $X_{KL}\ge C A_L X_L$，$C$ 充分大且与 $K$ 无关，则
$$
                 \boxed{\qquad \Delta_B\gtrsim
                                     \frac1{K^3 A_L} .\qquad}        \tag{2}
$$
所以在全部固定倍数的盒和四点均趋于 Wick 时，若该列上还有
$\sup_{K\ge1}\liminf_L X_{KL}/X_L=\infty$，则 $A_L,S_L,a_L$ 均趋无穷。这里允许首个极限为子列，所有 $K$ 采用同一子列。

先说明一处用到实际空间维数的估计。对 $l\ge L$，由[盒间最大相关](criterion.md#长键的符号)，在无磁化平移不变态中
$$
                    X_l\le C(l/L)^2X_L .
$$
将边长 $4l$ 的盒分成 $L$ 尺度块，各块方差至多 $C L^3 X_L$，对任何一块与其余块的最大相关系数和至多 $C(l/L)^2$。整个方差至少为 $c l^3 X_l$，得到此式。

用[实窗棋盘](../neutrality/divide.md#盒内变更强度)有
$$
           P(h)\ge |B|^{-1}\log\pi e^{hU}
               \ge |B|^{-1}\log(1+h^2\sigma^2/2).
$$
取 $K=1$，由 $c_N (KL)^3 X_{KL}\le\sigma^2\le C_N (KL)^3 X_{KL}$ 得 $A_L\gtrsim1$。又 $P\le hM\le2P$，得到第一段。取 $l=\lceil C_0 \Sigma(h_L/2)/(h_L M(h_L))\rceil$，由[面积误差 (3)](stripe.md#结论)有
$$
        A_L\lesssim \frac{X_l}{X_L}
               \lesssim 1+(l/L)^2\lesssim 1+(S_L/A_L)^2 .
$$
故 $A_L^{3/2}\lesssim 1+S_L$。在[对偶上界 (1)](../rootwave/upper.md#有限盒和体极限)中取 $\mu=1/L$，得到 $S_L\le32A_L+9a_L$，吸收 $S_L^{2/3}$ 即证 (1)。

由[实窗零点乘积](../../../ising-to-o-n/work/longitudinal-zero/angle.md#相差至多四十五度时的压强)及 Jensen，
$$
       \log\pi e^{h_L U}\ge
            \frac1{\Delta_B}
                 \log(1+\Delta_B h_L^2\sigma^2/2).
$$
具体地，若 $(t_j)$ 是窗内的正虚根模长，取 $w_j=2/(\sigma^2 t_j^2)$，则 $\sum w_j=1,\sum w_j^2=\Delta_B$。将 $\log(1+cx)/x$ 按权 $w_j$ 在 $x=w_j$ 处求和，用该函数的凸性即可。上式左边至多 $64K^3 A_L$。当 $X_{KL}/X_L$ 是 $A_L$ 的充分大倍数时，$h_L^2\sigma^2$ 至少为 $256 K^3 A_L$，于是 $\log(1+x)/x\le1/2$，$x=\Delta_B h_L^2\sigma^2/2$。右侧对 $\sigma^2$ 不减，先用 $256 K^3 A_L$ 代替 $h_L^2\sigma^2$ 即得 (2)。

## 所有尺度的四点都按高斯分解时

假定沿全部二进边长都有 $\Delta_B\to0$，且 $\beta\in\mathcal D_N$。记
$$
       p_-=\liminf_{j\to\infty}\frac{\log_2 X_{2^j}}{j},
       \qquad
       p_+=\limsup_{j\to\infty}\frac{\log_2 X_{2^j}}{j}.
$$
有 $1\le p_-\le p_+\le2$，由[发散点的轴值下界](../../../ising-to-o-n/work/periodic-threshold/chord.md)及上述盒间比较。则对每个固定 $D>0$，
$$
 \boxed{\quad
   \liminf_{n\to\infty}\frac1n\#
       \{j\le n:\ j\ge1,\ \min(A_{2^j},S_{2^j},a_{2^j})>D\}
                       \ \ge\ p_-/2 .
       \quad}                                                       \tag{3}
$$
把下极限和 $p_-$ 一同换成上极限和 $p_+$ 也成立。特别地，由[全分量的盒和上指数](../../../ising-to-o-n/work/non-gaussianity/returnpath/power.md)，在 $\beta_*$、$N\ge3$ 时上密度下界严格大于一半。

由 (1)，只须证 $A_{2^j}>D'$ 的指标有相应密度。固定任意正整数 $k$，在所有充分大的 $j$ 上，
$$
      A_{2^j}\le D'\quad\Longrightarrow\quad
                  X_{2^{j+k}}\le C D' X_{2^j}.
$$
否则 (2) 在 $K=2^k$ 给固定正的四点亏损。现在从一个充分大的指标起，遇 $A\le D'$ 就一次走 $k$ 步，否则连续走到下一次 $A\le D'$ 或终点为止。前一种区间对盒和二进对数的增长至多贡献 $\log_2(CD')$，相邻两段之间若有 $b$ 步，至多贡献 $2b+O(1)$。尾部不足 $k$ 步用 $O(k)$ 即可。故
$$
        \log_2 X_{2^n}
             \le 2\#\{1\le j\le n:A_{2^j}>D'\}
                       +O_{D'}(n/k)+O_{k,D'}(1).
$$
先令 $n\to\infty$ 再令 $k\to\infty$。这给出 (3)，也给上密度的版本。

因而若 $a_L$ 有统一上界，四点不可能沿全部尺度服从高斯分解。更弱地，只要 $a_{2^j}$ 在一组下密度严格大于 $1-p_+/2$ 的尺度上有共同上界，同一结论即成立。这里 $a_L$ 的有界性是额外条件，不能从[三次对数下界](../neutrality/tile.md)得到。
