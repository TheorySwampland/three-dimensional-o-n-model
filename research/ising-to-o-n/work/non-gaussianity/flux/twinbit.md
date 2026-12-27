# 每点至多三枚稀疏的分块标签

**研究推导，待复核。** 用[零场的远对](twintail.md)的三维 $N=3,4$、$\rho=1+\eta$、$0<\eta\le1/100$，取两份独立零场样本。这里将确定精度的高斯读数换成稀疏的实际分块标签。比较的是条件均值的 $p$ 次矩，对任意联合先验及任意额外信息都可逐坐标替换。

## 标签及结论

令 $p=1+\epsilon$，$0<\epsilon\le1/4$。每点独立取
$$
          K_i=\min(3,\operatorname{Pois}(c_p\tau/Y)).
$$
$K$ 独立于样本。给定两个样本及 $K$，在 $i$ 处独立抛 $K_i$ 枚标签，各点也独立，每枚为一的概率为
$$
      A_i=\frac{|s_{i,A}|^2+|s'_{i,A}|^2}{2}
                      =\frac dN+\frac{U_i}{\sqrt2}.
$$
这里 $A$ 是第一块，维数 $d=N-2$。即每次任选一份样本，按其两块的平方振幅抽一块，只公布抽中的块，不公布样本编号。令 $\mathcal L$ 含 $K$ 和这些标签，置
$$
        Q^{\mathcal L}_{jk}
          =\frac{x_{jk}^{2\rho}}{b^2}\,
                       \mathbb E[V_j V_k\mid\mathcal L]\ge0 .
$$
若 $D/\tau\to0,\ \tau\to0$，则取充分大的常数 $c_p$，在[零场远对 (1)](twintail.md#原图上的正测度)给出的同一对 $t,r$ 上，
$$
  \boxed{\qquad
     \mathcal M_{t,r}\big((Q^{\mathcal L}_{jk})^p\big)
        \gtrsim_{\eta,p} \tau^{-1/2}
                       t^{6\eta-(1-54\eta)\epsilon}-o(1).
        \qquad}                                                     \tag{1}
$$
特别 $\epsilon\ge6\eta/(1-54\eta)$ 时右边发散。$K$ 为零处不作任何读取。预期总标签数至多 $C_p\tau/b^2$，允许位置相邻或距离点对很近。本页未证 (1) 左边的一致上界。

## 一个坐标

暂取任意联合先验，$U$ 是有界标量，$A=d/N+U/\sqrt2\in[0,1]$。$X\ge0$ 为任意 $L^p$ 读数。给定先验样本后独立抽取
$$
        H=\sqrt s\,U+Z,\qquad Z\sim N(0,1),
$$
以及均值 $A$ 的独立二值标签 $L_1,L_2,\ldots$。另有独立的 $M\sim\operatorname{Pois}(a_p s)$。取 $a_p$ 足够大，$s>0$ 足够小，则
$$
       \mathbb E\big(\mathbb E[X\mid H]\big)^p
          \le \mathbb E\big(\mathbb E[X\mid M,L_1,\ldots,L_M]\big)^p .
                                                                    \tag{2}
$$
常数与先验无关。

证明时可令 $\mathbb E X=1$。记 $\Phi_p(x)=x^p-1-p(x-1)$，$x\ge0$。比较零、一和无穷处的比值，
$$
          c'_p\frac{(x-1)^2}{1+x}\le\Phi_p(x)
                                  \le C'_p(x-1)^2 .
$$
在 $H$ 中减去 $\sqrt s\,\mathbb E U$，记 $W=U-\mathbb E U$。相对标准正态 $\phi$ 的密度为
$h(y)=\mathbb E e^{\sqrt s W y-s W^2/2}\ge e^{-Cs}$，由 Jensen。于是
$$
 \begin{aligned}
   \mathbb E\Phi_p(\mathbb E[X\mid H])
      &\le C'_p e^{Cs}\int
          \left(\mathbb E[(X-1)e^{\sqrt s W y-sW^2/2}]\right)^2 d\phi(y)\\
      &= C'_p e^{Cs}\sum_{k\ge1}\frac{s^k}{k!}
                            |\mathbb E[(X-1)W^k]|^2 .
 \end{aligned}
$$
等号将平方写成两份独立样本，正态积分给 $\exp(sW W')$，再展开。给定 $k$ 枚标签，令 $X_k=\mathbb E[X\mid L_1,\ldots,L_k]$。以 $\bar A=\mathbb E A$，
$$
    \mathbb E[(X-1)W^k]
        =2^{k/2}\mathbb E\left[(X_k-1)
                                \prod_{m=1}^k(L_m-\bar A)\right].
$$
各因子模至多一，故其绝对值平方至多
$2^k(\mathbb E|X_k-1|)^2\le C_p 2^k\mathbb E\Phi_p(X_k)$，用一次 Cauchy。于是只须
$C_p e^{Cs}(2s)^k/k!\le e^{-a_p s}(a_p s)^k/k!$
对全部 $k\ge1$ 成立。先取足够大的 $a_p$ 再取足够小的 $s$ 即可。两侧均值相同，消去切线得到 (2)。这份证明也允许先给定任意额外信息，只要当次新噪声和标签依条件独立地抽取。

## 全部坐标及截断

取 $s=2\tau/Y$，$c_p=2a_p$。先不截断，所得标签记为 $\mathcal L_\infty$。对于每个点对应用 (2)，$X=Q^*_{jk}$。每次把其余位置已经选定的高斯或标签读数作为额外信息，故逐点替换得
$$
        \mathbb E(Q^H_{jk})^p\le
            \mathbb E\big(\mathbb E[Q^*_{jk}\mid\mathcal L_\infty]\big)^p .
$$
这里不能把带符号的 $V_j V_k$ 直接当作 $X$。可用零场正密度 $Q^*$，因为全部读数都只依赖 $U$。

每点 Poisson 计数即使公布完整数值，只保留前三枚标签时的条件均值仍等于 $Q^{\mathcal L}_{jk}$。所以损失只来自有点的计数达到四。此事件独立于原图，概率至多 $C_p n(\tau/Y)^4$。按条件 Jensen 及 $0\le Q^*\lesssim b^{-2}$、$\mathbb E Q^*\lesssim1$，损失至多
$$
   C_p n(\tau/Y)^4 b^{-2\epsilon}
       \lesssim_{p,\eta} R^{-1+8\eta+2\rho\epsilon}=o(1).
$$
这里用纪录下 $b\gtrsim R^{-\rho}$。代入[确定精度的下界 (2)](twintail.md#证明)即得 (1)。若只保留一枚，同一论证中的坏位置期望数为 $O(n\tau^2/Y^2)$，在所用纪录范围尚不能忽略。
