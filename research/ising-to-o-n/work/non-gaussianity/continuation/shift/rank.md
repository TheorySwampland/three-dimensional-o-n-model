# 远处预测必须使用许多二阶方向

**研究推导，待复核。** 用[分离盒补偿](local.md#事件与结论)的假设、两条桥及符号。在小亏损分支，若全部访问集合的互信息费没有达到该文的幂次门槛，单桥给定远处报告后的二阶预测，必须在许多小盒上同时逃出任何预定的低维空间。这一步使用[全部固定阶的独立相遇上界](tree.md#相遇的全部固定阶)，在整个 $1<\rho<3/2$ 上成立，包括 $N=3$。

## 一个关于单桥的二择

仍令 $H$ 为 $h^\theta$ 向上取二进，$\alpha=3-2\lambda>0$，$L=\log(1/h)$，取
$$
          0<\theta<\gamma/30,\qquad 0<\epsilon<\alpha/3 .
$$
按[同色次序](local.md#能否把这些信息量加起来)读单桥，$F$ 为其访问密度，$T=1-P_h$，$U$ 为 $H$ 盒。在实 Hilbert 空间 $\mathcal H_U=L^2(U\times U)$ 内置
$$
    V_U=(\mathbf1_U TF)^{\otimes2},\qquad
    M_U=\mathbb E_\mu[V_U\mid X_{U^-}].
$$
读数只用格胞，故可视为有限维。为每座盒预先指定确定性子空间 $\mathcal V_U\subset\mathcal H_U$，允许依赖模型、半径、盒以及读序，要求
$$
                    \sum_U \dim\mathcal V_U\le h^{-\gamma/2}.
$$
存在固定 $c,c'>0$，对每个充分大的选定半径且 $D$ 充分小，下列至少一项成立，
$$
 \boxed{\begin{aligned}
 & I_Q(X;Y)\ge c H^{-\alpha+3\epsilon}L ,\\
 & \mu\!\left\{\#\{U:\operatorname{dist}(M_U,\mathcal V_U)
                                 \ge c'H^5\}
                         \ge c'H^{-\alpha}\right\}\ge c' .
 \end{aligned}}                                                     \tag{1}
$$
第二项只涉及一张原始单桥概率表，所有所指的先前报告与对应盒相距至少 $H^{1-\epsilon}$。量词是对每族预定子空间均有此概率下界，未声称存在一条对所有子空间同时有效的样本。

## 低维部分的统一上界

令 $B_U=\mathbb E_\mu[V_U\otimes V_U]$ 为 $\mathcal H_U$ 上的正算子。对独立两份报告定义
$Z_U=S_U-S_{h,U}=\langle\mathbf1_U TF,TF'\rangle$。则
$$
         \sum_U\|B_U\|_{\rm HS}^2=\sum_U\mathbb E_P Z_U^4
                                  \lesssim h^{4\gamma/3}.           \tag{2}
$$
等式用独立副本收缩四个槽。为证上界，由[局部二阶和式](local.md#截去极近对后的局部二阶矩)，$\sum_U\mathbb E_P Z_U^2\lesssim h^{2\gamma}$。又由 $S_U,S_{h,U}\ge0$，
$$
      \sum_U\mathbb E_P|Z_U|^8\le \mathbb E_P(S+S_h)^8\lesssim1 .
$$
最后一步中 $S$ 的八阶矩用[共同点数 (12)](tree.md#相遇的全部固定阶)，而
$\mathbb E_P S_h^8=\|P_h^{\otimes8}\mathbb E_\mu F^{\otimes8}\|_2^2
\le\|\mathbb E_\mu F^{\otimes8}\|_2^2=\mathbb E_P S^8$。在概率与盒计数测度的乘积上插值得 (2)。

写 $\Pi_U$ 为 $\mathcal V_U$ 的正交投影。条件 Jensen 和算子 Cauchy 给出
$$
 \begin{aligned}
     \sum_U\mathbb E_\mu\|\Pi_U M_U\|_2^2
      &\le\sum_U\operatorname{tr}(\Pi_U B_U)\\
      &\le \left(\sum_U\dim\mathcal V_U\right)^{1/2}
                      \left(\sum_U\|B_U\|_{\rm HS}^2\right)^{1/2}
           \lesssim h^{5\gamma/12}=o(H^{10}).
 \end{aligned}                                                       \tag{3}
$$
即使给定整个单桥后任取其它条件资料代替先前报告，(3) 仍成立。特别在 $\mu$ 及两份 $Q$ 边缘下，所有盒的投影范数同时为 $o_{\Pr}(H^5)$。传给边缘只对例外概率用变差比较。

## 同时出现的盒数

按[条件检验 (8)](local.md#只用单桥在远处条件化后的二阶核)，$q_U$ 是在独立律下、给定两份同色前序报告后 $E_U$ 的条件概率。在 $Q$ 正概率的事件 $\mathcal A$ 内，除 $o(1)$ 质量外，若全报告对数似然未达 $c_1 H^{-\alpha+3\epsilon}L$，就有 $c_2H^{-\alpha}$ 座盒同时满足 $E_U$ 和 $q_U\ge H^4$。每座这样的盒至少有一条桥满足
$$
                 \|M_U\|_2\ge a H^5 ,
$$
由 $a^2H^6q_U\le(\|M_U(X)\|_2^2+\|M_U(Y)\|_2^2)/2$。若正概率中至少固定比例达到似然门槛，对数似然分母换成 $Q$ 边缘之积后只损失趋零的概率，负部积分至多 $1/e$，于是有 (1) 第一项。否则在固定正概率上，至少一条桥有至少半数所指盒达到上述范数。用 (3) 去掉投影，至少一份边缘有固定正概率满足所需计数。再用变差换回 $\mu$，即得 (1) 第二项。

可以把每盒的空间选成 $\mathbb E_\mu[M_U\otimes M_U]$ 的主特征空间，把总维数按各盒特征值从大到小分配。若 (1) 首项失败，删去这些方向后的全部剩余特征值之和仍至少为 $c'' H^{10-\alpha}$。单桥的高阶相遇矩使投影到少量方向的预测不足以解释补偿，但还没有排除其余方向上足够大的总预测。
