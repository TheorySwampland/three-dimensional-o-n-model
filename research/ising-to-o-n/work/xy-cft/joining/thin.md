# 共同薄外圈不必重作一次空间抽样

**研究推导，待复核。** 使用某一端 $p$ 的[整盒地方试验](../sixshell/trial.md#结论)和居中势 $F$。仍以 $L$ 为单次截断量，$m=M_0 L^4$ 为该试验的地方半宽，可预先放大常数。$J_i=i+B_m$，$F_{3L}=\Pi_{3L}^p F$。记
$$
                   C=B_r,\quad \Lambda'=B_{r+w},
                 \qquad w\ge4m+20L,\quad r\ge C_0 L^4 .
$$
取质量至多一的表对子测度 $\xi$，支在 $y=y'$ 于 $\Lambda'\setminus C$ 的集合上。假定
$$
     \xi_{y'}\le A p_{\Lambda'},\qquad
     \xi_{y_{J_i}}\le A p_{J_i}\qquad
                    (J_i\cap C\ne\varnothing),\qquad A\ge1 .
$$
全部这些 $J_i$ 都在 $\Lambda'$ 内。令 $I$ 包含 $C+B_{3L}$，且 $I+B_{3L}\subset\Lambda'$。有
$$
 \boxed{\quad
    \int\left(\sum_{i\in I}
          (\tau_i F_{3L}(y)-\tau_i F_{3L}(y'))
            -\log\frac{p_{\Lambda'}(y)}{p_{\Lambda'}(y')}\right)_+
             d\xi\le C_1 A (1+r+w)^{C_2}e^{-cL}.
       \quad}                                                       \tag{1}
$$

取整数 $R=r+w$，扩大到 $\Lambda=B_{8R}$。给 $y,y'$ 后，按 $p(\,\cdot\mid y')$ 给两份表补上同一份 $\Lambda\setminus\Lambda'$ 的值 $z$。于是有撇的整盒边缘仍受 $A p_\Lambda$ 支配。任何碰到 $C$ 的 $J_i$ 仍取原 $y$，其余都与有撇项相同。因此扩展后的表对满足大盒的试验条件，且所有发生变化的 $F_{3L}$ 项恰给原来的求和。一切局部值视为同一律上同一批有限表函数。

在共同正底下，有准确等式
$$
       \frac{p_{\Lambda'}(y)}{p_{\Lambda'}(y')}
           = E_{z\mid y'}\frac{p_\Lambda(y,z)}{p_\Lambda(y',z)}.
$$
取对数以后，右侧不小于大盒对数之平均。对剩余正部再用凸性，应用大盒的结论即得 (1)。两次条件所用的扩展都以本次不等式中的有撇项为基准，两端作反向比较时可以分别选择。无需薄外圈上互相支配的两份后验核。

真实原格一端可继续使用[原来的薄外圈试验](../analytic/thin.md#两端独立抽样)。在两侧均有 (1) 时，亦可由 Markov 得到同一例外集版。实际应用中 $L$ 取 $\log^2(e/d)$ 上整至奇数，$r+w,A$ 只有 $d^{-1}$ 的固定幂费用，故任意预定幂的精度均可用。
