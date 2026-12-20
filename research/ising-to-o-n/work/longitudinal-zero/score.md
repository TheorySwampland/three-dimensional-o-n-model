# 中段弱高斯记录上的角分数

在[双轴场的实际柱](../infrared/hodge.md#两个不同平面的整体旋转)上，只记录中段 $B$，每点给一份信噪比为 $t$ 的高斯记录。若 $t\ge C\log n/n$，两段错开变化的角流投到这组记录后，交量仍等于原交量加任意预定逆幂小量。用到的是[实向量场的协方差支配](../continuity/real-wick.md)和[弱记录对标记路的削弱](../continuity/noisy-path.md)。两次高斯分部后，两个不同位置的交量有两个完整的信噪比因子。

## 标记路

先取任意有限铁磁球面图，整数 $N\ge2$。记单位自旋为 $s_i$，边权为 $J_{ij}\ge0$，实场为 $h_i$，全部 $h_i$ 与公共轴 $e_Y$ 垂直且两两内积非负。令 $Y_i=e_Y\cdot s_i,\ K_{ij}=\mathbb E(Y_iY_j)$。只在一个集合 $B$ 上假设
$$
                   |h_i|+\sum_j J_{ij}\le D_* .
$$
取确定的 $t_i\ge0$，支撑在 $B$，并记
$$
       O_i=\sqrt{t_i}\,s_i+Z_i,\qquad
       m_i=\mathbb E[s_i\mid O],\qquad
       C_{ij}=\operatorname{Cov}(s_i,s_j\mid O).
$$
$Z_i$ 独立标准 $N$ 维高斯并与自旋独立。$C_{ij}$ 的行对应 $i$，列对应 $j$。令 $K^\circ_{ij}(O)$ 是在后验场 $h_k+\sqrt{t_k}O_k$ 下的标记路核，则
$$
             \|C_{ij}\|_{\mathrm{op}}
                    \le \min(1,K^\circ_{ij}(O)).
$$

用 $\mathbb P_{ij}$ 表示原模型下一条标记路的概率律，带径向削弱后的终值 $p_k$。它的未归一质量恰为 $K_{ij}$。令
$$
 \begin{aligned}
   H_{ij}(t)&=\mathbb E K^\circ_{ij}(O)\\
     &=K_{ij}\,\mathbb E_{ij}
        \exp\left(-\frac12\sum_k t_k(1-p_k^2)\right).
 \end{aligned}                                                        \tag{1}
$$
零质量时以零解释。此式与[无场公式 (2)](../continuity/noisy-path.md#一条带削弱参数的路)相同，原固定实场在各条路的余图中随 $p_k$ 缩放。只有观测的附加实场使用高斯积分。无观测时标记作用与 $Y$ 分量一致。由末次访问的半径积分，记 $\ell_k=\min(1,t_k)$，则
$$
 (1+t_i)(1+t_j)H_{ij}(t)
       \le C K_{ij}\exp(-c\,d_\ell(i,j)),\qquad i\ne j .               \tag{2}
$$
$d_\ell$ 是只计路内点、每点长度 $\ell_k$ 的最短路长。端点各自最后的积分给 $C/(1+t)$，其它每个不同访问点给 $e^{-c\ell_k}$。改变这些点的末次半径只付 $e^{D_*}$，无观测点不计费。$C,c>0$ 只依赖 $D_*,N$。

## 局部转角

用标准高斯作记录参考概率，$p(O)$ 是记录密度。对实反对称矩阵 $A$，定义
$$
      D_i^A=(A O_i)\cdot\nabla_{O_i},\qquad
      P_i^A=D_i^A\log p=\sqrt{t_i}(A O_i)\cdot m_i,\qquad
      P_f^A=\sum_i f_i P_i^A .
$$
这些量的均值为零。它们是记录律在局部转动下的对数密度导数，$\mathbb E(P_f^A)^2$ 是相应 Fisher 信息。下文 $A,B'$ 是任意两个秩二、算子范数为一的反对称矩阵，$B'$ 不表示记录集。对 $i\ne j$ 有
$$
 \begin{aligned}
 -\mathbb E[P_i^A P_j^{B'}]
  =t_i t_j\,\mathbb E\left[
       (A m_i)^{\mathsf T} C_{ij} B'm_j+
       \operatorname{tr}\big(C_{ij}^{\mathsf T} A^{\mathsf T}
                                              C_{ij} B'\big)\right].
 \end{aligned}                                                        \tag{3}
$$
因此
$$
 \boxed{\qquad
  |\mathbb E[P_i^A P_j^{B'}]|\le3t_i t_j H_{ij}(t)
       \le C\ell_i\ell_j K_{ij}e^{-c d_\ell(i,j)} .
       \qquad}                                                       \tag{4}
$$
此处的 $K_{ij}$ 是原实场下的量。

先在高斯参考下把 $D_i^A$ 移到 $P_j^{B'}$，得
$$
 -\mathbb E[P_i^A P_j^{B'}]
       =\sqrt{t_i t_j}\,\mathbb E[(A O_i)^{\mathsf T} C_{ij} B'O_j] .
$$
再在 $i,j$ 处先后把记录中的独立高斯噪声分部。落到 $C_{ij}$ 上的项都消失，因相应的三阶累积量对同点两个方向对称，而矩阵反对称。第一步遂只把 $O_i$ 换成 $\sqrt{t_i}m_i$。第二步中除把 $O_j$ 换成 $\sqrt{t_j}m_j$ 外，还须微分 $m_i$，用 $\nabla_j m_i=\sqrt{t_j}C_{ij}$ 恰得迹项。它的绝对值至多为 $2\|C_{ij}\|_{\rm op}^2$，得到 (4)。这些分部对固定有限图没有无穷远的边界项，因后验均值及固定阶累积量有界。

## 行和与单轴信息

假设 $A$ 把轴 $e_T$ 旋向 $e_Y$，在正交补为零，$h_x\cdot e_T=L_x\ge0$。记 $F=L\cdot Y$，帽号表示给定 $O$ 的条件均值。对自旋作整体旋转得
$$
                      \sum_i P_i^A=-\widehat F .
$$
事实上作用的导数为 $-F$，而似然指数的导数取条件平均后正是 $-\sum_i P_i^A$。对另一方向的 $P_i^{B'}$ 也有
$$
 \begin{aligned}
 \sum_j\mathbb E[P_i^{B'}P_j^A]
    &=\mathbb E[D_i^{B'}\widehat F]\\
    &= t_i\,\mathbb E\big[(B'm_i)\cdot
                             \operatorname{Cov}(s_i,F\mid O)\big] .
 \end{aligned}                                                       \tag{5}
$$
最后一步再把 $O_i$ 中的噪声分部，二阶偏导与反对称矩阵收缩为零。故当 $B$ 与 $L$ 的支撑不交，
$$
 \boxed{\quad
  \left|\sum_j\mathbb E[P_i^{B'}P_j^A]\right|
       \le t_i \sum_x L_x H_{ix}(t)
       \le C\ell_i\,\mathbb E(T_i)\,
                           e^{-c d_\ell(i,\operatorname{supp}L)} .
       \quad}                                                        \tag{6}
$$
这里用了原实场 Ward 公式 $\mathbb E T_i=(KL)_i$。取 $B'=A$ 后求和即控制 $\mathbb E\widehat F^2$。例如只观测一个完整截面且令其 $t\to\infty$，得到
$$
       \mathbb E\!\left[\mathbb E(F\mid s_B)^2\right]
                     \le C\sum_{i\in B}\mathbb E T_i .
$$
因为给定自旋后记录不再提供关于 $F$ 的信息，而 $O_i/\sqrt{t}$ 在二阶均方中趋于 $s_i$，可先用连续有界自旋测试逼近条件平均。这里没有引入截面面积的额外因子。

## 只读柱的中段

取[中段球面输运 (4)](../infrared/hodge.md#两个不同平面的整体旋转)的实际三维柱。横截面积 $S\asymp n^2$，$D=S/n$，中段 $B$ 为中间三分之一，场为
$$
              L(a e_X+b e_T)+R(a e_X+b e_U)+W e_X .
$$
$L,R$ 各自非负且只在两原端面，$W\ge0$ 支在中段且一致有界。取 $a,b>0,\ a^2+b^2=1$，各轴正交，$Y$ 无场，$\gamma=L^{\mathsf T} K R$。$A,B'$ 分别把 $e_T,e_U$ 旋向 $e_Y$。此处把上节的 $F$ 换成 $b L\cdot Y$，另一端写 $G=b R\cdot Y$。只在 $B$ 上令 $t_i=t$，$0<t\le1$。在 $B$ 的前、后三分之一各选一条逐层线性过渡。$f$ 在前一条从零上升至一，$g$ 在后一条从一降至零，带外取相应常数，两端之间按原柱长度计。于是
$$
 \boxed{\quad
    |\mathbb E P_f^A P_g^{B'}-b^2\gamma|
           \le C(n^6+\gamma)e^{-c n t} .
       \quad}                                                        \tag{7}
$$
事实上，(1) 与跨过整个 $B$ 的距离给
$$
       |\mathbb E[\widehat F\widehat G]-b^2\gamma|
          =|\mathbb E\operatorname{Cov}(F,G\mid O)|
                              \le C\gamma e^{-c n t}.
$$
在 $P_f^A P_g^{B'}$ 中把 $f,g$ 分别写成 $1-(1-f),1-(1-g)$。两个单差项各用 (6)，行和或列和对应的源到非零差的支撑要走过正比例的已观测层数。因 $\mathbb E T_i,\mathbb E U_i\le1$，合计至多 $C n^3 e^{-c n t}$。双差项两支撑互相远离，由 (4) 至多 $C n^6 e^{-c n t}$。这就证明 (7)。

写 $J_f^A$ 为只在边作用上按各点角速度 $f_i$ 微分的结果，$J_g^{B'}$ 类似。场的导数为零，因为两项各自在相应源上速度为零。对自旋分部积分得
$$
       P_f^A=\widehat J_f^A,\qquad P_g^{B'}=\widehat J_g^{B'} .
$$
所以 (7) 是两种物理角流的条件预测交量。这里的记录逐点很弱，数目为 $O(n^3)$，不包含任一端的自旋。直接对 $J_f^A$ 作同一角度微分，分部积分给
$$
     I_f(t):=\mathbb E(P_f^A)^2
          \le\mathbb E(J_f^A)^2
          \le \sum_{\{i,j\}} J_{ij}(f_i-f_j)^2 \le C D .              \tag{8}
$$
相同上界适用于 $I_g(t)=\mathbb E(P_g^{B'})^2$。

## 信噪比的变化

对任一这里的 $I_f$，有精确关系
$$
             t I_f'(t)=\mathbb E|\nabla_O P_f^A|^2 .                  \tag{9}
$$
确实，$J_f^A$ 是固定实读数。再给一份独立的 $\sqrt{\epsilon}s_B+Z'$，两份记录的充分统计量对应 $t+\epsilon$。新预测在 $\sqrt{\epsilon}$ 的一次项是
$\sum_{i\in B}Z_i'\cdot\operatorname{Cov}(s_i,J_f^A\mid O)$，余项的二阶范数为 $O(\epsilon)$，由有界自旋在固定图上展开似然可见。新旧预测差与旧预测正交，得到 $I_f'$ 等于这些条件协方差的平方和平均。后验均值微分公式给 (9)。各式对 $t>0$ 连续，同样用于 $g$。

在[中心异常样本 (6)](../infrared/hodge.md#两个不同平面的整体旋转)上，$\gamma\ge c D/\log(2n)$，$\gamma\le C D$。对
$$
                 n^{-3/4}\le t\le n^{-1/4}
$$
由 (7)、(8) 及 Cauchy，同时有
$$
 I_f(t) I_g(t)\ge c\gamma^2,\qquad
    \frac{cD}{\log^2(2n)}\le I_f(t), I_g(t)\le C D .
$$
将 (9) 除以 $I_f$，对 $dt/t$ 积分，$g$ 也如此，两个积分之和为 $O(\log\log(3n))$。因此存在同一 $t$ 使
$$
 \boxed{\qquad
  \frac{\mathbb E|\nabla_O P_f^A|^2}{I_f(t)}
     +\frac{\mathbb E|\nabla_O P_g^{B'}|^2}{I_g(t)}
               \le C\frac{\log\log(3n)}{\log(2n)} .
         \qquad}                                                     \tag{10}
$$
特别地，给定 $s_B$ 后两种归一预测由独立标准高斯生成，各自的条件方差平均由 (10) 控制。对 $P_f^A$ 先取给定 $s_B$ 的期望再除以 $\sqrt{I_f(t)}$，得到原自旋上的实读数，其均值为零，方差趋于一，球面梯度能量至多为 $C t\log\log(3n)/\log(2n)$。后一点用链式法则、条件 Jensen 和 (10)，另一方向相同。两种预测的交量下界是未分别归一化时的 (7)，不主张归一化后相关系数有固定正下界。

由此，若能证明这类柱及两条固定剖面上一致有
$$
   \int_{n^{-3/4}}^{n^{-1/4}} [I_f(t)+I_g(t)]\,\frac{dt}{t}=o(D),
$$
即可排除异常。上面还没有这个积分上界，也不能用各点记录噪声很大直接推出整带的预测趋于零。
