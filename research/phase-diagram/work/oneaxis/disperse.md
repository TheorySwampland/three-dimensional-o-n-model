# 用逐点分部和随机分块限制有限谱段

**研究推导，待复核。** 在[保留全部真边的导数估计](../centerstep/dissipation.md)下，若四次位移远小于二次位移，则导数的非线性余项若仍占二次量的固定比例，就必须在越来越大的谱值处保留二次量。下面给出显式截断，并在推导中同时处理空间集中和空间分散两种贡献。末节说明其中可直接移到球面图的部分。

## 结论

在同一有限三维格点图上保留两份高斯读数的所有边，包括附属部分。两份图只改动 $O(S)$ 条连接边。写 $x,y=T(x)$ 为平方最优配对，势为 $V_0,V_1$，即读数密度为 $e^{-V_0},e^{-V_1}$。置
$$
 \begin{gathered}
    U=DT,\qquad \delta=x-y,\qquad
    D=U+U^{-1}-2I,\qquad C=(U-I)(U+I)^{-1},
                        \qquad F=C^2=D(4I+D)^{-1},\\
    X=S+\mathbb E\sum_e|\delta_e|^2,\qquad
    Y=S+\mathbb E\sum_e|\delta_e|^4 .
 \end{gathered}
$$
这里 $S\ge1$，$e$ 为边，矩阵则按边的实坐标编号。对 $M\ge1$，有
$$
   \boxed{\qquad
     \mathbb E\operatorname{Tr}
          \big[\mathbf1_{D\le M}\min(D^2,D)\big]
             \ \le\ C_{\beta,N} \min\{X,\ M^{3/5} X^{4/5}Y^{1/5}\}.
          \qquad}                                                    \tag{1}
$$
例如 $Y/X\to0$ 时，任何 $M=o((X/Y)^{1/3})$ 所截到的这部分余项都是 $o(X)$。这里 $D$ 是矩阵，为[连续插值](../centerstep/arc.md)中 $B$ 记法的四倍。此处仅用这种代数对应，不把两种不同输运的特征值作比较。

## 每行的二次量

令 $L$ 为源律下的对称输运扩散，$\Gamma(f,g)=(\nabla f)^{\mathsf T}U^{-1}\nabla g$，$\Gamma(f)=\Gamma(f,f)$。下文只用
$$
 \begin{gathered}
   L\delta=\nabla V_0(x)-\nabla V_1(y)=:A,\qquad
          \Gamma(\delta_i,\delta_j)=D_{ij},\\
   \mathbb E\operatorname{Tr}D+
             \mathbb E\sum_{i,j}\Gamma(C_{ij})\le C_{\beta,N} X.
                                                                    \tag{2}
 \end{gathered}
$$
前一行由 $Lx=-\nabla V_1(y), Ly=-\nabla V_0(x)$，以及
$(I-U)U^{-1}(I-U)=D$。后一行使用[导数耗散](../centerstep/dissipation.md)。各读数上的位移一致有界。除被改连接边的固定邻域外，$A_i$ 的绝对值至多为相邻有限个 $|\delta_j|$ 的常数倍，来自单点后验均值的有界导数。邻域内还有有界的常数项，故 $\mathbb E\sum_i|A_i|^4\le C Y$。

先用 $\delta_i^3$ 测 $L\delta_i$ 并求和，
$$
             \sum_i\mathbb E[\delta_i^2 D_{ii}]
                     =-\tfrac13\sum_i\mathbb E[\delta_i^3 A_i]
                     \le C Y.
$$
再令 $f_i=\sqrt{F_{ii}}$，即 $C$ 第 $i$ 行的欧氏范数。可先用
$\sqrt{F_{ii}+\epsilon^2}-\epsilon$，故
$\sum_i\Gamma(f_i)\le\sum_{ij}\Gamma(C_{ij})$。以 $f_i\delta_i$ 测 $L\delta_i$ 得
$$
 \begin{split}
    \sum_i\mathbb E f_i D_{ii}
       &=-\sum_i\mathbb E f_i\delta_i A_i
                  -\sum_i\mathbb E\delta_i\Gamma(f_i,\delta_i)\\
       &\le
          \left(\mathbb E\operatorname{Tr}F\,
                     \mathbb E\sum_i\delta_i^2 A_i^2\right)^{1/2}
          +\left(\mathbb E\sum_i\delta_i^2 D_{ii}\,
                     \mathbb E\sum_i\Gamma(f_i)\right)^{1/2}
        \le C\sqrt{XY}.
 \end{split}                                                        \tag{3}
$$
两次分部可先紧支截断。固定图上 $\mathbb E\operatorname{Tr} U^{-1}$ 有限，测试有界且由 (2) 具有限能量，故可去截断。

## 隔远的行列

每条边以一个事先选定的原格端点为位置，实坐标沿用所在边的位置。令 $\operatorname{dist}$ 为格点最大坐标距离。对每个正整数 $r$，
$$
      \boxed{\quad
        \mathbb E\sum_{\operatorname{dist}(i,j)>r} F_{ij}^2
                                   \le C(X/r+S).
        \quad}                                                       \tag{4}
$$
事实上，以均匀随机的整数平移划分边长 $r$ 的半开立方块，每块独立取一个公平符号，令 $R$ 是每条边各实坐标用所在块符号的对角矩阵。按[中点转动 (2)](cayley.md#不同转角)及 $\|C\|\le1$，
$$
        \mathcal J(C,R)\ge \tfrac12\|RC-CR\|_{\rm HS}^2
                             \ge\tfrac18\|RF-FR\|_{\rm HS}^2 .
$$
将两个交换后的候选仍各放回原图，交比项为零。高斯总平方不变。若某点全部入射边同号，且不接改动边，单点对数配分和也不变。入射边有异号时，给它们的两张读数取共同中点，按相反方向作 Taylor 展开。一次项抵消，故单点损失至多为相接各边 $|\delta_e|^2$ 的常数倍。接改动边的 $O(S)$ 个位置只用位移有界和单点对数配分的 Lipschitz 性，每点至多付常数。由[交比的变量替换](../centerstep/complex.md#变量替换的正则性)得 $\mathbb E\mathcal J$ 的相应上界。按分块再平均，相接边分属不同块的概率至多 $C/r$，而距离大于 $r$ 的两实坐标所在块的符号独立。故得 (4)。

## 谱截断

令 $D'=D\mathbf1_{D\le M}$，$R_M=\mathbb E\operatorname{Tr}F D'$。逐谱有
$$
      \mathbf1_{D\le M}\min(D^2,D)\preceq5 F D',
                 \qquad (D')^2\preceq(M+4)F D'.
$$
以下逐样本分两组指标，$P$ 投至 $F_{ii}>r^{-3}$，$Q=I-P$。由 Hilbert–Schmidt 范数平方的三角估计，
$$
        \operatorname{Tr}F D'\le
              2\operatorname{Tr}(PFP D')+2\operatorname{Tr}(QFQ D').
$$
第一项去掉因子二后至多为
$\sum_{i\in P} D_{ii}\le r^{3/2}\sum_i f_iD_{ii}$。
第二项内，距离不超过 $r$ 的部分按绝对值至多为
$$
 C r^3\sum_{i\in Q} F_{ii}D_{ii}
                         \le C r^{3/2}\sum_i f_iD_{ii}.
$$
此处用正定性，将 $|F_{ij}D'_{ji}|$ 上界成两处对角乘积 $F_{ii}D'_{ii},F_{jj}D'_{jj}$ 的几何平均，再用每点至多 $C r^3$ 个邻近实坐标。其余部分用 (4) 和 Cauchy，故由 (3)，
$$
         R_M\le C r^{3/2}\sqrt{XY}
                      + C\sqrt{(X/r+S)(M+4)R_M}.
$$
吸收一半得 $R_M\le C[r^{3/2}\sqrt{XY}+M X/r+MS]$。如果 $Y\ge X$ 或 $M\ge (X/Y)^{1/3}$，(2) 已足够。否则取
$r=\lceil M^{2/5}(X/Y)^{1/5}\rceil$，三项均至多 $C M^{3/5} X^{4/5}Y^{1/5}$。这就给出 (1)。

## 球面上可以直接使用的部分

在[测地平方配对](geodesic.md)中用每点的切向正交标架作为一块，令 $D=U+U^{-1}-2I$，$F=D(4I+D)^{-1}$，$X=S+\mathbb E\sum_i t_i^2$。由[局部能量 (3)](geodesic.md#分部权的抵消)，$\mathbb E\operatorname{Tr}D\le C X$。对真球面也有 (4)。事实上按同样的随机块交换各点，只在割边支付至多 $C\beta(|d_i|^2+|d_j|^2)$，所有改动边总共至多 $C S$。按[切换任意一部分坐标](../centerstep/sphere.md#切换任意一部分坐标)和[插值 Jacobian](../centerstep/arc.md#两份插值和行列式)，符号切换给出同一个 $\mathcal J(C,R)$，无需大角度 Taylor 估计。故从 (3) 到 (1) 的分组可原样适用。无条件先有把 $\sqrt{XY}$ 换成
$\mathbb E\sum_i \sqrt{\operatorname{Tr}F_{ii}}\,\operatorname{Tr}D_{ii}$ 的分组估计，这里下标为整点切向块。球面上的 (3) 还需相应的导数控制，并未由欧氏读数的 (2) 直接得到。
