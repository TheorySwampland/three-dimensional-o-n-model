# 随机读取角度的似然只剩二次项

沿用[稀疏真实钉扎的整表估计](trace.md)的三维临界 XY 自由态和半径列。特别地，
$N=R^3,\ X=X_R,\ X/\sqrt N\to\infty$，$X_s/X\le C_0(s/R)^{3/2}$（$1\le s\le R$），归一磁场的全部子列极限为高斯。令 $\Lambda=RQ\cap\mathbb Z^3$，$Q$ 为固定有界长方体，$G$ 为无限态点积二点在 $\Lambda$ 的限制。各点以 $p_i\le T/X$ 独立抽中，$D_i$ 是指示，$T$ 任意固定。

实际报告 $z_i=e^{\mathrm i\theta_i}$ 在抽中点的真实角度，记 $\mathbb P$ 为指示和报告的联合律。$\mathbb P_0$ 使用相同抽签，将各角换成独立圆周均匀量。置
$$
 \begin{gathered}
 P=\operatorname{diag}(p_i),\qquad K_a=(I+a G P)^{-1}G,\qquad
 C=P^{1/2} G P^{1/2},\quad B=P^{1/2} K_1 P^{1/2}=C(I+C)^{-1},\\
       c_R=-\log\det(I-B)-\operatorname{tr} B .
 \end{gathered}
$$

**定理。** 在真实联合律下有
$$
 \boxed{\quad
 \log\frac{d\mathbb P}{d\mathbb P_0}
   =\sum_{\substack{i,j\in\Lambda\\ i\ne j}}
         D_iD_j(K_1)_{ij}\cos(\theta_i-\theta_j)
                         -c_R+o_{L^1(\mathbb P)}(1).
       \quad}                                                       \tag{1}
$$
和式按有序对取。$c_R$ 可随 $R$ 发散。$K_a$ 用抽中概率表而非实际抽中的子矩阵。证明通过揭示时间消去所有中间核。处理给定抽中集合后的归一化见[随机子图](subgraph.md)。

## 顺序揭示

给每个抽中点独立赋 $[0,1]$ 上的均匀时间。参数为 $a$ 时，已知全部早于 $a$ 的报告，其余只知道尚未到达。记已知标记乘自旋的复向量为 $Z_a$，未到达处填零。历程在两律下的似然比与最终资料的一样，因给定最终资料后时间律相同。未到达点的强度为 $p_i/(1-a p_i)$。给定此前的全部历史，实际看到的报告恰是概率表 $a p_i$ 的真实钉扎，历史时刻本身不再提供角度信息。定义
$$
          M(a)=K_a Z_a,\qquad m_i(a)=\mathbb E[z_i\mid\text{此前历史}].
$$
由[整表估计 (2)](trace.md)有
$$
                 X^{-1}\sum_i\mathbb E|m_i(a)-M_i(a)|^2=o(1) .       \tag{2}
$$
这里和下文的一致性包括 $0\le a\le1$。为说明 (2) 的近似，真实的线性预测向量为
$$
        (I+a G P (I-aP)^{-1})^{-1}G(I-aP)^{-1}Z_a .
$$
由 $\|G\|_{\rm op}\le C X$ 和 $\|aP(I-aP)^{-1}-aP\|\le C_T/X^2$，与 $K_a Z_a$ 的系数矩阵相差 $O(1)$，使用逆差恒等式以及 $(I+G D)^{-1}G\le G$（$D\ge0$）即可。因 $\mathbb E\|Z_a\|^2\le C N/X$，归一化后追加 $O(N/X^2)=o(1)$。

在未到达的点，另有
$$
 \sum_i p_i\,\mathbb E\left[
      \sum_{k\ge2}\left|\mathbb E[z_i^k\mid\text{此前历史}]\right|^2
                                  \,;\ i\text{ 未到达}\right]=o(1).   \tag{3}
$$
事实上在这些点，[单点恒等式](local.md)可把 $z_i^k$ 条件均值换成 $g_{i,k}$ 的条件均值。该局部读数的最佳一次线性预测为零，由共同旋转即可。用[整表证明](trace.md#条件高斯近似)中 $b_0=0$ 时对整个增广表的 $\Delta(1)=o(1)$，就得 $k\le\lceil R\rceil$ 的和，余下用阶乘尾。

## 线性预测的四次和

记 $\zeta=(X/N)\log(2R)$。由逐壳估计和逆差恒等式，
$$
 \begin{aligned}
   \sup_i \sum_j |(K_a)_{ij}|^2&\le C X\zeta,\qquad
   \sup_{i,j}|(K_a)_{ij}-G_{ij}|\le C\zeta,\qquad
   \sup_i\sum_j |(K_a)_{ij}|^4\le C .
 \end{aligned}                                                       \tag{4}
$$
第一项用 $K_a=G(I-aP K_a)$，第二项用两行的平方和，第三项用 $\sum G^4<\infty$ 和 $N\zeta^4=O(1)$。

给定自旋，将 $Z_a$ 的指示换成其均值再加独立中心化项。在一行上，中心化和的四阶矩至多
$$
         C\left(\sum_j p_j |(K_a)_{ij}|^2\right)^2
                          +C\sum_j p_j|(K_a)_{ij}|^4 .
$$
均值部分是系数为 $a p_j (K_a)_{ij}$ 的自旋读数，用绝对值系数的[复 Wick 界](../../sector/matching.md)和 $\|G\|\le C X$，四阶矩至多 $C\zeta^2$。故
$$
      \sum_i p_i\mathbb E|M_i(a)|^4
          \le C (N/X)(\zeta^2+1/X)=o(1).                             \tag{5}
$$

## 顺序报告的替代律

保留原来的抽签和到达时间，给定当前历史，若第 $i$ 点到达，改按以下密度报告，
$$
     q_{i,a}(z)=\exp\{2\Re(\bar z M_i(a))\}/I_0(2|M_i(a)|)
$$
相对于圆周均匀律。$I_0$ 表示零阶第一类修正 Bessel 函数。记这份顺序律为 $\mathbb Q$。每次真实密度 $p_{i,a}$ 的上确界有一致界，因为未到达的点只受原模型单点条件作用。则
$$
 D(p_{i,a}\Vert q_{i,a})
   \le C\left(|M_i(a)|^4+|m_i(a)-M_i(a)|^2
                    +\sum_{k\ge2}|\mathbb E[z_i^k\mid\text{历史}]|^2\right).
$$
当 $|M_i(a)|\le1$，替代密度有一致正下界，且与 $1+2\Re(\bar z M_i(a))$ 在上确界下相差 $O(|M_i(a)|^2)$。用平方密度差和 Parseval 即可。超过一时用 $C(1+|M_i(a)|)$ 控制熵。按相对熵的链式法则乘到达强度并积分，由 (2)、(3)、(5)，
$$
                 D(\mathbb P\Vert\mathbb Q)=o(1)
$$
在含到达时间的联合律上成立。这也给
$\log(d\mathbb P/d\mathbb Q)=o_{L^1(\mathbb P)}(1)$，因负部积分至多为总变差，后者由 Pinsker 控制。

## 求和

令 $\tau_i$ 为实际到达时间。由
$\log I_0(2|v|)=|v|^2+O(|v|^4)$（大于一时用粗界），可用 (5) 将 $\log(d\mathbb Q/d\mathbb P_0)$ 写成
$$
 \sum_{i:D_i=1}\left[2\Re(\bar z_i M_i(\tau_i))
                              -|M_i(\tau_i)|^2\right]+o_{L^1(\mathbb P)}(1).
                                                                    \tag{6}
$$
其中第二项之和还可换成
$$
                        \int_0^1 M(a)^*P M(a)\,da .
$$
确实减去带强度的补偿后得到鞅，二阶矩由强度乘 $|M_i(a)|^4$ 的和积分控制，按 (5) 趋零。再以 $p_i$ 替换未到达指示乘 $p_i/(1-a p_i)$，误差的平均由 Cauchy–Schwarz、(5) 及 $\sum p_i^2=O(N/X^2)=o(1)$ 控制。

另一方面，$K_a'=-K_a P K_a$。$Z_a^*K_a Z_a$ 在两次到达之间的导数为 $-M(a)^* P M(a)$，每次到达的增量为 $2\Re(\bar z_i M_i(\tau_i))+(K_{\tau_i})_{ii}$。从而 (6) 等于
$$
                 Z_1^*K_1Z_1-\sum_{i:D_i=1}(K_{\tau_i})_{ii}
                          +o_{L^1(\mathbb P)}(1).
$$
将 $Z_1^*K_1Z_1$ 的对角取出，与后面的和合并。各点独立，所得差的方差由 (4) 至多为 $C\sum_i p_i\zeta^2=o(1)$。其均值为
$$
      \operatorname{tr}(P K_1)-\int_0^1\operatorname{tr}(P K_a)\,da
                =\operatorname{tr}B-\log\det(I+C)=-c_R .
$$
于是 (1) 成立。
