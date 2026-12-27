# 有精度时的对数半径，切掉单点的两根场腿

**研究推导，待复核。** 用[单点变权的精确抵消](cancel.md#先在一般隐轴数下消去一项)及[角图对角四腿下界](reaction.md#只看一次角图)。有限图耦合非负，入射强度和有固定上界。仍是隐平面 $T,Y$，可见坐标 $z_i$，隐半径 $r_i$，可见实场任意，另有可见势 $-\xi_i|z_i|^2/2$，$\xi_i\ge0$。记
$$
       \ell_i=\log r_i,\quad
       S^+=S\cup\{j:j\sim i,\ i\in S\},\qquad
       B=E_z\left(\sum_{j\in S^+}T_j\right)^2 .
$$
角图中 $E_z$ 给定全部可见投影后取平均。这里的 $B$ 只用常数窗，包含邻点但没有任何小半径的分母。

## 结论

$F=f((\ell_i)_{i\in S})$，$f$ 有界 Lipschitz，$0<\epsilon\le1/2$。当 $\xi_i>0$ 于 $S$ 时，
$$
 \boxed{\quad
 \operatorname{Var} F\le
       C\epsilon^{-1} E\sum_{i\in S}
       \left[1+
             \left(\frac{1+B}{\xi_i}\right)^{1/3}
                                 r_i^{-4\epsilon/3}\right]
                                |\partial_i f|^2 .
       \quad}                                                     \tag{1}
$$
特别允许各点精度不同。常数只读入射强度上界和分量数。将 $1+B$ 改为 $B$ 也够，保留一便于使用。

## 固定角图的端点比较

在角图中用 $K_{ij}=E_z[T_iT_j]$。若 $i\ne j$，
$$
                 K_{ij}\le r_j^2\sum_{k\sim j}J_{jk} K_{ik}.
                                                                    \tag{2}
$$
确实给出 $|T|,|Y|$，两组符号独立，第一套的边强为 $J_{jk}|T_jT_k|$。在高温奇偶子图中把 $j$ 的一条入射边删去，剩下的两端为 $k,i$，放开剩余图的限制，以 $\tanh x\le x$ 放大原边权即得 (2)。

对 $i\in S$，令 $X=\sum_{j\in S^+\setminus\{i\}} T_j$，$Z$ 为对应的 $Y$ 和，$m_i^*=E_z[T_i X]$。有
$$
                 E_z[T_i X Y_i Z]\ge
                               c\frac{(m_i^*)^4}{r_i^4(1+B)}.
                                                                    \tag{3}
$$
这比[先前的对角式](reaction.md#只看一次角图)多了 $r_i^{-2}$，要点是场端不取 $i$。证明时只把 $r_i$ 换成 $t\in(0,1]$，写 $m_i^*(t)$ 和 $M_{ii}^*(t)$ 表该图的二腿和四腿。则
$$
                  m_i^*(t)\le C t^2 m_i^*(1),\qquad
                  M_{ii}^*(t)\ge c t^4 M_{ii}^*(1).                 \tag{4}
$$
前式只须在未归一角积分中展开全部实色边。$i$ 处每项除显式的一根腿外还至少有一根入射，系数非负，配分比在固定区间内。

为证后式，先固定所有点的两色单位绝对值 $x_j=|T_j|/r_j,\ y_j=|Y_j|/r_j$。记 $H_T=\sum_{k\sim i}J_{ik}T_k$，$H_Y$ 同理，令 $E_-$ 为删 $i$ 的两套符号图平均，尚未放回该点入射因子。将 $i$ 处两套符号先积掉，四腿分子的本点部分为
$$
               t^2 x_i y_i E_-\!\left[
            X Z\sinh(t x_i H_T)\sinh(t y_i H_Y)\right].
$$
余部的删点配分不变。给定绝对值时两色独立，每一色有
$$
 u E_-[X H_T]\ \le\ E_-[X\sinh(u H_T)]
                          \ \le\ C u E_-[X H_T]\quad(0\le u\le1).
$$
左边用实色奇次展开与符号正性。右边在第 $2k+1$ 阶，用
$E_-[\sigma_j\sigma_{l_1}\cdots\sigma_{l_{2k+1}}]\le
\sum_a E_-[\sigma_j\sigma_{l_a}]$。这是零场 Ising 团簇着色中，含有第一枚标签的簇若贡献非零，必含其余标签中的一枚，允许重复。故第 $2k+1$ 阶未除阶乘的矩至多为 $(2k+1)C_0^{2k} E_-[X H_T]$，$C_0$ 为入射强度上界。两色相乘，按绝对值及删点配分积分，再用归一配分比有界，即得 (4)。在 $t=1$ 上用[四腿下界](reaction.md#只看一次角图)，分母 $E_{t=1} X^2$ 至多 $C B$，因为 $X$ 不用本点、配分密度比有界且二点非负。以 (4) 换回 $t=r_i$ 即得 (3)。

## 在平方公式中同时计入两类质量

置 $p=1-\epsilon$，在 $S^+$ 取 $a_j=r_j^{-2p}$，其它点用趋零的正常数。沿用[变权记号](adaptive.md#变权的平方式)的 $m_i,M_{ii}$。加可见势以后，$g_i(w)$ 只增 $(b_i-\xi_i z_i)\cdot w_i$，$b_i$ 是可见场。这在 $D_i g_k$ 多出 $-\mathbf1_{\{i=k\}}\xi_i|w_i|^2$。其余抵消照旧，所以 [变权式 (1)](cancel.md#结论) 中的二次型矩阵是
$$
                m_i^2(m_i A_i+\xi_i M_{ii} I)^{-1}
$$
取代 $m_i A_i^{-1}$。先用光滑正则化如[奇权极限](cancel.md#在隐平面半径为零处允许奇权)。对截断且光滑的测试，支配上界仍可舍去新增质量。同一极限还允许外圈权送零。最后对 $\ell$ 截断和光滑，(1) 的上界在固定图可积，因 $r_i$ 的先验密度在零处为 $O(r_i)$ 及场固定。

沿 $z_i$ 的径向，$A_i\ge c\epsilon r_i^{-2p-2}$。代 $\nabla_i F=-z_i(\partial_i f)/r_i^2$ 后，$|\partial_i f|^2$ 的系数至多
$$
          C\min\left\{\epsilon^{-1}r_i^{-2\epsilon}m_i,\
                               \frac{m_i^2}{r_i^4 \xi_i M_{ii}}\right\}.
$$
由 (2) 及 $r_j^2 a_j\le1$ 得 $m_i\le C(r_i^{2\epsilon}+m_i^*)$。实色正性给 $M_{ii}\ge M_{ii}^*(r_i)$。若 $m_i\le 2C r_i^{2\epsilon}$，只用第一项即可。否则 $m_i^*\ge c m_i$，由 (3) 后一项至多 $C(1+B)/(\xi_i m_i^2)$。对前一项取 $2/3$ 次，后一项取 $1/3$ 次，得到 (1)。
