# 仅按振幅三次矩减速，几乎每一列仍须急增

**研究推导，待复核。** 继续[零场短报告](mode.md)的假设和规范。以 $\kappa_{ijk}(s)$ 表示 $q_i,q_j,q_k$ 在时刻 $s$ 的后验三阶累积量。以下报告的速率不使用磁读数，不使用两块的条件角函数。它还使整张后验协方差表接近先验。结论却是对典型的 $k$，相距宏观距离的 $(i,j)$ 对所贡献的三次矩平方和已须远大于起始尺度。

## 每一列的试验

记 $b=b_R$，固定 $\epsilon>0$。定义
$$
 \begin{aligned}
    Z_k(s)&=\frac1{n^2 b^6}
         \sum_{\substack{i,j\in I\\|i-j|\ge\epsilon R}}
                              \kappa_{ijk}(s)^2,\qquad
    v_k=(Cw)_k+w/r,\\
    \theta_k&=(1+Z_k/K)^{-1},\qquad
    \lambda_k=\frac{w}{v_k}\theta_k,\qquad K=D/T^2.
 \end{aligned}                                                       \tag{1}
$$
取 $D/T\to0$ 和 $T\to0$，$D>0$ 由[确定剂量下界](../symmetric/projection.md#确定轮廓下的横向平方和)或[无对数亏损](square.md)保证。$\sigma$ 仍是独立均匀的 $[0,T]$ 中时刻。对任意 $a>0$，
$$
 \boxed{\begin{aligned}
      \mathbb E V_0(\sigma)
       &\le C\big(\sqrt{D/T}+T+(\epsilon+1/R)^{3-2\rho}\big),\\
      \mathbb E\,\frac{|\{k:Z_k(\sigma)\le a/T\}|}{n}
       &\le C\big((\mathbb E V_0(\sigma))^{1/2}
                              +\sqrt{a+D/T}\big)+o(1).
 \end{aligned}}                                                       \tag{2}
$$
常数不依赖 $\epsilon,a$。故任给容许例外比例和失败概率，可先固定充分小的 $\epsilon,a>0$，使以至少指定的概率，除了该比例的格点外都满足
$$
          \sum_{|i-j|\ge\epsilon R}\kappa_{ijk}(\sigma)^2
                                  \ \ge\ a n^2 b^6/T .
$$
还可用 $\epsilon\downarrow0$ 的充分慢对角列，使 $\mathbb E V_0(\sigma)\to0$。在 $N=4$ 原图所有列为零。$N=3$ 时对 $1<\rho<7/6$ 的快纪录，[根闭迹初始估计](origin.md)给 $\sup_k Z_k(0)\lesssim_\epsilon1$。使用慢对角列时可同时保证 $\sup_k T Z_k(0)\to0$。

## 证明

由[创新公式](../symmetric/adaptive.md#振幅和旋转)，
$$
      d C_{ij}=\sum_k\sqrt{\lambda_k}\kappa_{ijk}\,dW_k
                         -\sum_k C_{ik}\lambda_k C_{jk}\,ds.
                                                                    \tag{3}
$$
漂移项对全部 $i,j$ 按 $w^2$ 求和，绝对值的期望至多一，因 $\sum\lambda_k(Cw)_k^2\le\operatorname{Var}_s H$。对远对的鞅部分用 Itô 等距及 Cauchy。注意 $\lambda_k\le r\theta_k\lesssim\theta_k/(n b^2)$，所以
$$
 \begin{aligned}
   \mathbb E V_\epsilon(\sigma)
    &\le T+n w^2
     \left(\int_0^T\mathbb E
       \sum_k\lambda_k n^2 b^6 Z_k\,ds\right)^{1/2}\\
    &\le T+C\sqrt{KT}.
 \end{aligned}
$$
删掉的近对均值由[原图尾界](mode.md#协方差的空间变化)控制。这就得到 (2) 的第一行。

按[逆向估计 (6)](mode.md#协方差的空间变化)，有
$$
  \mathbb E\sum_k w \big(h_k-\min(c_k^F,c_k^G)(\sigma)\big)_+
                   \le C(\mathbb E V_0(\sigma))^{1/2}+o(1) .
$$
令 $B=\{k:Z_k(\sigma)\le a/T\}$。因为 $\mathbb E\sum w v_k\le2$，在 $B$ 上有
$$
 \begin{aligned}
  \mathbb E\sum_{k\in B} w\min(c_k^F,c_k^G)(\sigma)
    &\le\left(\mathbb E\sum_{k\in B} w v_k/\theta_k\right)^{1/2}
                                              \sqrt{D/T}\\
    &\le \sqrt{2(D/T+a)}.
 \end{aligned}
$$
其中再次用 $\int_0^T\mathbb E\sum\lambda_k c_k^F c_k^G\,ds\le D$。最后 $w h_k\ge c/n$ 即得 (2) 的第二行。

相同结论还允许把 $v_k$ 换成任意更大的可预测量，只要 $\mathbb E\sum w v_k$ 有统一上界。特别可加入下一页[三次方的费用](incident.md)。这个改动适合在同一实验里限制每个创新方向。以上结论针对所设计的报告律，不能把其中的典型 $k$ 直接移到固定精度报告。
