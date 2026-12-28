# 在参数移动的有限阶上分解单位置转移

**研究推导，待复核。** 固定[正驻定报告](stationary.md)的参数 $z$、任意有限次数 $N$ 和该处[归一到固定柱](../extended/homolog.md#归一到固定柱)的形式图 $w(y),\mathcal Q(y),R(y)=y+\mathcal F(y)$。$y$ 表相对 $p_z$ 的柱坐标增量。所有式子在 $\mathscr A=\mathbb C[y]/(y)^{N+1}$ 中逐阶读取，$R^{-1}$ 指形式逆。写 $A=DR(0)$。其本征值趋于一，且矩阵本身在所用基中趋于单位。对 $\mathscr A$ 值测试 $F(y)$ 定义
$$
      \mathcal V F(y)=\mathscr L(w(R^{-1}y)) F(R^{-1}y),\qquad
                              \tau c=c\circ R^{-1} .
$$
$\mathscr L$ 是势扰动后的[反向后验](../relative/graded.md)。一步先在参数 $R^{-1}y$ 给粗字母平均，在输出以 $y$ 作参数。因此
$$
     \mathcal V(c F)=(\tau c)\mathcal V F,\qquad
     \mathcal Q(y)\mathcal V F(y)
                      =\mathcal Q(R^{-1}y)F(R^{-1}y) .              \tag{1}
$$
下文范数取所有系数的有限和，实矩层权与上页相同。

## 结论

对每个预定的有限高度 $H$，可按[单位置实谱](stationary.md#共同谱尾)将其调大到谱隙内部。存在一组两两相消、与 $\mathcal V$ 对易的投影 $\Pi_\lambda$，$\lambda$ 遍历基点 $H$ 以下的磁能层，满足
$$
    \boxed{\qquad
       \left|\mathcal V^k F-
                  \sum_{\lambda<H}\mathcal V^k\Pi_\lambda F\right|_{p,m}
                   \le C b^{-Hk}|F|_{p',m'} .
           \qquad}                                                 \tag{2}
$$
各像为 $\mathscr A$ 上的自由模，秩为基点磁层的重数。投影与 $\mathscr A$ 的乘法对易。其上 $\mathcal V$ 按复线性算子的本征值均趋于 $b^{-\lambda}$，不要求新算子实对称。限制与内部有限群相容。特别 $\mathcal V^{\pm k}$ 在第 $\lambda$ 簇上可分别按 $C_\epsilon b^{(\mp\lambda+\epsilon)k}$ 计费，$\tau^{\pm k}$ 按 $C_\epsilon b^{\epsilon k}$ 计费，$\epsilon>0$ 可预指定。各处按所需的有限组矩和高度缩小实球。

## 只在严格升次处损失范数

令 $\mathcal V_0$ 的第 $j$ 个对角块为 $\mathcal L_z\otimes \tau_{A,j}$，$\tau_{A,j} c(y)=c(A^{-1}y)$ 在 $j$ 次齐次项上定义。$\mathcal V_+=\mathcal V-\mathcal V_0$ 严格提高次数，按[有限多线性预算](../extended/tempered.md#多线性乘积的预算)在所需的较高输入范数上有界。

在 $|\zeta|\ge b^{-H}$ 域内，除各 $b^{-\lambda}$ 的互离小圆内部，$(\zeta-\mathcal V_0)^{-1}$ 有一致估计。对低带用有限矩阵逆；余项因上游谱尾可以把 $H$ 放大一点仍不过下一根，按 $\zeta^{-1}$ 的级数一致收敛。记此逆为 $B$，则
$$
                 (\zeta-\mathcal V)^{-1}
                       =B\sum_{i=0}^N(\mathcal V_+ B)^i .
$$
只有有限多个输入空间的要求。对大 $\zeta$ 按对角幂及次数比较，Laurent 系数给 $\mathcal V^k$。用各小圆积分定义投影，剩余圆周取 $|\zeta|=b^{-H}$，便是 (2)。投影恒等式按双逆公式在互相略错开的圆上积分即可。所有涉及复合的关系都先对更高的有限输入范数计算，各次出现的逆只用一次上页估计。若只为给有限多个矩和权，不须把算子当成一个固定 Banach 空间上的有界算子。

在各次对角块，每份投影恰为第 $\lambda$ 簇的原谱投影乘该次参数空间的单位。矩阵值 $A$ 带来的分裂全在同一小圆内。故其像维数为簇重数乘 $\dim\mathscr A$，按逐次消元即知，且对角像的基可先嵌入旧空间再作新投影。所得基及逆系数有共同上盖。在这个基上，正逆幂估计可用同一圆上的有限维积分，或固定维数的三角矩阵幂界。

## 乘标量系数不改变分簇

乘法映射 $\mathscr A\otimes\operatorname{im}\Pi_\lambda\to\mathscr A$ 值测试由 (1) 把 $\tau\otimes\mathcal V$ 交织到 $\mathcal V$。左端谱全部仍在 $\lambda$ 小圆，故乘积仍落在该像。对余项，$\mathcal V^k(cF)=(\tau^k c)\mathcal V^k F$。若 $F$ 没有低带，右边只多 $b^{\epsilon k}$。按 (2) 后在每份有限簇用逆幂，先取 $\epsilon$ 小于截止空隙的四分之一，即知乘积仍没有低带。因此投影对系数是线性的。对每个基点簇，只须取零次簇的一组基的投影，再乘各次参数单项式，按上节的对角块这些向量构成基，证得自由性。所得截到任意更低次数仍是同样构造。

特别在第一色奇、第二色偶且空间立方不变的第一磁层，模秩为一。取相应第二色为它的内部群像，记两列为 $e^1,e^2$。取一份固定有限柱向量 $m=(m^1,m^2)$，与首磁层按同一群变换，在基点该层系数非零，令 $e^i=\Pi_\Delta m^i$。由上述自由性，存在同一 $\alpha(y)$，使
$$
                   \mathcal V e^i=\alpha e^i,\qquad
                   \alpha(0)=b^{-\Delta_z}.
$$
$\Delta_z$ 为该处的最低磁维数。$m$ 可在一份固定有限柱空间内变化，只须系数有界且首项一致离零。
