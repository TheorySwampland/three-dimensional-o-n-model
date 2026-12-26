# 复缩放把刚度的必要大根推进到场强平方根以内

**研究推导，待复核。** 用[三轴条件图及两份势](field.md#只看三轴剩余图上的稀疏记录)。三维最近邻铁磁单位球面，任意固定有限 $N\ge3$，$m_*(\beta)=0$。先在全模型零场无偏移的偶周期图取三个固定坐标的投影长度 $r$，再在给定半径的三轴图加齐次实际场 $hX$。固定 $0<\alpha\le1/2$ 使全模型体磁化 $M(H)\lesssim H^\alpha$，$0<H\le1$，例如可用[磁化幂界](../../../../phase-diagram/work/anisotropy/modulus.md#结论)。各式中先在固定的正场取周期体积极限。

## 结论

写 $V=L^3$，在[稀疏实根](shear.md#观测与带符号的源)中取任意一份势。即 $A_{ij}=\beta(f_j-f_i)$ 于最近邻，反对称且行绝对和有界。按共同概率 $p$ 逐点独立观察 $Y_i$，把指标表记作 $I$，$U_i=I_iY_i/p$，记录为 $\mathcal R=(I,U)$。记 $\lambda_j$ 为
$$
  P_{\mathcal R}(u)=\left\langle
        \exp\big(u(X+\mathrm i W)^\mathsf T A U\big)
                              \,\middle|\,r,\mathcal R\right\rangle
$$
的负倒根，重复计数，$W$ 是第三轴。$\mathbb E$ 包括外层零场半径、条件三轴正场和观察指标。写
$$
        \gamma=\frac{2(1+\alpha)}{3+\alpha},\qquad
                       h^\alpha\le p\le1 .
$$
则在 $\sqrt{p h^{1+\alpha}}\le t\le1$ 有
$$
 \boxed{\quad
    \limsup_{L\to\infty}\frac1V\mathbb E
                \sum_j\log(1+t^2\lambda_j^2)
                   \lesssim (h t/\sqrt p)^\gamma .
 \quad}                                                             \tag{1}
$$

尤其若 $0\le d\le\alpha$，$h^d\le p\le1$，则对任意
$$
      \frac12<b<\left(1-\frac d2\right)\frac{1+\alpha}2
$$
及两份势同时有
$$
 \boxed{\quad
       \limsup_{L\to\infty}\frac1V\mathbb E
            \sum_{|\lambda_j|\le h^{-b}} \lambda_j^2
                          \le C h^{\,\gamma(1-d/2)-(2-\gamma)b}.
 \quad}                                                             \tag{2}
$$
右侧指数严格为正。即使用 $p=h^\alpha$，$b$ 的上限仍是 $1/2+\alpha(1-\alpha)/4$。

## 缩放同号荷

按[实根乘积 (1)](shear.md#从实根到两个角流)，
$$
              2\log|P_{\mathcal R}(\mathrm i t)|
                           =\sum_j\log(1+t^2\lambda_j^2).
$$
固定整张半径表及记录，记 $z=X+\mathrm i W$。在分子将 $z,\bar z$ 变为 $s z,s^{-1}\bar z$，$0<s\le1$。这是在 $X,W$ 平面作共同复旋转，记录不变，边作用不变。对积分的等式可由实转角不变及整解析延拓得到，或先给定全部 $Y$ 用角荷平衡。于是实部中的场强为
$$
                 H=\tfrac h2(s+s^{-1}),
$$
而试验项的实部为 $-s t W^\mathsf T A U$。用模的积分上界，再按原场的记录取平均，得
$$
       \mathbb E[|P_{\mathcal R}(\mathrm i t)|\mid r]
          \le\frac{Z_r(H)}{Z_r(h)}
                 \left\langle\mathbb E_I
                             e^{-s t W^\mathsf T A U}\right\rangle_{r,H}.
                                                                    \tag{3}
$$
右边的指标仍独立于正场自旋，因为它们按给定全部自旋前的同一概率取样。

令 $a=s t$，暂设 $a/p\le1$。给定全部自旋，$c_j=Y_j\sum_i W_i A_{ij}$ 的模一致有界。用 $\log(1+x)\le x$ 和指数二阶余项，
$$
      \mathbb E_I e^{-a W^\mathsf T A U}
        =\prod_j(1-p+p e^{-a c_j/p})
        \le \exp[-a W^\mathsf T A Y+C V a^2/p] .
$$
去掉抽样后，$W^\mathsf T A Y$ 恰是一份 $WY$ 空平面的实角流。固定 $X$ 后用[角流次高斯界 (3)](../../continuity/ordered-current.md#空间谱)，代价至多 $C V a^2$。这一步使用反对称性。直接将 $A U$ 各项取模会留下不同的场强幂。

在 (3) 先按记录用 Jensen。再对半径用 $Z_r(h)\ge Z_r(0)$ 和 Jensen，
$$
     \mathbb E_r\log\frac{Z_r(H)}{Z_r(h)}
           \le \log\mathbb E_r\frac{Z_r(H)}{Z_r(0)}
           = V P_L(H).
$$
最后是**全模型**周期实场压强增量。故 (1) 左侧至多为
$$
                 C[(h/s)^{1+\alpha}+(s t)^2/p].
$$
这里可将体实场的幂界延到任意 $H>0$，因为 $H\ge1$ 时有线性界。取
$$
          s=(p h^{1+\alpha}/t^2)^{1/(3+\alpha)}.
$$
下限条件给 $s\le1$，而 $(s t/p)^{3+\alpha}=(ht)^{1+\alpha}/p^{2+\alpha}\le1$，因为 $p\ge h^\alpha$ 且 $1-\alpha-\alpha^2>0$。这就得到 (1)。取 $t=h^b$，在 $|t\lambda_j|\le1$ 用 $\log(1+x)\ge x/2$ 即得 (2)。

## 剩下的区间

按[三轴条件刚度 (6)](field.md#只看三轴剩余图上的稀疏记录)的证明，接触和抽样的合计误差实际为 $O(h^\alpha/p)$。因此取 $d<\alpha$，例如 $p=h^{\alpha/2}$，并选择上一节的 $b$，得到某个 $\epsilon>0$ 使
$$
       Q_3(h)\le C h^\epsilon+
          \limsup_{L\to\infty}\frac1V\mathbb E
              \sum_{\ell=1}^2\sum_{h^{-b}<|\lambda_j^\ell|\le C/(hp)}
                                         (\lambda_j^\ell)^2 .
$$
余下零点的绝对值在 $[c h p,h^b)$ 中。它们的平均数目除以体积至多 $C(h^{1+b}/\sqrt p)^\gamma$，由 (1) 直接得到。若这部分平方和每体积按某个正幂下降，则[化学势](field.md#比较)也有正幂增益。这里未能去掉这个余项。仅用 (1) 对更大根分壳，在允许的 $b$ 上端之后给出的指数将变号。
