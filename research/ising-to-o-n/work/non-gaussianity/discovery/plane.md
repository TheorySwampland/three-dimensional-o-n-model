# 从磁端向前逐面读取振幅

**研究推导，待复核。** 三维临界零场，取[周期磁化率端点](../../continuity/endpoint.md)的全格态，$N=3,4$。同样的估计也适用于自由临界 XY。本文不假设 W。把[无序对的正性](gap.md)用于测量过程中各点的协方差，再利用**只从同一侧预报尚未读到的格点**。这避免了对随机后验作空间反射。

## 一侧的下界

沿用[两块振幅](../symmetric/projection.md)的规范。每块一或二维，维数 $d,e$，单实色 $X,Y$ 不带 $\sqrt2$，$q_i$ 是第一块平方振幅减 $d/N$。设磁窗 $f\ge0$ 有限支撑于 $\{x_1\le0\}$，$\mathbb E X_f^2=1$。写
$$
        F=d X_f^2,\qquad G=-eY_f^2,\qquad
         D=\operatorname{Cov}(F,G)=de(1-\mathbb E X_f^4/3),
        \qquad h_i=\operatorname{Cov}(F,q_i)=\operatorname{Cov}(G,q_i).
$$
$F,G$ 直接用物理自旋，沿途可在计算含振幅的矩时换成各自的条件均值。取
$I\subseteq[1,R]\times[-R,R]^2$ 上任意一批点，$R\ge2$，假设
$$
                   h_i\ge a>0\quad (i\in I),\qquad a\le 1/R .
$$
令 $\Lambda=\log(2/a)$。则
$$
         \boxed{\qquad D\ \gtrsim\
                         \frac{|I| a^3}{\Lambda^{9/2}\log(2R)} .\qquad} \tag{1}
$$
常数与 $f,R,I,a$ 无关。以下还给出保留实际张量核的版本。

## 一枚新点的预测

把 $I$ 按第一坐标 $k$ 递增分面，$J=I_k$。只在当前面作一段[带可预测速率的报告](../symmetric/adaptive.md#振幅和旋转)，再到下一面。当前时刻的条件均值及协方差记作 $\mathbb E_s,\operatorname{Cov}_s$，横跨不同面时 $s$ 按顺序计时。给定记录后，似然是已读各点的单点正权之积。设 $P=F$ 或 $G$，置
$$
     c_i^P=\operatorname{Cov}_s(P,q_i),\quad
     C_{ij}=\operatorname{Cov}_s(q_i,q_j),\quad
     \kappa_{ij}^P=\mathbb E_s[(P-\widehat P)(q_i-\widehat q_i)
                                               (q_j-\widehat q_j)].
$$
对所有这些后验，$c_i^P,C_{ij},\operatorname{Cov}_s(F,G)$ 均非负。事实上给定整份振幅后角变量分块独立，$F,G$ 的两个条件均值都递增，见[振幅格条件](../../os/vector/cluster.md#振幅单调差与正链权)。这些符号只涉及有限支撑实际读数和有限多个振幅因子，故在全格态成立。

设 $i_1\ge k$，写 $l=i_1-k$。取当前后验的两份独立副本，$\Delta P=P-P'$，$\Delta q_i=q_i-q'_i$。给定记录后，再只给出到当前为止各个已启用位置的无序对 $\{q_j,q'_j\}$，包括当前面，记这份资料为 $\mathcal U$。令
$$
              Z_i=\tfrac12\mathbb E_s[\Delta P\,\Delta q_i\mid\mathcal U].
$$
有
$$
 Z_i\ge0,\qquad \mathbb E_s Z_i=c_i^P,\qquad
       \kappa_{ij}^P=\mathbb E_s[Z_i(q_j+q_j'-2\widehat q_j)]
                                               \quad(j\in J),       \tag{2}
$$
$$
      \|Z_i\|_p\ \lesssim\ p^{7/2}/(1+l),\qquad p\ge2 .              \tag{3}
$$
(3) 的范数同时对报告与两份后验积分。证明首个符号时先在有限图上给定**全部**无序对。给定两份有序振幅后，$\Delta P$ 的角平均是交换符号的递增奇函数，$\Delta q_i$ 也是。两份单点倾斜之积不依赖交换，故[符号格条件](gap.md#一张非负密度)仍给出非负条件均值。再少给资料即可。对固定记录，检验 $Z_i$ 非负只须乘所选有限无序对的非负连续函数，再对两份后验积分。因此可取热力学极限，随后按记录积分。(2) 其余等式由独立副本直接展开，$q_j+q_j'$ 可从无序对读取。

为证 (3)，将 $\mathcal U$ 放大为两份**有序的真实自旋过去** $\{x_1\le k\}$。$P,P'$ 已知，且每份的似然只用过去，故 $\Delta q_i$ 中的两份读数可分别换成原图无报告时的过去预测
$$
           U_i=\mathbb E[q_i\mid s_x,\ x_1\le k].
$$
若 $l=0$，直接用 $q_i$。若 $l\ge1$，由[整层 Markov 性](../../ising-ii/plane.md)与[三方向单点预测 (1)](../../large-charge/pointprediction.md#结论)，$\|U_i\|_{2p}\lesssim p^{5/2}/(1+l)$。这里普通二点平方在半径 $l$ 的盒上求和至多 $C l$，由[临界二点上界](../../continuity/endpoint.md#定理)。两份后验各自按记录还原后，边缘正是原图。$P$ 的 $2p$ 阶范数至多 $C p$，由[同轴矩上界](../amplitude/tilt.md#一根外腿的高阶相对估计)。故 Jensen 和 Hölder 给出 (3)。这里没有将带有共同记录的两份副本在去条件后当成独立的。

## 同时控制当前面的线性读数

取本面速率
$$
       \lambda_j=
           \frac1{1+\sum_{v\in J} C_{jv}+ (c_j^F+c_j^G)/h_j},
                    \qquad j\in J .                                 \tag{4}
$$
面外速率为零，每一面读相同的时长 $T$。有限多个信号和物理读数有界，可用[自适应报告](../symmetric/adaptive.md#振幅和旋转)的构造。实际观察为 $dO_j=\lambda_j q_j\,ds+\sqrt{\lambda_j}\,dW_j^0$。创新公式给出
$$
       dc_i^P=\sum_{j\in J}\sqrt{\lambda_j}\kappa_{ij}^P\,dW_j
                          -\sum_{j\in J} C_{ij}\lambda_j c_j^P\,ds .  \tag{5}
$$
$C_{ij}$ 也有非正漂移，故 $\mathbb E C_{ij}\le C_{ij}(0)$ 及 $\mathbb E c_i^P\le h_i$。按[张量二点公式 (2)](../twoplane/amplitude.md#单个共同纪录)和[四腿比较](../../continuity/cut.md)，
$$
                 C_{ij}(0)\lesssim(1+|i-j|)^{-2}.
$$
因此
$$
              \mathbb E(1/\lambda_j)\lesssim\log(2R),               \tag{6}
$$
这里只在一张二维格面上求和。又 $h_j\lesssim 1/j_1$，由过去预测的二次矩及 $P$ 的二次矩即可。故直到读完 $i$ 所在面，(5) 漂移的绝对值积分均值至多
$$
          T\sum_{j\in I} C_{ij}(0) h_j
                    \lesssim T \log^2(2R).                          \tag{7}
$$

关键是用 (2) 将整面上所有创新系数**一起估计**。按正向量 $\lambda^{-1/2}\mathbf1$ 检验，$\|\sqrt\lambda C_{JJ}\sqrt\lambda\|_{\rm op}\le1$。故对任一单位向量 $x$，$\sum x_j\sqrt{\lambda_j}(q_j+q'_j-2\widehat q_j)$ 的后验二次矩至多二。由 (2)，
$$
                 \sum_{j\in J}\lambda_j(\kappa_{ij}^P)^2
                            \le 2\mathbb E_s Z_i^2 .                 \tag{8}
$$
按 (2) 的非负性有 $\mathbb E|Z_i|\le h_i$。取 $p=3+\Lambda$，由 (3) 插值，
$$
     \mathbb E Z_i^2\le
               h_i^{1-1/(p-1)}
             \left(\frac{C p^{7/2}}{1+l}\right)^{1+1/(p-1)}
                 \lesssim h_i\frac{\Lambda^{7/2}}{1+l}.
$$
这里 $h_i\ge a$。因此直到读完第 $i_1$ 面，(5) 的鞅部分二次矩至多
$$
                         C T h_i\Lambda^{9/2}.                        \tag{9}
$$
此处只对各个距离求和，没有再乘单面面积。

## 两块在读到本点时还有共同响应

取 $T=c a\Lambda^{-9/2}$，固定 $c>0$ 充分小。由 (7)、(9)，在读到 $i$ 所在面的任意确定时刻，
$$
        \Pr\{c_i^F\ge h_i/2,\ c_i^G\ge h_i/2\}\ge 1/2 .
$$
(6) 与 Cauchy 给出 $\mathbb E[\lambda_i c_i^F c_i^G]\gtrsim h_i^2/\log(2R)$。最后，两个后验均值的创新协变差积分满足
$$
   D\ \ge\
      \sum_k\int_{\text{第 }k\text{ 面}}
           \mathbb E\sum_{i\in I_k}\lambda_i c_i^F c_i^G\,ds
     \ \gtrsim\  \frac{T\sum_{i\in I}h_i^2}{\log(2R)} .
$$
首步就是全协方差公式，最终后验仍有非负协方差。得到 (1)。

## 保留实际张量核

置 $K(x)=\mathbb E[z_x^2\bar z_0^2]$，$z=X+\mathrm iY$。写
$$
 U_l(p)=\|\mathbb E[q_{le_1}\mid s_x,\ x_1\le0]\|_p,\qquad
     H_R=1+\sum_{j=1}^{3R} j K(je_1).
$$
同一证明中，把 (4) 里最后一项改用 $(c_j^F+c_j^G)/a$，并假设 $a\le h_i\le C_0 a$。则对 $p\ge3$，
$$
 D\ \gtrsim_{C_0}\
       \frac{\sum_{i\in I} h_i^2}{H_R}
       \min\left\{ \frac1{R H_R},\
          \frac{a}{\displaystyle
            \sum_{l=0}^{R}\big(C p\, U_l(2p)\big)^{1+1/(p-1)}
                                               a^{-1/(p-1)}}\right\}. \tag{10}
$$
确实每面 $C$ 行和的均值至多 $C H_R$，总漂移改付 $C T a R H_R$，其余直接用 (3) 证明里的真实范数。对于固定 $p$ 可用[荷二自身的预测 (3)](../../large-charge/tensorhardy.md#结论)估计 $U_l(2p)$。本文的 $C_0$ 只影响常数。

(8) 中用到的正密度在[二荷纪录的应用](front.md)还会保留一侧投影。这一步与把真空和有根的重叠分别估计不同，所得费用由**从已读侧预测单点的矩**决定。
