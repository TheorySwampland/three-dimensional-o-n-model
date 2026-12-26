# 闭合微小转角与大特征值

**研究推导，待复核。** 对[终点高斯输运](../centerstep/complex.md)，允许在内部任意读数方向之间作不改端权的微小转动。给出两种使用方式。一种保留两条大主方向相遇的代价。另一种把物理方向与不影响点场的高斯方向配对，恰好读出[双向导数代价](../centerstep/stiffness.md)，但同时也付出这个量的一阶变分项。

## 固定反对称矩阵

以 $x,y=T(x)$ 记两端配对，$U=DT$，$\delta=x-y$。令 $F_b$ 是[$bb$ 图的终点对数配分](../centerstep/fourth.md#终点条件分布的变分)，即两边缘相对于标准高斯的密度分别正比于 $\exp F_b$。置
$$
     m=\nabla F_0(x)-\nabla F_1(y),\qquad
     B=\nabla^2F_0(x)+\nabla^2F_1(y)\succeq0 .
$$
这里用局部有界的真实信号，混合高斯密度在全欧氏空间严格正且光滑，两端二阶矩有限。如[反向凸输运](../../../ising-to-o-n/work/xy-cft/exit/monge.md#收缩及其逆)，可用 [Cordero-Erausquin 与 Figalli 定理 1](https://people.math.ethz.ch/~afigalli/papers-pdf/Regularity-of-monotone-transport-maps-between-unbounded-domains.pdf#page=2) 得到凸梯度的光滑微分同胚正则性。对反向也用同一条，其前提不要求两读数密度为对数凹。因而[导数代价 (2)](../centerstep/stiffness.md#导数的含义)中可去掉两项奇异测度。以下积分代价均按有限图计算；不要求正则性常数在体积极限一致。

对任意确定性实反对称矩阵 $A$，定义
$$
   \mathcal K_A(U)
      =\operatorname{Tr}(A^{\mathsf T} U A U+
                  A^{\mathsf T} U^{-1}A U^{-1}-2 A^{\mathsf T} A).
$$
在 $U$ 的特征基上写特征值为 $\lambda_i>0$，则
$$
      \mathcal K_A(U)=\sum_{ij}|A_{ij}|^2
            [\lambda_i\lambda_j+(\lambda_i\lambda_j)^{-1}-2]\ge0 .
$$
有
$$
       \boxed{\qquad
        \mathbb E[\mathcal K_A(U)+(A\delta)^{\mathsf T}B(A\delta)]
                      \le 2\mathbb E\,m\cdot A^{\mathsf T}A\delta .
             \qquad}                                                \tag{1}
$$

事实上，在[中点公式 (1)](cayley.md#中点坐标)取 $R=\exp(t A)$。两个候选
$(x+y\pm R\delta)/2$ 仍分别放在 $00,11$ 图，不交换端权，故[变换不等式 (3)](../centerstep/complex.md#变量替换的正则性)左边没有交比项。高斯平方和消去。按 $t$ 和 $-t$ 平均，右边除以 $t^2$ 后极限为
$$
       \tfrac14\mathbb E\,m\cdot A^{\mathsf T}A\delta
        -\tfrac18\mathbb E(A\delta)^{\mathsf T}B(A\delta).
$$
固定图时两份物理信号有界，故可用二阶 Taylor 及二阶矩支配。左边的非负 Jacobian 增量逐样本除以 $t^2$ 后趋于 $\mathcal K_A(U)/8$，由[精确式 (4)](cayley.md#保留极端特征值)中 $L$ 的一阶项得到。Fatou 即给 (1)。不必先假设 $U$ 有二阶矩。

设 $A$ 只用不接触端层的边，且 $\|A\|_{\rm op}\le1$。由单点对数配分 Hessian 有界及格点有界度，右边至多为 $C\mathbb E|\delta|^2$。例如在某个维数 $k\ge2$ 的内部读数子空间 $P$ 上，对正交基中的每对向量取一次标准平面转动生成元，并把 (1) 相加。记 $U_P=PUP$ 限在该空间，$(U^{-1})_P$ 同理，得到
$$
 \begin{split}
  \mathbb E\big[&
        (\operatorname{Tr} U_P)^2-\operatorname{Tr}(U_P^2)
       +(\operatorname{Tr}(U^{-1})_P)^2
                      -\operatorname{Tr}(((U^{-1})_P)^2)
                         -2k(k-1)\big]\\
      &\le 2(k-1)\mathbb E\,m\cdot P\delta .                       \tag{2}
 \end{split}
$$
对多块互相正交的同维子空间还可相加。式中压缩后再平方，不是平方后再压缩。

## 与不改变点场的方向配对

记 $\mathcal B x$ 为各处点场 $\sqrt\beta\sum_{e\ni i}x_e$，包括端层。两图的 $\ker\mathcal B$ 部分都是独立标准高斯，与其正交补独立。因此平方代价最优配对在该核上是恒等，在其正交补用两边缘的最优配对。直接相加两个空间的平方代价即可看出最优性。特别 $U$ 在该核上恒等且不混合两空间。在三维真边上，取一个单位方格，在其四边交替放同一向量的正负即得核向量。

令 $P$ 是 $\operatorname{ran}\mathcal B^{\mathsf T}$ 中的正交投影。选择 $A$ 将 $P$ 的像等距转到核中相同维数的一个子空间，将后者以负逆转回来，在其余部分为零。若核维数不足，可分块相加，或先给两图添相同的独立标准高斯。则
$$
     \mathcal K_A(U)=2\operatorname{Tr}P(U+U^{-1}-2I),
            \qquad B A\delta=0.
$$
在这个选取下可以算清 (1) 的全部松弛。由[双向分部](../centerstep/stiffness.md#导数的含义)，
$$
 \mathbb E\,m\cdot P\delta
     =\mathbb E|P\delta|^2+\mathbb E\operatorname{Tr}P(U+U^{-1}-2I).
$$
所以若只保留 (1)，右侧还多付 $2\mathbb E|P\delta|^2$。要使等号成立，须把两候选的**核边缘平移代价**取回。确实，给定候选的非核部分，核部分是独立标准高斯按
$\pm(\sin t) A\delta/2$ 平移的条件混合。候选的非核部分分别为
$x+(\cos t-1)P\delta/2$ 及 $y-(\cos t-1)P\delta/2$，这里已投到非核子空间。两者均为对应原变量和另一变量的凸插值，分别单射；这是因为在 $P^\perp$ 上原变量保持，而若在 $P$ 上相遇则与严格单调性矛盾。因此条件混合只有一项。两个核边缘的条件相对熵之和恰为
$(\sin^2 t)\mathbb E|P\delta|^2/4$。取回这一项，除以 $t^2/8$ 后刚好得到等号。由此法可读出大特征方向的全部线性代价，却没有得到新的吸收余量。

## 逐矩阵比较的限制

对固定 $k\ge2$，令 $U$ 的特征值为
$M,M^{-1/3},\dots,M^{-1/3}$，$M\to\infty$。则对任意反对称 $A$ 有
$$
        \mathcal K_A(U)\le C M^{2/3}\|A\|_{\rm HS}^2,
            \qquad \operatorname{Tr}(U+U^{-1}-2I)\ge M-2 .
$$
因为 $A$ 在特征基上对角为零，任何两个不同特征值指标的乘积只能是 $M^{2/3}$ 或 $M^{-2/3}$。这只排除从任意正定矩阵自身的微小旋转作统一线性比较。它没有在真实图上实现这种导数。
