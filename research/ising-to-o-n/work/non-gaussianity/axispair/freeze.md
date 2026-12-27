# 反向斜率强迫横向振幅分辨两种实场

**研究推导，待复核。** 有限零场铁磁球面图，$N\ge2$，允许各点确定半径，均含在实色自旋内。取实轴 $X$，取非负活动窗 $y$、终窗 $f$，令 $r=\langle X_y X_f\rangle>0$，$M=X_f$。用下标 $t$ 表示按 $e^{tM}$ 改权归一。令
$$
       P(t)=\langle e^{tM}\rangle,\quad
       Q(t)=\frac{\langle X_y e^{tM}\rangle}{r t},\qquad
       m(t)=\langle X_y\rangle_t=r t\, Q(t)/P(t).
$$
$s,T$ 在本页为实场强本身，$0<s\le T$。取 $1\le k\le\min(N,4)$，留出含 $X$ 的任意 $k$ 维块，记 $U$ 为另外 $N-k$ 根轴上的全部坐标。每点可由 $U$ 得到所留块的长度
$$
                 \lambda_i=\sqrt{|s_i|^2-|U_i|^2},
$$
其中 $|s_i|$ 是该图预定的实际自旋长度。

## 两份相对密度

记 $\rho_t$ 为 $t$ 场下 $U$ 的边缘。给定 $U$ 后，用 $P_\lambda(t)$、$m_\lambda(t)$ 表示所留 $k$ 维球面图的相应量。若 $k=1$，它是铁磁符号图。置
$$
       Z_s=\frac{m_\lambda(s)}{m(s)},\qquad
       H_{T,s}=\frac{P_\lambda(T)/P_\lambda(s)}{P(T)/P(s)},\qquad
                         d\mu_s=Z_s\,d\rho_s .
$$
则 $H_{T,s}=d\rho_T/d\rho_s$，$\rho_s Z_s=\rho_s H_{T,s}=1$。有
$$
 \boxed{\quad
      \rho_s(Z_s H_{T,s})\le\frac{m(T)}{m(s)},\qquad
      \int\sqrt{d\mu_s\,d\rho_T}
                           \le\sqrt{\frac{m(T)}{m(s)}} .
        \quad}                                                       \tag{1}
$$
只观测 $\lambda$ 时，亲和度完全相同，因为两个密度均只依赖 $\lambda$。并且
$$
  \boxed{\qquad
   \mathcal H(\mu_s\mid\rho_T)-\mathcal H(\mu_s\mid\rho_s)
                         \ge\log\frac{m(s)}{m(T)} .
    \qquad}                                                         \tag{2}
$$
这里 $\mathcal H$ 为相对熵。在 $k=1,2$ 时 $Z_s,H_{T,s}$ 对每个 $\lambda_i$ 均不减。

给定 $U$ 后，$m_\lambda(T)\ge m_\lambda(s)\ge0$。$k=1,2$ 用 Griffiths 或圆周 Ginibre，$k=3,4$ 用[两块上的同轴比较 (3)](../spur/lock.md#第一枚根不能单独消失)。故
$$
                  \rho_s(Z_s H_{T,s})=\rho_T Z_s
                       \le \rho_T m_\lambda(T)/m(s)=m(T)/m(s).
$$
用 Cauchy 即得 (1) 第二式。对 $-\mu_s\log H_{T,s}$ 用 Jensen 得 (2)。$k=1,2$ 时，增大 $\lambda_i$ 同时增大所有相关键、场和显式端点因子。把场视作通向共同固定点的非负键，用相同的单调性给出 $m_\lambda(s)$ 的结论。对 $\log(P_\lambda(T)/P_\lambda(s))$，积分 $\langle M\rangle_{\lambda,t}$ 即可。

## 末图的读法

实际上 $\mu_s$ 可在普通桥的末图上读取。先抽零场 $y\to f$ 桥，按 $r$ 归一。给整条桥及末图星号后，按未归一权 $e^{s M_*}$ 取末图自旋，最后在桥和末图自旋的联合测度上除以 $Q(s)$。所得全部 $U_*$ 的边缘恰为 $\mu_s$。

确实对于任意有界检验 $\varphi$，
$$
       \mu_s\varphi
         =\frac{\langle X_y e^{sM}\varphi(U)\rangle}{r s Q(s)}
         =\frac{\mathbb E_{yf}\langle e^{s M_*}\varphi(U_*)\rangle_*}{Q(s)} .
                                                                    \tag{3}
$$
第二式对多项式检验用[同号活动腿的拼接](../amplitude/transverse.md#精确的后验与两条解析界)的实轴版本。$X_y$ 只能接一枚场腿，$U$ 中的颜色与它正交。将该路删去，余下的标记均按末图计算。再用紧支矩唯一性。若在 $\mu_s$ 下读 $\lambda_i$，仍用当前图的 $|s_i|$ 减掉末图所观测的平方长度，不能改为末图中所留的 $k$ 维块的长度。

## 孤立首根的必要条件

若沿一列图有
$$
        P(t)\longrightarrow e^{G t^2/2}(1+a t^2/2),\qquad
        Q(t)\longrightarrow e^{G t^2/2},\qquad
                         G>0,\quad a>0 ,
$$
则
$$
     \limsup_{\rm 图列}\rho_s(Z_s H_{T,s})
           \le \frac{T(1+a s^2/2)}{s(1+a T^2/2)} .
                                                                    \tag{4}
$$
先取图列极限，再令 $T\to\infty$。以场 $s$ 为基准，两份均值一的密度之积的期望趋于零，且
$$
    \mu_s\{H_{T,s}>T^{-1/2}\}
                +\rho_T\{H_{T,s}\le T^{-1/2}\}\lesssim_{a,s}T^{-1/2}
$$
按图列上极限理解。第一项用 (4)，第二项直接用换权。因此读实际振幅上的一次条件压强差就能分辨这两份律。若 $N=5$，可留 $k=4$，只需在每个点看一根预先指定横轴的绝对值。任意 $N\ge5$ 还可留 $k=1$，用单轴符号配分计算递增检验。这里仍需给出全图的逐点资料，未把它限在磁窗附近。

若能对某个允许的 $k$ 和一列 $T\to\infty$ 给出两份律的统一正亲和度，或给出 (2) 左端的一致上界，就能排除这份首根。在 $k=1,2$ 时，只需对这两项特定的递增函数有乘积期望的正下限。尚未从高分量全图的振幅律得到这些下界。
