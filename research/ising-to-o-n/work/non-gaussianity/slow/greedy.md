# 按均分展开逐次抽出两份低阶表

**研究推导，待复核。** 在[多份张量的重排](../positive/shuffle.md)中，均分展开的算子范数很小时可以用重叠的高矩。这里处理其余方向，并在同一条件律内恢复 Appell 二阶矩算子的界。所用的累积量输入只到 $L$ 次。一般直接展开 Appell 二阶矩会用到 $2L$ 次。以下估计只给小的正幂，尚未将其接回整段报告的动态递进。

## 记号

设 $V$ 为有限维实 Hilbert 空间，$X$ 是其中的中心化随机向量，累积量为 $K_j$。对 $K_j$ 和其它对称表写 $\|\cdot\|_{a\mid b}$ 表将槽分为大小 $a,b$ 的两组所得的算子范数。记
$$
   U(z)=\frac{\exp(z\cdot X)}{\mathbb E\exp(z\cdot X)},\qquad
    \mathcal A_j=\left.\nabla^{\otimes j} U\right|_{z=0}.
$$
只需所用次数的形式级数。固定偶数 $L=2m$，假定对 $a,b\ge1$ 有
$$
       \|K_{a+b}\|_{a\mid b}\le (a+b)!\,\lambda^{a+b}
                    \qquad (2\le a+b\le L),                        \tag{1}
$$
$\lambda>0$。给定 $0<\tau\le1$，则任一 $L$ 阶对称单位表 $T$ 都有分解 $T=T_0+T_1$，满足
$$
 \boxed{\quad
  \|T_0\|_{\rm HS}\le1,\quad \|T_0\|_{m\mid m}\le\tau,\qquad
  \|T_1\|_{\rm HS}\le2,\quad
  \|\langle T_1,\mathcal A_L\rangle\|_1
                          \le \tau^{-1} C^L L!\,\lambda^L .
            \quad}                                                 \tag{2}
$$
两表都对称。常数 $C$ 绝对。以下先证 (2)，再与保留样本上的重叠界合并。

## 一份分开的表

对 $0\le j\le m$ 置
$$
          L_j=\sup_{\|W\|_{\rm HS}\le1}
                          \|\langle W,\mathcal A_j\rangle\|_2 .
$$
取 $L_0=1$。写 $V_0(z)=\log\mathbb E e^{z\cdot X}$ 及
$$
                    B(z,w)=V_0(z+w)-V_0(z)-V_0(w).
$$
由 $\mathbb E U(z) U(w)=e^{B(z,w)}$，$j$ 次 Appell 二阶矩由横跨两份标签的累积量分拆组成。每项的算子范数至多是各块对应范数之积。对 $r\ge1$，一张 $r$ 枚标签的表上所有分拆的 $\prod_{D}|D|!$ 之和不超过 $2^r r!$，因为可先给所有标签排序再指定切分位置。故
$$
              L_j\le 2^j\sqrt{(2j)!}\,\lambda^j
                           \le 4^j j!\,\lambda^j .                \tag{3}
$$

现取 $m$ 次表 $A,B_1$，各有 Hilbert–Schmidt 范数至多一。反向使用生成函数恒等式
$$
                 U(z+w)=U(z)U(w)e^{-B(z,w)} .
$$
对 $z,w$ 各取 $m$ 次导数，分别与 $A,B_1$ 缩并，得到 $\langle A\otimes B_1,\mathcal A_L\rangle$。在任一项中，若有 $a,b$ 个槽分别落在指数上，则这两组组成一份由横跨两边的块 $D$ 给出的累积量乘积，正负号不重要。令这份表按两组展开为矩阵 $M$，则
$$
                     \|M\|_{\rm op}\le \lambda^{a+b}\prod_D |D|! .
$$
两组都空时取 $M=1$。只空一组的项为零。

对 $A$ 的未用槽与 $\mathcal A_{m-a}$ 缩并，得一份随机向量；对 $B_1$ 作同样操作。两向量的二阶范数分别至多是 $L_{m-a},L_{m-b}$，逐个未缩并的指标用 (3) 再取平方和即可。以 $M$ 配对后取绝对值的一次矩至多为
$$
                    \|M\|_{\rm op} L_{m-a}L_{m-b}.
$$
这里两个向量是用**同一**样本生成的，只用 Cauchy。对所有分拆及槽选择求和得
$$
 \begin{aligned}
     \|\langle A\otimes B_1,\mathcal A_L\rangle\|_1
        &\le\sum_{a,b=0}^m\binom ma\binom mb 2^{a+b}(a+b)!
                                      \lambda^{a+b} L_{m-a}L_{m-b}\\
        &\le C^L (m!)^2 \lambda^L
         \le C^L L!\lambda^L .                                     \tag{4}
 \end{aligned}
$$
第二行将 (3) 代入，剩下的 $(a+b)!/(a!b!)$ 至多为 $2^{a+b}$。

## 保持余表对称

从 $S=T$ 开始。当 $\|S\|_{m\mid m}>\tau$ 时，取两份单位表 $A,B_1$，使
$$
                         \langle S,A\otimes B_1\rangle>\tau .
$$
以 $S-\tau\operatorname{Sym}(A\otimes B_1)$ 代替 $S$，其中 $\operatorname{Sym}$ 取所有 $L$ 个槽的重排平均。由于 $S$ 对称，内积不受影响，而重排平均后的范数至多为一。每次 $S$ 的 Hilbert–Schmidt 范数平方至少下降 $\tau^2$。故至多 $\tau^{-2}$ 次以后停止。

取 $T_0$ 为末尾的 $S$，$T_1=T-T_0$。每次取出的一项与 $\mathcal A_L$ 的缩并都不受重排平均影响，故对所有项用 (4) 及三角即可，系数绝对和至多 $\tau^{-1}$。另有 $\|T_1\|_{\rm HS}\le2$。这证明了 (2)。逐次选择可使每个阶段都保持完全对称，故最后的均分估计可以用在任意同样大小的两组上。

## 恢复 Appell 二阶矩

设 $n$ 充分大，固定 $d,A_*>0$，$\dim V\le n^{A_*}$。取
$$
       \lambda=n^{-3d},\qquad \tau=n^{-dL},\qquad
           C_{d,A_*}\le L\le n^\kappa .
$$
假设 (1) 以及下列两式，其中 $d_0>0$ 固定，$\epsilon,\kappa$ 充分小。
$$
  \begin{aligned}
       \|\langle S,\mathcal A_L\rangle\|_2
            &\le n^{-d_0 L}&&
        \big(S\ {\rm 对称},\ \|S\|_{\rm HS}\le1,\
                                  \|S\|_{m\mid m}\le\tau\big),\\
       \|\langle S,\mathcal A_L\rangle\|_3
            &\le n^{3\epsilon L}&&
        \big(S\ {\rm 对称},\ \|S\|_{\rm HS}\le1\big).
  \end{aligned}                                                     \tag{5}
$$
这两项可由[重排界及其重叠输入 (5)–(7)](../positive/shuffle.md#平分算子很小的-appell-方向)给出。下面只用写出的两式，不要求第一式对取出的分开项成立。

取任一对称单位表 $T$，对 (2) 的 $T_1$ 有
$$
 \begin{aligned}
   \|\langle T_1,\mathcal A_L\rangle\|_1
          &\le C^L L! n^{-2dL},\\
   \|\langle T_1,\mathcal A_L\rangle\|_2
          &\le \big(C^L L! n^{-2dL}\big)^{1/4}
                            \big(2n^{3\epsilon L}\big)^{3/4}
           \le n^{-dL/3}.
 \end{aligned}
$$
第二行只对总表 $T_1$ 用一次三阶界。末步例如 $\epsilon,\kappa<d/100$ 即可。对 $T_0$ 用 (5) 首式，再将一般表对称化，得
$$
 \boxed{\qquad
    \left\|\mathbb E\mathcal A_L\mathcal A_L^{\mathsf T}
                      \right\|_{\rm op}^{1/2}
                \le n^{-c L},\qquad
            c=\tfrac12\min\{d_0,d/3\}.
         \qquad}                                                   \tag{6}
$$
在[累积量的监督](../positive/flow.md#有限维递进)中若 $|K_j|_*\le n^{-3d j}$ 至 $L$ 次，则满足 (1)。二、三阶只有单槽对其余槽一种形式，四阶以上直接用 Hilbert–Schmidt 范数。该条件也给出重排估计所需的四阶以上的普通范数界，重叠及尾部条件仍须另行核对。每份条件律上均可单独应用上述结论，无须使各次选择随报告时间连续。
