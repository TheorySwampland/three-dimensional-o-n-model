# 原图上一份条件 Ising 二点表给出的静态检验

**研究推导，待复核。** 在[一次截断](window.md)的每份足够大周期图上，给定所有点的一个实横色的绝对值 $a_i=|Y_i|$。给定 $a$，$Y$ 的符号是零场铁磁 Ising，边强度 $J_{ij}a_i a_j/2$。其余 $N-1$ 轴是独立于这些符号的球面图，平方半径为 $1-a_i^2/2$。写
$$
   S_{ij}=\mathbb E[Y_iY_j\mid a],\qquad
   r_i^a=\mathbb E[X_iX_f\mid a],\qquad
   I_i^a=\mathbb E[X_iX_f Z_i Z_f\mid a],\qquad
                   w_i=(r_i^a)^2/I_i^a .
$$
这里 $Z$ 是另一真实轴。只须给定这**一个**绝对值表。各点 $I_i^a>0$ 几乎处处，且 $w_i\ge1$，由[一访矩阵 (1)](../../traceaxis/active.md#一访的矩阵)适用于剩余球面图。三分量时该图恰是圆周图。下式的期望不含观测及外场。

## 结论

取 $n=n_D,\ q=b/g$。令
$$
       \mathcal L_D=\frac1{n^2}\sum_{i,j\in D}
           \mathbb E\left[
                 w_i\left(\frac{S_{ij}}g\right)^2
                     \log_+\!\left(\frac{w_i S_{ij}}g\right)\right].
$$
有
$$
                 \boxed{\quad q^2\le C\delta(1+\mathcal L_D).\quad}  \tag{1}
$$
$C$ 与格距和热力学体积无关。条件量须在有限图定义，取极限时可对 $\mathcal L_D$ 用热力学下极限。特别地，若 $q$ 在一列可积纪录上有正下界，则 W 强迫这份原图上的条件二点对数矩发散。在 $q$ 较小时也有量化的下界，但它可能没有内容。

例如 $1<p<3/\rho-1$ 时，右侧可用
$$
         C_p\delta\left(1+
                  \frac1{n^2}\sum_{ij}
                    \mathbb E[w_i^p(S_{ij}/g)^{p+1}]\right).
$$
因而 $q$ 有正下界时，以下静态输入就足够得到矛盾。对某个上述 $p$，$w_i^p S_{ij}^{p+1}$ 的均值至多是 $C G_{ij}^{p+1}$。近对角在此条件下由 $(p+1)\rho<3$ 自动可积。这里不假设该输入成立。

## 由零场二点比较全部残留剂量

仍用[一次横向预测](window.md#结论)的 $B_D(t)$。给定 $a$ 后的报告均值记为 $m_i(t)=\mathbb E[Y_i\mid a,O(t)]$。在分子和分母中先多给出 $a$，再对平方除以正数用 Jensen，得
$$
             B_D(t)\le \frac1n\mathbb E\sum_i w_i m_i(t)^2 .
                                                                    \tag{2}
$$
确实 $R_i,I_i$ 给定 $a$ 后的均值是 $r_i^a,I_i^a$，且它们在给定 $a$ 后与所读一色的全部符号独立。这里 $a$ 在整图上给出，$O$ 只在 $D$ 中读。

给定 $a$ 以后记 $C_{ij}(s)$ 为报告后的 $Y$ 协方差，$M_{ij}(s)=\mathbb E[C_{ij}(s)\mid a]$。报告中的平方补偿现在是常数，因此后验只在符号图上增加任意实场。由 FKG 以及 [Ding、Song、Sun 推论 1.3](https://arxiv.org/pdf/2107.09243#page=2)，有逐项 $0\le C_{ij}(s)\le S_{ij}$。又在 $D$ 上
$$
                    M(s)\preceq s^{-1}I,\qquad
                       \sum_{ij} M_{ij}(s)\le n/s .
$$
首式因任何线性量都可用同样权重的 $O(s)/s$ 估计，次式取常数权。创新鞅等距给
$$
        \mathbb E[m_i(t)^2\mid a]
           =\int_0^t\sum_j\mathbb E[C_{ij}(s)^2\mid a]\,ds
           \le\int_0^t\sum_j S_{ij} M_{ij}(s)\,ds.
$$
这里用到了条件符号的零场均值为零。

取 $t_*=c/X$，其中 $c$ 为[一次截断 (1)](window.md#结论)中允许的正数。由 Tonelli，
$$
   \int_{t_*}^\infty B_D(t)\,\frac{dt}{t^2}
     \le \frac1n\int_0^\infty\mathbb E\sum_{ij}
              w_i S_{ij} M_{ij}(s)\,\frac{ds}{s\vee t_*}.
                                                                    \tag{3}
$$
在 $s\le t_*$ 上用 $M_{ij}\le S_{ij}$。因 $w_i\ge1$，满足 $w_i S_{ij}\le {\rm e} g$ 的项，每项 $w_i S_{ij}^2\le {\rm e}^2g^2$，其余由 $\mathcal L_D$ 支付。此段至多 $C n g^2(1+\mathcal L_D)$。

在 $s\ge t_*$ 上，先取 $w_iS_{ij}\le g\sqrt{s/t_*}$ 的项。用全部 $M_{ij}$ 的和上界，费用至多
$$
            g\int_{t_*}^\infty\sqrt{s/t_*}\,\frac{ds}{s^2}
                   =2g/t_*\lesssim n g^2 .
$$
对于余项仍用 $M_{ij}\le S_{ij}$，每个位置对可出现的 $ds/s$ 长度至多 $2\log_+(w_i S_{ij}/g)$。因此 (3) 至多 $C n g^2(1+\mathcal L_D)$。由 $b X\lesssim n g^2$，代回一次截断即证 (1)。最后这一步的 $b\lesssim g$ 也可直接由[同平面积和式](../../discovery/charge.md)取两枚二荷得到。

此法只在已经固定的一份符号图上使用外场截断协方差比较。它不要求三色模型或条件圆周图有同样的场比较。
