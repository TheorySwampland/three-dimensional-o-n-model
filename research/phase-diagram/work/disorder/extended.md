# 大奇异值两侧的空间平均

研究推导，待复核。用[零场稀疏方阵](resonance.md)的 $\lambda=1$ 版本。记 $B$ 为按格点重复的内轴半径对角阵，$P_0$ 为只取单点标签的坐标限制，在这些坐标上按标签重复同样半径得到 $B_0$。定义
$$
              W=B_0^{1/2}P_0 X^{-1} B^{1/2}.
$$
[整个序列](singular.md)中的 $\lambda_l$ 就是 $W$ 的奇异值平方。写 $F$ 为实点表 $f$ 在普通行上重复的对角矩阵，$F_0$ 用单点标签重复。

## 结论

在三维最近邻、齐次逆温度 $\beta>0$ 的边长 $L$ 偶周期立方图上，$V=L^3$，任意 $\sum_i f_i=0$，有
$$
    \boxed{\qquad
       \mathbb E\left[
         \|W F W^*\|_{\rm HS}^2+\|W^* F_0 W\|_{\rm HS}^2\right]
            \le C V^2 L^2 \|f\|_2^2 .
          \qquad}                                                   \tag{1}
$$
常数只依赖 $\beta,N$。因此对于同一份样本中任意一批 $\lambda_l\ge aV^2$ 的奇异值，$a>0$ 固定，设 $U_1,U_2$ 分别收集其右、左奇异向量作等距列阵，在没有这样的值时取空阵。对任意确定实点表 $g$ 和其空间平均 $\bar g$，
$$
   \boxed{\quad
     \mathbb E\left[
        \|U_1^*D(g-\bar g) U_1\|_{\rm HS}^2+
        \|U_2^*D_0(g-\bar g) U_2\|_{\rm HS}^2\right]
             \le \frac{C}{a^2 L}\|g\|_\infty^2 .
       \quad}                                                       \tag{2}
$$
$D,D_0$ 的重复约定同 $F,F_0$，不乘半径。这个估计对重根的选基无要求，允许选基依赖于矩阵。由 (1) 在奇异值分解中保留这些项即得。因而[有序时的下界 (1)](singular.md#结论)中检测出的奇异方向，在两端都服从确定的空间平均。

还有更局部的结论，写 $\Pi_i,\Pi'_i$ 为右、左空间在点 $i$ 的坐标投影。任取一个上述右奇异向量 $u$ 和一个上述左奇异向量 $v$，没有相应奇异值的样本上取零，则
$$
             \mathbb E\sum_i
        \big(\|\Pi_i u\|^4+\|\Pi'_i v\|^4\big)\le \frac C{a^2 V}.
                                                                    \tag{3}
$$

## 允许变号的逆阵二次型

[删两列 (3)](resonance.md#构造和结论)用于直接估计一条有符号读数的平方时，需要在删列后补上可能失秩的事件。以下对任意实 $p,q$ 都有
$$
  \boxed{\quad
       \mathbb E\left(\sum_{i,j}p_i q_j
                          \|\Pi'_j W\Pi_i\|_{\rm HS}^2\right)^2
       \le \langle |z(p)|^2 |z(q)|^2\rangle
                         +\|q\|_2^2\langle|z(p)|^2\rangle.
      \quad}                                                        \tag{4}
$$
先给定内轴外的投影。为证此式，暂把每个单点标签 $i$ 的列强度表 $e_i$ 改为 $v_i=e_i+\epsilon\mathbf1$，$\epsilon>0$。仍用[任意非负列的展开](../anisotropy/side.md#非负-gram-阵)，在内轴模型上因此多出
$$
         \tfrac12\sum_i
             \left(\left|\sum_j v_{i,j}u_j\right|^2-|u_i|^2\right)
$$
的指数，其中 $u_i$ 是内轴单位方向。此处只在证明中改权，并重新归一，$b_i$ 不动。删去所选的一列或两列后，只要剩余列满秩，新增各列压到核空间后的协方差都严格正定。所以逐个逆元的计算给等式，包括有符号 $p,q$。具体地，异列项为
$$
      \big\langle |z(p)|^2|\widetilde z(\textstyle\sum_i q_i b_i v_i)|^2
                                       \big\rangle_{\epsilon,b},
$$
$\widetilde z$ 用内轴单位方向计算，$z(p)=\widetilde z(bp)$。同一列项为
$\sum_i q_i^2 b_i^2\langle|z(p)|^2\rangle_{\epsilon,b}$。确实在[两行逆元](resonance.md#两行逆元)的计算中，$\det W=0$ 所致的不等号现已全变为等号，且每个标签选入的压缩由 $M(e_i)$ 换成 $M(v_i)$。这些实表的等式也可先对正、负部分各自取混合二次矩再相减。

令 $\epsilon\downarrow0$。右侧在每个固定有限图上由连续性收敛。左侧用同一批标准高斯再按协方差开方，取带原权的非负被积函数。在极限方阵可逆处有普通连续收敛，而不可逆的样本在原权下不读。故 Fatou 给所需上界。最后还原外投影的分布并用 $b_i\le1$，得 (4)。这个步骤没有假设原来稀疏表上二次矩连续。

## 两个压缩

凡 $S$ 是有限维 Hermite 阵，均有
$\|S\|_{\rm HS}^2=(\operatorname{tr}S)^2-2 e_2(S)$。
在 (4) 分别取 $p=f,q=\mathbf1$ 和 $p=\mathbf1,q=f$。再按[任意多列 (2)](resonance.md#构造和结论)取第二阶的系数，有
$$
   \mathbb E e_2(W F W^*)=\tfrac14\langle z(f)^2\bar z(\mathbf1)^2\rangle,
   \qquad
   \mathbb E e_2(W^* F_0 W)=\tfrac14\langle z(\mathbf1)^2\bar z(f)^2\rangle .
$$
二阶系数的公式在含负号的测试上按实多项式读取。于是 (1) 中左端至多为
$$
        C V^2\langle|z(f)|^2\rangle+C V^2\|f\|_2^2 .
$$
已用 $|z(\mathbf1)|\le V$。对零和表用[周期红外界](../../../ising-to-o-n/work/continuity/periodic.md)和最小非零频率平方的倒数 $O(L^2)$，得 (1)。

最后，对每块
$A_{ji}=\|\Pi'_j W\Pi_i\|_{\rm HS}^2$
用 (4) 取两处单点得 $\mathbb E A_{ji}^2\le C$。若 $\lambda_l\ge aV^2$，则右奇异向量满足
$$
    a V^2\|\Pi_i u\|^2
        \le \sum_j A_{ji},
$$
因为 $W^*W$ 大于等于该单个谱项。相同估计适用左端。右侧平方求期望至多为 $C V^2$，除以 $a^2 V^4$ 再对 $i$ 求和即证 (3)。
