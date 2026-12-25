# 从有限种线性磁窗的预测误差到位移得分

**研究推导，待复核。** 本页与[非零性推论](detect.md)合用。把[平滑信号的得分梯度判据](../../ising-iii/plateau/criterion.md)改成固定网格上的几个线性预测。每个位置只观测一个双分量窗。所有得分只在真实报告律中比较。以下分析不需要条件 Markov 分隔、任意指定外部或错配报告。

## 观测和唯一的估计

设平稳双分量磁场 $\Phi$ 有紧支窗的全矩界，固定紧集内用上确界控制每个固定阶的矩，平移不变。稍后只在刚性消去时用转动及维数 $\Delta$ 的伸缩协变。取实 $\kappa\in C_c^\infty(\mathbb R^3)$。固定有限组实窗
$$
  \mathcal L=\{\kappa\}\cup
  \left\{-\partial_k(x^\alpha\kappa)
         +\tfrac\Delta3 (\partial_k x^\alpha)\kappa:
         1\le k\le3,\quad |\alpha|\le 8\right\}.
$$
可将每个和式的两项分开测，以便不依赖 $\Delta$。对 $j\in\mathbb Z^3$，记 $H_j(f)=\Phi(f(\cdot-j))$，
$$
  X_j=H_j(\kappa),\qquad Y_j=X_j+W_j ,
$$
其中 $W_j$ 为独立标准二维高斯，与磁场独立。$P_D$ 表示给定 $Y_j,j\in D$ 的条件期望，$P$ 用整个网格。记 $B_R(i)=\{j:|j-i|\le R\}$。只用以下一个条件
$$
   \eta(R):=\max_{f\in\mathcal L}
        \|(P-P_{B_R(0)}) H_0(f)\|_2
       \le C (1+R)^{-p},\qquad p>8.
   \tag{1}
$$
只在二进 $R$ 要求也够。平移不变使根可选为任一格点。该速率尚未在 XY 证明。不能只用 $\eta(R)\to0$，后者由条件期望鞅收敛自动成立。

## 报告微分

用大写下标 $I=(i,b),J=(j,d)$ 表示单个实坐标。写 $\partial_I=\partial/\partial Y_I$。固定磁读数 $H$ 与噪声独立，有限 $D$ 的高斯似然给
$$
   \partial_I P_D H=P_D(H X_I)-(P_D H)(P_D X_I)
                 \quad(i\in D).
   \tag{2}
$$
$i\notin D$ 时导数为零。任意固定阶导数都是此类条件矩的有限多项式。若 $H$ 是一个固定窗形状的平移或固定数目此类读数之积，则这些导数的每个固定矩由条件 Jensen 和 Hölder 一致控制，与 $D$、坐标位置无关。穷竭 $D$ 时逐项在每个有限 $L^q$ 收敛，因而 $P$ 上的这些导数也有定义。可以在联合律中固定磁场，只对相应 $W_I$ 作弱微分，高斯分部积分验证极限。对报告函数，$L^2$ 伴随的公式是
$$
    \partial_{J,D}^* F=(Y_J-P_D X_J)F-\partial_J F
$$
以及相应的 $\partial_J^*$。第一式对 $j\in D$、$D$ 可测的 $F$ 使用。

给每个观测信号一个实变分 $U_J$，是磁场的函数。有限个非零变分的得分为
$S_D(U)=P_D\sum_{j\in D,d} W_J U_J$。对 $i\in D$ 有
$$
\begin{split}
  \partial_I S_D(U)&=\sum_{j\in D,d} Z_{IJ,D}(U_J),\\
  Z_{IJ,D}(H)&=\delta_{IJ} P_D H
      -(\partial_I P_D X_J)P_D H
      +\partial_{J,D}^*\partial_I P_D H .
\end{split}
    \tag{3}
$$
因为单个得分是 $\partial_{J,D}^*P_D U_J$。全网格的 $Z_{IJ}$ 用相同公式。

## 导数的插值

固定任意 $8<p'<p$。对 $H$ 为 $H_j(f)$ 的一个分量，$f\in\mathcal L$，下述界只要将 $p'$ 预先留出任意小余量就同时成立。取 $D\supset B_L(j)$，允许 $D$ 为全网格。$P_D H-P_{B_L(j)}H$ 的二阶范数至多 $\eta(L)$。它的任意指定至多二阶报告偏导数在某个 $2+\epsilon$ 阶范数中有 $C(1+L)^{-p'}$ 上界。这里 $\epsilon>0$ 可以取得足够小，且允许同时控制固定数目的乘积所需的 Hölder 余量。

具体地，对该差 $A$，在至多两个高斯坐标上用阶数 $k$ 的有限差商，步长 $0<b\le1$。由平移这些高斯变量后的密度比在任意固定阶可积，对 $q'>q\ge2$ 和 $m=0,1,2$ 有
$$
   \|\partial^m A\|_q
      \le C_{k,q,q'}\left(b^{-m}\|A\|_{q'}+b^{k-m}\right),\qquad k>m.
$$
这是对 $A$ 作 $k-1$ 次 Taylor 插值再估计积分余项，余项用上述高阶导数界。先在有限报告上推导即可。取 $q',q$ 充分接近二，再由任意高矩与二阶矩插值，$\|A\|_{q'}$ 可取 $\eta(L)$ 的任意接近一次的幂。优化 $b$ 时 $k$ 充分大只损失任意小幂。从而对 $i\ne j$，在 (3) 中取 $L<|i-j|$ 的固定比例，局部预测的 $\partial_I$ 为零，得
$$
       \|Z_{IJ}(H)\|_{2+\epsilon}
             \le C(1+|i-j|)^{-p'}.
    \tag{4}
$$
若 $D$ 有限而 $B_L(j)\subset D$，相同上界对 $Z_{IJ,D}$ 成立。又当 $j\in B_{R/2}(i)$，
$$
       \|(Z_{IJ}-Z_{IJ,B_R(i)})(H)\|_{2+\epsilon}
              \le C(1+R)^{-p'} .
    \tag{5}
$$
这是对两个预测先分别与 $P_{B_{R/2}(j)}$ 比较，然后对 (3) 展开乘积差。每一项只须让一个差承担小量，其余因子用任意高矩。上述 $\epsilon$ 可统一减小。

## 局部近似及刚性消去

若在根 $i$ 的坐标内，各 $U_J$ 为上述 $H_j(f)$ 各分量的线性组合，系数绝对值和至多 $M(1+|j-i|)$，令
$$
    Z_I(U)=\sum_{j,d} Z_{IJ}(U_J),\qquad
    Z_{I,R}(U)=\sum_{j\in B_{R/2}(i),d} Z_{IJ,B_R(i)}(U_J).
$$
后式只改动观察区域的**内半球**。这使 (5) 可用，并且 (1) 只须测同一个全网报告。由 (4)、(5)
$$
      \boxed{\quad
       \|Z_I(U)-Z_{I,R}(U)\|_{2+\epsilon}
                    \le C M R^{-\beta},\qquad \beta=p'-4>4 .
             \quad}
     \tag{6}
$$
事实上半径 $R$ 的格点数为 $O(R^3)$，系数另付一幂，远处用倍增和。若只比较 $R$ 和 $2R$ 两个近似，只须在 $B_R(i)$ 的速度系数有此界，可把外面全部置零。

对速度 $q$ 令
$$
    U_j(q)=\Phi\left(-\operatorname{div}(q\kappa(\cdot-j))+
                \tfrac\Delta3(\operatorname{div}q)\kappa(\cdot-j)\right).
$$
若 $q(x)=b+Mx$，$M$ 为反对称矩阵加标量矩阵，则
$$
                     Z_I(U(q))=0 .
      \tag{7}
$$
证明需要全网格与有限格块的区别。每个有限 $D$ 的 $S_D(U(q))=0$，因磁场的相似变换不改数据律。不可把 (6) 中的内半球变分直接认作零。对固定有界光滑报告柱函数 $F$，取 $D=B_R(i)$ 包含它的坐标。由分部积分，
$$
  \sum_{j\in D,d} E[Z_{IJ}(U_J(q))F]
      = E\left[\left(\sum_{j\in D,d} W_J U_J(q)\right)\partial_I^*F\right].
$$
将 $\partial_I^*$ 换成 $\partial_{I,D}^*$ 后右侧为零。误差至多 $C_{q,F,i} R^{5/2}\eta(R)$，因为条件于磁场的平方和给 $\|\sum W_J U_J\|_2\le C_{q,i} R^{5/2}$。由 (4) 左侧绝对可和，送 $R\to\infty$ 再用柱函数稠密性即得 (7)。

## 一个格点判据

取任一给出该磁场的格距子列，固定每个 $R$ 和 $L>R$。只需测有限报告，目标为
$$
     \max_{f\in\mathcal L}
       \limsup_{a\to0}
       \big\|(P_{a,B_L}-P_{a,B_R})H_{a,0}(f)\big\|_2
          \le C (1+R)^{-p}
          \quad\text{对全部 }L>R .
    \tag{8}
$$
这里每个磁窗按原格距与磁单位求和，报告噪声不变。此项等价于 (1)。有限个磁窗及探针联合收敛并有全矩界。独立标准高斯卷积的报告密度和带探针分子逐点收敛，紧集上一致，分母极限处处为正。远尾用条件 Jensen、第四矩以及报告尾概率控制，故预测二阶矩收敛。用嵌套投影的平方差，先送格距，再让 $L\to\infty$ 即证。也可以只取 $L=2R$，沿二进半径求和恢复 (1)。

这将待证速率压到一个固定平滑探针族在两层报告中的均方差。有限观测的正则性、刚性消去和导数逼近均不再使用全记录之间的先验概率比。
