# 电势退化时第二个系数的定量下界

采用[低温窗口](cold-window.md)的有限连通图、测边 $e$ 和读数 $F_\beta$。以下只讨论支撑至少两点的情形。令 $C_0,C_1,C_2$ 是 $\partial_e F_\beta$ 中 $\beta^{-1},\beta^{-2},\beta^{-3}$ 的系数。紧正参数集上有
$$
              \boxed{\quad C_1\ge c\,\mathcal E_1(\psi^e)-C C_0.\quad}    \tag{1}
$$
其中 $\mathcal E_1$ 见[电势传播 (2)](cold-source.md#测边和电势)，对 $W$ 还须乘 $A_N(\nu)$，对点积则以 $n(v_a-v_b)^2/2$ 为初始二次型。常数 $c>0,C<\infty$ 可依赖给定紧集、图和固定观测。

因此在任意最大首项指数不超过三的紧正参数集上，可以统一选择低温阈值，过此阈值导数严格正。确实，若某基点 $C_0>0$ 则邻域中显然成立。若 $C_0=0,C_1>0$ 则用 $C_0$ 在整个参数集上非负。若在基点 $C_0=C_1=0$，则 $C_2>0$，在其邻域中仍有严格正下界，由 (1)
$$
       C_0+\beta^{-1} C_1\ge(1-C/\beta)C_0\ge0
$$
对充分大 $\beta$ 成立。用一致的下一阶误差和紧性即可。此结论不限制同时变化的边数。

## 二次高斯项

先取 $W$ 或点积。沿用[旋转分部](cold-source.md#旋转分部与高斯方程)，源点集中取根 $o$，记 $n=N-1$，$G$ 为接地 Green 矩阵。旋转平均观测在 $\epsilon=\beta^{-1}$ 下展开为
$F_*+\epsilon F_2+\epsilon^2 F_4+\cdots$，其中
$$
       F_2=-\tfrac12\sum M_{ij} X_i\cdot X_j,\qquad M\succeq0
$$
消去常数，支撑在源点集 $S$。写 $m(v)=v^{\mathsf T} Mv$，则
$C_0=n\,m(\psi^e)/2$。置
$$
        K_B(a)=\tfrac n2(B_{ii}+B_{jj})-B_{ij}\qquad (a=ij).
$$
在 $F_2$ 上，[传播算子 (6)](cold-source.md#旋转分部与高斯方程)给
$$
       \mathbb E_G T_0 F_2
         =\tfrac n2\left[
              n\sum_i G_{ii}(MG)_{ii}
                   - \sum_a J_a K_G(a)m(\psi^a)\right].               \tag{2}
$$
为此可按线性性只看 $M=bb^{\mathsf T}$。令 $\psi=Gb$，此时
$H_{s\alpha}=-b_s(b^{\mathsf T} X^\alpha)/2$。用高斯四矩
$$
 \tfrac12\mathbb E_G |X_j|^2 (X_i\cdot \sum_k b_k X_k)
           =\tfrac{n^2}2 G_{jj}\psi_i+nG_{ij}\psi_j .
$$
在边和中将 $G_{jj}\psi_i-G_{ii}\psi_j$ 写成
$(G_{ii}+G_{jj})(\psi_i-\psi_j)-(G_{ii}\psi_i-G_{jj}\psi_j)$。
最后一差与 $J_a(\psi_i-\psi_j)$ 求和给 $\sum b_i G_{ii}\psi_i$，即得 (2)。

## 余项

写 $\phi=\psi^e$，对 $\mathbb E_G F_4+\mathbb E_G T_0 F_2$ 求边导数。由于
$\partial_e G=-\phi\phi^{\mathsf T}$，
$F_4$ 一项和 (2) 右边的点和都只产生 $O(m(\phi))$。这里用 $F_4$ 支于 $S$，$m$ 在 $S$ 中消去常数后的空间上正定，且 $\phi_o=0$。直接求 $J_e$ 的导数也只给 $O(m(\phi))$。故
$$
 \begin{aligned}
 C_1={}&\mathcal E_1(\phi)
       + n\sum_a J_a K_G(a)R_{ea}\,\phi^{\mathsf T}M\psi^a
       +O(m(\phi)),\\
 \mathcal E_1(\phi)
    ={}&\tfrac n2\sum_a J_a K_{\phi\phi^{\mathsf T}}(a)m(\psi^a).
 \end{aligned}
$$
由 $K_{\phi\phi^{\mathsf T}}(a)\ge R_{ea}^2/2$，在 $M$ 的半范数及边和上各作一次 Cauchy，中间一项绝对值至多
$C\sqrt{C_0\mathcal E_1(\phi)}$。这证明 (1)。取对数只改变首值常数并在第二阶多出一个 $O(C_0)$ 项。
