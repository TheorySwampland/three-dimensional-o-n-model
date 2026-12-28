# 一张固定的实点矩坐标同时读取所有晚期窗口

**研究推导，待复核。** 在 [Ca6](chart.md) 的同一基点上，以 $x_i=(q_i-p_0)\mathbf F=z+y_i$ 表原报告磁柱位置，以 $f$ 表[磁漂移的解析替代](../transport/force.md)。$n_0$ 表[实主化高度](../arrival/resolve.md)，漂移恒为零时取 $n_0=1$。采用实零层 $S$ 上同一检测柱的归一。取整数 $N>\max(2n_0,\rho+2)$，固定一组一次项可逆的 $r$ 个磁点矩。

## 固定坐标

可选择一份 $C^{N,1}$ 局部微分同胚 $\Phi$，使在所有所需晚期时刻
$$
              x^\sharp(t)=\Phi^{-1}(Z(t))
$$
只读**实际点磁矩** $Z(t)$，与选哪一层 $q$、哪一份共同参照无关。若在某一窗口满足 Ca6 的假设，则
$$
 \boxed{\begin{aligned}
      x^\sharp_i&=z+y_i^\#+O(d^{N+1-o(1)}),
                   &|x^\sharp_i-x_i|&\le C_\epsilon d^{\rho-\epsilon},\\
       \mathcal F_z^{[N]}(y_i^\#)
            &=f(x_i^\sharp)+o(|f(x_i^\sharp)|)+O(d^{N+1-o(1)}).
 \end{aligned}}                                                     \tag{1}
$$
尤其无需在做二阶计算以前把 $f$ 的自变量改回 $x_i$。此处的延拓可选定一份，未声称它在整个实开球正则到解析。

按 [Ca4](whitney.md) 及[有限阶 Whitney 延拓的同一用法](../extended/whitney.md#返回柱及延拓)，可将 $\mathcal M_z^{[N]}$、$\mathcal F_z^{[N]}$ 沿 $S$ 的导数分别延拓成 $\Phi,\widetilde F$。缩球使 $\Phi$ 有 $C^{N,1}$ 逆。对任意 $z$ 在其小球内和 $|y|\le d^{1-o(1)}$，
$$
        \Phi(z+y)=\mathcal M_z^{[N]}(y)+O(d^{N+1-o(1)}) .
$$
$\widetilde F$ 有同样的式子。用[点矩的匹配](chart.md#点矩坐标)和共同逆上盖得第一行。又对所有 $x\to0$，有 $\widetilde F(x)=f(x)+o(|f(x)|)$，由[主化图上的逐项相除](../sixshell/divide.md#已有延拓时只需最高总次数)。若 $S$ 为全体，则 $\widetilde F=0$。代入 $x_i^\sharp$ 即得第二行。

若 $D_i$ 为 [Ca6 (2)](chart.md#对任意主尺度的匹配) 测量差中的原始序列，用 $D^{\rm obs}_j$ 避免下标冲突，则对任一固定 $n$，
$$
  B^{-1}\left.\Pi(E) D^{\rm obs}_j\right|_{j=k+n}
        = n(\ell\mathcal J P_{\rm m}V_i-f(x^\sharp_i))
                    +o_n(w_i+|f(x^\sharp_i)|)+O(d^{\rho+1}).       \tag{2}
$$
符号同 Ca6 (3)。在本文的窗口里，$x^\sharp_{i+1}-x^\sharp_i=\ell\mathcal J P_{\rm m}V_i+o(w_i)$，由实际点矩一步及逆的导数得到。
