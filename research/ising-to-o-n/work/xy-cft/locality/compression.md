# 有隙整层预测所需的线性方向数

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$，假设[标准柱曲率](../../os/vector/twist.md)一致有界。令
$\alpha=1-2\epsilon<1$ 取自[两尺度比](../smoothing/scale.md)。任意 $0<\eta<1-\alpha$，存在 $c_\eta>0$ 使下列结论成立。

以 $X$ 为时间零整层，$Y$ 为时间一整层。取任意实读数 $|F|\le1$，支在时间负侧距 $X$ 至少 $cL$、直径 $C L$ 的盒中，记
$$
        R(X)=E[F\mid X],\qquad Z=uX+vY,\qquad
                          u,v\ge0,\quad c\le u+v\le C .
$$
取任意确定实矩阵 $A$，只用直径 $C L$ 的面片，行正交归一，允许同时读两种颜色。设有任意可测 $g$ 使
$$
     k=\operatorname{rank} A\le c_\eta\frac{\log L}{\log\log L},
     \qquad
     e=E|R(X)-g(AZ+N_k)|^2\le C L^{-\alpha-\eta},                  \tag{1}
$$
其中 $N_k$ 为独立标准高斯。则
$$
                      \operatorname{Var} R\le C_\eta L^{-\eta/8}.   \tag{2}
$$
特别地，单层或两层的任意少量重叠面窗均不能在非退化时达到真实一步所给的 $O(1/L)$ 均方精度。这里允许低方差与高方差方向混合，允许系数任意振荡。若先读全表 $Z+N$ 再取确定线性投影，仅行空间有意义，故 (1) 中的正交归一没有额外限制。

## 证明

把 $g$ 截到 $[-1,1]$，则 $E\operatorname{Var}_{N_k}g(AZ+N_k)\le e$。取[椭球平移 (4)](ellipsoid.md#从小梯度到有限个取值)中的 $W$ 为空资料，
$$
      V=I_k+\operatorname{Cov}(AZ),\qquad H=\log^K(2L),\qquad
                                 B=\log^{C_0}(2L).
$$
先增大 $K$ 使 $H^\zeta\ge\log L$，再取 $C_0$ 足够大。对 $V^{-1/2}(AZ+H^{-\nu/2}N'_k)$ 的各坐标，自旋部分的方差不超过一，[可变阶矩 (2)](moment.md#全格有号磁窗的可变阶矩)及高斯尾使窗外概率至多 $C L^{-4}$。其中 $N'_k$ 是另取的一份独立高斯。由 $\|V\|\le C L^\alpha$ 及椭球平移中的 $J\le C\log L$，有某个仅取 $m$ 个值的读数 $Q$，
$$
 \begin{aligned}
    \log m &\le k\log(CB\sqrt k H^2)\le C_1 k\log\log L,\\
    E|Q-R(X)|^2&\le C L^\alpha e+C L^{-4} .
 \end{aligned}
$$
$Q$ 虽用到 $Y$ 和额外噪声，但可逐样本换成离 $R(X)$ 最近的候选值，仍不增加误差。代入[切向平移擦除重复标签 (1)](label.md#沿空间平移擦除重复的字母)，得
$$
        (\operatorname{Var}R)^2\le C m\big(L^{\alpha/2}\sqrt e+1/L\big).
$$
取 $c_\eta$ 使 $m\le L^{\eta/4}$ 即证。

## 完整高斯切口与投影的区别

取 $uv=\beta_\chi$，先生成整个无限表 $W=uX+vY+N$。由[无限接缝分隔](gaussian.md)，
$$
         M(W)=E[F\mid W]=E[R(X)\mid W],\qquad
            E|R(X)-M(W)|^2\le C/L .
$$
第二式用 $R=P^n f$，$n\ge cL/2$，$\|f\|_2\le1$，由[有隙整层表示](label.md#沿空间平移擦除重复的字母)得到。若 $\operatorname{Var}R\ge a>0$，则对 (1) 所列的每个 $A$，
$$
              \inf_g E|M(W)-g(AW)|^2\ge L^{-\alpha-\eta}
$$
对充分大的 $L$ 成立。事实上两项误差按正交投影相加，反设将给 (1) 且常数可取二。此处只排除对应精度及直径约束下的低秩压缩。未排除较慢趋零的逼近，尤其未说明连续极限内的可测生成问题。

若另给远侧资料，量化候选可以随远资料一起变化。[切向标签检验](../screen/tangent.md)说明在有相应平移估计时怎样对这种候选表使用真实测度。
