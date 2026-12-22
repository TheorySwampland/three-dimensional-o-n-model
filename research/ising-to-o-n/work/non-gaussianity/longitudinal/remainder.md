# 条件纵向方差中超过横向平方的部分

**研究推导，待复核。** 固定 $N\ge3$，W、可积纪录。用[有场条件角图](conditional.md)的符号，$f$ 光滑紧支非负非零，$p=G*f$。场 $tX_f$ 完全在 $d$ 维块 $A$ 内，$1\le d<N$。给定 $a_i=|P_A s_i|^2$。写 $Y_j$ 为 $A$ 内的 $d-1$ 根横轴，$Z_j$ 为另一块的 $N-d$ 根轴，均含 $\sqrt2$。$g$ 是支在 $\{f>0\}$ 内的实光滑紧支窗，$v=g/p$。若 $d=1$，允许 $g$ 为任意实光滑紧支窗。

令
$$
     V_t(g)=t^2\,\mathbb E_t\operatorname{Var}_t(X_g\mid a),
       \qquad K_{\rm rem}=K-2\alpha^2G^2 .
$$
在先取热力学、格距，再送 $t\to\infty$ 的任一聚点有
$$
       \boxed{\quad
        0\le \lim V_t(g)-\frac{d-1}2(v,v)_{G^2}
                      \le\frac{Nd}{4(N-d)\alpha^2}(v,v)_{K_{\rm rem}} .
           \quad}                                                   \tag{1}
$$
上界只付纯二荷里与高斯平方正交的部分。特别在一维块，若该窗上这个余项为零，则给定 $X$ 的绝对值以后，纵向磁窗乘 $t$ 的中心误差也趋零。$K_{\rm rem}$ 的消失是额外条件。

## 同时减去三组已知投影

令 $\lambda=d/N$，
$$
 \begin{aligned}
   S&=t(X_g-\widehat X_g),\\
   B&=D_{P_A-\lambda I}^\circ(v)/(\alpha(1-\lambda))
                                       -tX_g^\circ .
 \end{aligned}
$$
$S=\widehat B-B$，有所有固定阶矩的一致界，由[条件误差的平移公式](conditional.md#条件累积量的次数限制)可得，包括 $d=1$。在任何联合聚点定义
$$
 \begin{aligned}
    U&=\tfrac12\int v{: (X^\circ)^2:},\\
    Q&=\tfrac12\sum_{j=1}^{d-1}\int v{:Y_j^2:},\qquad
    Q'=\tfrac12\sum_{j=1}^{N-d}\int v{:Z_j^2:}.
 \end{aligned}
$$
所有平方用光滑点分裂逼近，极限及次序同[横向平方](conditional.md#结论)。$U,Q,Q'$ 两两正交。

$S$ 与 $U$ 正交。确实任一固定窗 $h$ 的 $X_h^\circ$ 可以在原图用 $\widehat X_h^\circ$ 作 $O_{L^4}(1/t)$ 误差的替换，按上述 $S$ 的界将 $g$ 换为 $h$ 即可。两个窗乘积先作这种替换，期望与 $S$ 的配对趋零。格距及大场极限以后再作点分裂。$S$ 与 $Q'$ 正交，因为给定 $a$ 两块独立，$S$ 在第一块中已中心化。$d\ge2$ 时，$S+Q$ 与 $Q$ 正交，由[条件分解 (1)](conditional.md#结论)及点分裂；$d=1$ 时 $Q=0$。所以
$$
       R=S+Q\perp U,Q,Q',\qquad
             \|R\|_2^2=\lim V_t(g)-\|Q\|_2^2 .
$$

另一方面，[全色磁链](../polar/all.md#恢复全部含磁腿的词)给出 $B$ 的纯磁二阶投影
$$
     B_0=U+Q-\lambda Q'/(1-\lambda),\qquad
     \|B-B_0\|_2^2=\frac{Nd}{4(N-d)\alpha^2}(v,v)_{K_{\rm rem}} .
$$
最后的常数由[纵横方差](learn.md#线性预测只读一项)减掉 $\|B_0\|_2^2$ 得到。因为 $\langle S,B\rangle=-\|S\|_2^2$ 是有限图条件投影的恒等式，极限中
$$
        \langle R,B-B_0\rangle=\langle S,B\rangle+\langle Q,B\rangle
                                     =-\|R\|_2^2 .
$$
对剩余项作 Cauchy 即得 (1)。这里没有将 $R$ 直接等同于 $B_0-B$，也没有由无迹张量与磁平方的二阶投影断言二者全部相同。
