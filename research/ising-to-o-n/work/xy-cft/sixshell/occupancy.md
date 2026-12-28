# 由一只活跃盒向外观察，远点预测在退出前保持精确的鞅恒等式

**原格研究推导，待复核。** 接[真律放大与活跃事件 (3)](occupant.md#真律放大与活跃事件)的相离情形。$\nu$ 是 $\sigma$ 有限测度，$\bar\pi_A$ 是其在 $H_A$ 上乘 $g_A$ 所得的概率，$v_A=|A|/8$。有理立方盒只按严格包含比较，任一可数个预定的有界格读数可加到联合极限。$\mathcal F_A$ 表示只用 $A$ 内及其真壁的这些记录所生成的资料，含 $D_A,g_A$。取
$$
                       U_A=v_Ag_A .
$$
在每格上 $U_A=E_P[Y\mid S_A]/N$，$Y$ 是同一枚归一远点。因每次只用有限个固定盒，它可始终留在这些盒以外。

## 给定第一只盒

任取 $A\Subset B$。在 $H_A$ 上几乎处处有
$$
 \boxed{\begin{gathered}
                U_B<\infty,\qquad
                     \{U_B>0\}=H_B,\\
         \int_{H_A} f\,U_B\,d\nu
               =\int_{H_A} f\,U_A\,d\nu
               =v_A\bar\pi_A(f)
                         \qquad(f\in L^\infty(\mathcal F_A)).
 \end{gathered}}                                                    \tag{1}
$$
其中 $U_B$ 在 $H_B$ 以外只在给定 $H_A$ 后要求为零。特别，对任一有理盒的递增链 $A=A_0\Subset A_1\Subset\cdots$，在 $\bar\pi_A$ 上，
$$
                    L_j=U_{A_j}/U_A
                                                                    \tag{2}
$$
为初值一的非负鞅。首次为零以后保持零。在 $\mathcal F_{A_j}$ 上乘 $L_j$，所得概率恰为 $\bar\pi_{A_j}$ 给定 $X\in A^\circ$ 后的限制。这里的 $X$ 是[活跃盒中的那枚点](occupant.md#一枚实际位置)。这个条件在 $\bar\pi_{A_j}$ 下的概率是 $v_A/v_{A_j}$。

先对有限个坐标上连续的 $0\le f\le1$ 给出第一行所需的上界。取 $0\le h\le1$ 连续、支在 $(0,\infty)$ 紧集内。在 $TN P$ 下，$D_A h(g_A)$ 的极限可由 $w_A=D_Ag_A/(1+g_A)$ 除回，因而对固定 $K$ 有
$$
 \begin{split}
    \int_{H_A} f h(g_A)(U_B\wedge K)\,d\nu
     &=\lim TN E_P[D_A f h(g_A)(U_B\wedge K)]\\
     &\le\lim TN E_P[D_A f h(g_A)U_A]
                    =\int_{H_A} f h(g_A)U_A\,d\nu .
 \end{split}
$$
中间用真壁分隔，$D_A f h(g_A)$ 只读第一盒内及壁。放开 $K,h$，得 (1) 中第一积分不超过第二积分，特别 $U_B$ 在 $H_A$ 上有限。另一方面
$$
             \int_{H_A\cap H_B} U_B\,d\nu
                 =v_B\bar\pi_B(H_A)=v_A .
$$
末式是[子盒恰占相对体积 (4)](occupant.md#已有一只母盒)。故总积分没有损失，且 $U_B$ 的正值不可能在 $H_A\setminus H_B$ 出现。用 $1-f$ 和单调类即得 (1)。这一步用体积等式恢复未截幅的一阶，单凭正性只能得到上鞅。

给 $A\Subset B\Subset C$，在 $H_A\setminus H_B$ 上已知 $U_C=0$，因 $H_C$ 若成立则 $X\in A^\circ$ 迫使 $H_B$。在 $H_A\cap H_B$ 上以 $H_B$ 为初端使用 (1)，指标 $\mathbf1_{H_A}$ 是 $\mathcal F_B$ 可读。得到 (2)。按[放大测度 (3)](occupant.md#真律放大与活跃事件)的换权，$L_j\,d\bar\pi_A=(v_{A_j}/v_A)\mathbf1_{H_A}\,d\bar\pi_{A_j}$，并由子盒识别换成所称条件。若把全部联合坐标都保留，这个等式作为两测度的等式也成立，但 (2) 的鞅性质仅指所述过滤。

## 首次退出的精确费用

给定第一只盒后写 $s_B=\bar\pi_A(H_B)$。有
$$
 \boxed{\quad
        s_B=E_{\bar\pi_B(\cdot\mid X\in A)}
                    \!\left[\frac{U_A}{U_B}\right]>0,\qquad
        1-s_B=\bar\pi_A(U_B=0).
       \quad}                                                       \tag{3}
$$
右侧的条件均值不预设为一。更一般地，对任意 $A\Subset B\Subset C$，
$$
        \bar\pi_A(H_B\setminus H_C)
                  =\bar\pi_A(U_B>0,\ U_C=0) .
$$
因此某位置上 $U_C$ 趋零而 $D_C$ 仍成立的样本，也要归入已经退出。实际截幅中，(3) 的第一式允许取 $\lim_{K\to\infty}E[(U_A/U_B)\wedge K]$。这些公式直接由 (2) 换权得到。

还有不必先选 $\nu$ 的检验。用原格 $G_C$ 及 $D_C$，使全部极限仍按[共同单位](occupant.md#共同单位)的顺序。若 $0\le f\le1$ 只读 $B$ 内，作为联合坐标保留，便有
$$
 \begin{split}
  \bar\pi_B(f\mid X\in A)&=
       \lim E_P\!\left[f D_A\,\frac T{v_A}\,E_P[Y\mid S_B]\right],\\
  \bar\pi_A(f)&=\lim E_P\!\left[f D_A\,\frac T{v_A}\,
                                                E_P[Y\mid S_A]\right].
 \end{split}                                                        \tag{4}
$$
第二式是[近满盒集中](occupant.md#共同单位)。第一式先给 $U_B$ 取有界截断和 $g_A$ 取紧截断，由 (1) 总质量相等及第二式去掉两截断即可。故两份真预测在第一盒内相同，在大盒中即为 (2) 的改权。对大盒读数要保留条件预测的位置。

## 在更大盒中只见很小的振幅

例如取 $0<\delta<1<K$。直接按 (2) 的非负鞅和几何级数求和，对 $A=A_0\Subset A_1\Subset\cdots$、$v_{A_j}/v_A\ge 2^{3j}$ 有
$$
  \bar\pi_A\{\exists j\ge m:\ g_{A_j}> 2^{-(3-\delta)j}\}
        \le \bar\pi_A(g_A>K)+
                    K\sum_{j\ge m}2^{-\delta j}.
                                                                    \tag{5}
$$
特别每份这样的链上 $g_{A_j}$ 至少以 $O_\delta(2^{-(3-\delta)j})$ 衰减，仍在共同外层极限内。也可直接用 (2) 鞅几乎处处收敛，得到 $\sup_j 2^{3j}g_{A_j}<\infty$。该结果并不推出有限时刻就有 $g_{A_j}=0$。

若在一只固定母盒上有 $\int_{H_B} d\nu<\infty$，则
$$
                  \nu(H_B)
                       =\int g_B^{-1}\,d\bar\pi_B .
$$
该式在无穷值意义下也成立。倘若所有包含已经出现的点的盒都继续活跃，并且某只固定盒的上式有限，则 $\nu$ 下 $X$ 的像测度局部有限且平移不变。此时有固定 $0<c<\infty$ 使
$$
                      \int g_B^{-1}\,d\bar\pi_B=c\,|B|
                                  \quad\text{对每只立方盒 }B .
                                                                    \tag{6}
$$
说明平移。只须知道相同半宽的 $\nu(H_B)$ 相同。用单盒公式只依赖 $\bar\pi_B$ 下 $g_B$ 的分布。把格盒和内部预测平移回原点，原格真律不变，格盒取整以中心格点和平移后相同的半宽约定。归一远点改变固定物理位移，其 $m_B^*$ 差趋零，而 $m_B(F_B^\lambda)$ 在每个固定 $\lambda$ 有界，见[外端的估计](../pairball/exterior.md#作为内壁上的强对偶界)。因此 $\pi_B$ 的总变差影响为零，$g_B$ 的相对差在 $\pi_B$ 下亦趋零，见[中位数的比较](../extended/quantile.md#一个方向的增量)。于是 $X$ 的像在有理立方盒上平移不变。局部有限和有理盒生成性给结论。

这里既未假定 $g_B^{-1}$ 的未截一阶收敛，也没有把所有包含同一点的盒同时活跃当作已证。要从相离情形推出矛盾，仍需排除首次退出或处理其分布。
