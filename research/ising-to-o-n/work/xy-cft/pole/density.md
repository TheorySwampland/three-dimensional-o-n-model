# 只在部分场强检验横向质量

**条件推导，待复核。** 取三维临界自由 XY，假设[可见能量界](../visitor.md)的模型前提，即非零磁极限 W、磁反演 C、标准柱曲率有界 H 及自旋二读数 $B_{\rm stress}>0$。取[齐次场的记号](field.md)，
$$
       H_R=(R^3\sqrt{g_R})^{-1},\qquad c_R=\sqrt{k_3(R)},\qquad
          t=2y-h,\quad y=D_2,\quad h=\Delta .
$$
写 $L_3$ 为纯磁径向荷三谱底，由[严格谱隙](../endpoint/gap.md)及[行列式上界](../surface/determinant.md)有
$$
                         t<L_3\le t+1<4 .
$$
取任意固定 $\lambda>0$，定义
$$
 v_n(\lambda)=\frac{\#\{1\le j\le n:\quad
                2^j m_T(H_{2^j})\ge\lambda\}}n .
$$

## 结论

有
$$
 \boxed{\quad -\frac1n\log_2 c_{2^n}
        \ge (1-v_n(\lambda))(y+\tfrac12)+v_n(\lambda)L_3-o(1).
        \quad}                                                      \tag{1}
$$
由此得到两项格点判据。

* 若某个 $\lambda>0$ 有
$$
             \limsup_{n\to\infty} v_n(\lambda)>
            \frac{y-h-1/2}{L_3-y-1/2},                              \tag{2}
$$
则 $2h<y<3/2$。若上极限改为下极限，则 $\gamma_R=c_R\sqrt{g_R}/b_R^2$ 有一致严格负幂上界，全部充分大 $R$ 都成立。
* 特别，若 $\liminf_R R m_T(H_R)>0$，或上述某个 $v_n(\lambda)$ 趋于一，则
$$
          k_3(R)\lesssim_\delta R^{-2L_3+\delta}
                                  \qquad(\delta>0).
$$
此时两项结论均成立。无需把指数质量下界扩展到不齐次场或硬钉扎图。由[状态方程](../../lee/equation.md)可用 $m_T(H)/[H M(H)]^{1/3}$ 作等价的齐次单位。所需质量下界仍待证明，已有的横向二阶矩长度估计本身不给出它。

## 纪录不能太快增长

固定 $t<p<L_3$，按 $U_j=2^{pj}c_{2^j}$ 的历史最大值计纪录。即 $j\ge1$ 且 $U_j\ge\max_{0\le i<j} U_i$ 时为一枚纪录。对 $R=2^j$ 有
$$
                        c_l/c_R\le 2^p(R/l)^p\qquad(1\le l\le R)
$$
由轴值单调。故[可见能量界 (2)](../visitor.md#真三荷的可见径向能量界不用原格报告)保证每份纪录列的每个联合聚点均不可见。
若纪录无穷，由[内向严格斜率 (4)](field.md#二点的内向严格斜率)，存在 $\eta_p>0$ 使所有充分大纪录满足
$$
           \log_2 c_{2^{j-1}}-\log_2 c_{2^j}
                                    \ge y+\tfrac12+\eta_p .          \tag{3}
$$
否则可选一列违反任意改进的纪录，在[共同低能极限](bond.md)取聚点，该列的 $B(1/2)\le2$，矛盾。因而对充分大纪录，
$$
        \log_2 U_j-\log_2\max_{i<j}U_i
                      \le p-y-\tfrac12-\eta_p .
$$
缩小 $\eta_p$ 使右边正即可。纪录只有有限多枚时，只须把有限项计入下文常数。

## 一次平移

由[两点强场界 (3)](field.md#历史指数允许到四)，对所有固定 $w>0$，
$$
          \limsup_{j\ {\rm 纪录}}2^j m_T(w H_{2^j})\le C_p ,
$$
其中 $C_p$ 可与 $w$ 无关，因任一子列再取聚点后均有相同历史常数。取固定整数 $l$ 使 $2^l\lambda>C_p$。由正规变化
$H_{2^{j-l}}/H_{2^j}\to 2^{l(3-h)}$，在上式取固定更大的 $w$。质量随场强不减，故对充分大纪录 $j$，
$$
                    2^{j-l}m_T(H_{2^{j-l}})<\lambda .
$$
因此至 $n$ 为止的纪录数至多为 $n(1-v_n(\lambda))+O_{p,\lambda}(1)$。这一步仅平移一次，不假定质量纪录挨着三荷纪录。

对各纪录增量求和，得到
$$
 -\frac1n\log_2 c_{2^n}
         \ge p v_n(\lambda)
             +(y+\tfrac12+\eta_p)(1-v_n(\lambda))
             -O_{p,\lambda}(1/n) .
$$
略去严格余量，固定 $p$ 先送 $n$，再令 $p\uparrow L_3$ 得 (1)。

## 三半取等时的全部三荷指数

若 $y=3/2$，每个 $n$ 都有
$$
                     -n^{-1}\log_2 c_{2^n}=t+o(1).                 \tag{4}
$$
下界由 $\gamma_R\le1$。反设一列 $n$ 有 $c_{2^n}\le 2^{-(t+\eta)n}$。置
$$
            V_j=2^{3j} A_{2^j} c_{2^j}
                         \le 2^{3j} b_{2^j}^2=2^{o(j)} .
$$
因 $t=3-h$，由 $c$ 单调和 $A_{2^j}=2^{-hj+o(j)}$，存在 $\delta>0$ 使 $n\le j\le(1+\delta)n$ 时有 $V_j\le2^{-\eta n/2}$。取该段中点应用[三荷峰值卷积 (1)](peak.md#结论)，段内贡献指数小，段外 $2^{o(j)}$ 吸入几何尾，矛盾。由此得 (4)，与 (1)、(2) 不相容。若 (2) 用下极限，(1) 本身给 $\gamma_{2^n}\le2^{-\delta'n}$，再用轴向单调和 $g,b$ 的正规变化即可。
