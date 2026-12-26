# 有限截面上各坐标反号与首个二阶球谐副本

研究推导，待复核。取[有限连通截面](transfer.md)的正铁磁转移 $T$，允许任意固定有限 $N\ge2$。设 $\lambda_p$ 为整体 $O(N)$ 作用下 $p$ 阶球谐全部副本上的最大特征值，约定 $\lambda_0$ 为无条件首值，$\psi_0$ 为归一化正首函数。把各格点同时反号的偶函数、奇函数空间分别记为 $\mathcal E,\mathcal O$。写 $\mathcal S$ 为整体 $O(N)$ 不变空间。

## 结论

有
$$
 \boxed{\begin{aligned}
     \max\operatorname{spec}(T|_\mathcal O)&=\lambda_1,\\
     \max\operatorname{spec}(T|_{\mathcal E\cap\mathcal S^\perp})
                                                     &=\lambda_2 .
 \end{aligned}}                                                      \tag{1}
$$
相应首特征空间分别恰为一份一阶、二阶球谐。对 $N=2,3,4$，第二行可加强为
$$
       \boxed{\quad
     \max\operatorname{spec}(T|_{\mathcal E\cap\psi_0^\perp})
                     =\lambda_2,\quad\text{仅一份二阶球谐}.
               \quad}                                                \tag{2}
$$
其中 $\lambda_2<\lambda_1^2/\lambda_0<\lambda_1$。这些有限截面断言不要求磁化非零。相对于[反号偶子空间的谱顶](../doubling/parity.md)，这里还识别了整个首特征空间，并由双层正锥排除三、四分量的标量并列。对 $N\ge5$，(1) 中仍须删去全部标量，不能由此得到 (2)。

## 指定哪些坐标为奇

给 $\Gamma\subset\{1,\ldots,N\}$，记 $\mathcal W_\Gamma$ 为在整体翻转第 $a$ 根坐标时按 $(-1)^{\mathbf 1_{a\in\Gamma}}$ 变化的函数空间。它们彼此正交，直和为全部层空间，各自被转移保持。则
$$
      \max\operatorname{spec}(T|_{\mathcal W_\Gamma})=\lambda_{|\Gamma|},
                \qquad\text{该值在 }\mathcal W_\Gamma\text{ 中单重}. \tag{3}
$$

这是[单轴 Walsh 证明](../../../ising-to-o-n/work/phase-diagram/mode.md#二读整层时的奇扇区)对多根轴的应用。把每点坐标写成 $s_i^a=r_{ia}\sigma_{ia}$，其中 $r_{ia}\ge0$。底测度在给定振幅后，所有 $\sigma_{ia}$ 独立公平。作符号 Walsh 展开，层函数按每根轴一份集合 $L_a\subset B$ 编号，系数为振幅函数。$\mathcal W_\Gamma$ 的限制就是 $|L_a|$ 的奇偶分别由 $\Gamma$ 指定。

层内乘子 $M$ 在各个 $\mathcal W_\Gamma$ 中对几乎每份振幅都是严格正元矩阵。对每根轴，将每条边的指数写为
$$
          \cosh b_{ij}\big(1+\sigma_{ia}\sigma_{ja}\tanh b_{ij}\big),
                         \qquad b_{ij}=J_{ij}r_{ia}r_{ja}/2 .
$$
除去振幅为零的零测集，各系数严格正。截面连通，任意两份同奇偶的集合之差都可写成一批边的模二边界。故相应矩阵元严格正。层间 $V$ 在各个 Walsh 指标上对角，振幅积分核为
$$
       \prod_{i,a}\cosh(a_i r_{ia} r'_{ia})
       \prod_a\prod_{i\in L_a}\tanh(a_i r_{ia} r'_{ia})>0
$$
几乎处处成立。因此 $MVM$ 在此分块中是严格正核。任一首向量取各系数的绝对值不会降低 Rayleigh 商，两种符号同时有正测度时严格提高，故首值单重，首向量可取各分量严格正。

在任意 $o\in B$，读数 $\prod_{a\in\Gamma}s_o^a$ 是 $p=|\Gamma|$ 阶球谐，在 Walsh 展开中只有一个非负非零分量，故与首向量内积严格正。$T$ 与整体 $O(N)$ 作用交换，投影到该球谐的全部副本后，仍在相同的坐标反号分块。单重性说明相应首向量属于此球谐类型。反之每个该阶副本都含上述奇偶类型，故 (3) 成立。这里使用球谐空间的通常不可约性，亦可见[旋转类型](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/operator.md#二能带内的旋转类型)中的稳定子论证。

## 从坐标奇偶恢复完整空间

奇数 $p>1$ 阶的每一份球谐都含 $\mathcal W_{\{1\}}$ 中的非零向量，例如 $\operatorname{Re}(x_1+\mathrm i x_2)^p$。偶数 $p>2$ 时用 $\operatorname{Im}(x_1+\mathrm i x_2)^p$，它在 $\mathcal W_{\{1,2\}}$ 中。因此由 (3) 及单重性，
$$
            \lambda_p<\lambda_1\quad(p>1\text{ 为奇数}),\qquad
            \lambda_p<\lambda_2\quad(p>2\text{ 为偶数}).
$$
在任一非标量的整体旋转不变特征子空间中，总有向量在某个 $\Gamma\ne\varnothing$ 上投影不为零。否则所有向量在各坐标翻转下不变，再取整体旋转的所有共轭反射，就在整个 $O(N)$ 下不变。在 $\mathcal O$ 或 $\mathcal E$ 内，出现的 $|\Gamma|$ 分别只可能为奇数或偶数。对该投影使用 (3)，得到 (1) 的等式。取得首值的非空分块分别只能是 $|\Gamma|=1$ 或 $2$，且只含相应球谐。若该球谐首副本正交补中还有相同特征值，同样选出非零投影，将与 (3) 的单重性矛盾。这给出 (1) 的重数。再用[标量谱严格比较 (1)](transfer.md#结论)得到 (2)。

最后，用[任意分量的严格电荷凸性 (1)](../../../ising-to-o-n/work/continuity/charge-face.md)得 $\lambda_2/\lambda_0<(\lambda_1/\lambda_0)^2$。该处的第 $p$ 荷首值就是这里的 $p$ 阶球谐首值。确实，取 $z=X+\mathrm iY$，$z_o^p$ 层读数在第 $p$ 荷的角 Fourier 展开中只有一个非负非零分量，由[首向量的严格正系数](../../../ising-to-o-n/work/continuity/charge-sum.md)知与第 $p$ 荷首态不正交。$z_o^p$ 本身是 $p$ 阶球谐，且每一份该阶球谐都含第 $p$ 荷，故两种首值相等。
