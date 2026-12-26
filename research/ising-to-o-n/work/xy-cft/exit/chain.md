# 短表的二次误差只付一次点数

**适用范围修订。** [字典序首行下界](../isolation/line.md)排除了球形整表按字典序时所需的真实前史小尾。以下涉及这一前提的推导仅保留作改换观测方式时的中间估计，不能据此取得 XY 的唯一性。双侧的真实条件另见[整表重叠](turn.md)。

**研究推导，待复核。** 加强[真实短前史](score.md)和[复振幅余量](entire.md)。把实际第一份报告与用第二份短条件核生成的整份概率直接比较，而不把逐点对数差先求和再平方。原系数的二次项因此从 $n^2$ 改为 $n$。对于未截断的逐点项仍只在真实第一份样本上计算。远处条件信息的平方根还带有**测试在第一份概率下的标准差**，与[空间平均](../isolation/README.md)可以同时使用。

## 有限表上的恒等式

沿用[短表记号](score.md#一次截断后的有号测度)。$P,Q$ 为实际整表律，$\widetilde P,\widetilde Q$ 是把条件在 $J_i$ 上的短核顺次相乘所得的两份概率。令
$$
   C_i=\log(q_i/p_i),\qquad C=\sum_i C_i,\qquad
   B=\sum_i\mathbb E_{P_{J_i}}D(p_i\|q_i),\qquad
   u^2=E_P+E_Q+B .
$$
其中 $E_P,E_Q$ 为各自真实的条件信息尾之和。严格正密度足够，假定显示的上界有限。则
$$
                 \boxed{\quad D(P\|\widetilde Q)=E_P+B.\quad}       \tag{1}
$$
确实 $\log(d\widetilde Q/d\widetilde P)=C$，而每个 $C_i$ 只需 $P$ 在 $J_i\cup\{i\}$ 上的边缘，故 $-\mathbb E_P C=B$。若是加独立标准高斯的信号，则
$$
      B\le \tfrac12\sum_i W_2^2
         \big(\mathcal L_P(X_{J_i\cup\{i\}}),
                        \mathcal L_Q(X_{J_i\cup\{i\}})\big).
                                                                    \tag{2}
$$
先在 $J_i\cup\{i\}$ 上用熵链式公式丢掉非负的 $J_i$ 边缘代价，再把信号耦合也交给两个实验。给定耦合时高斯相对熵正好是均值距离平方的一半。

## 允许未截断测试的界

写 $F^\circ=F-\mathbb E_PF$，$A_s=\|F^\circ\|_{L^s(P)}+\|F^\circ\|_{L^s(Q)}$。对 $2<s\le\infty$ 有
$$
 \boxed{\begin{aligned}
 &|\mathbb E_Q F-\mathbb E_P F-\operatorname{Cov}_P(C,F)|\\
 &\quad\le 2\|F^\circ\|_{L^2(P)}(\sqrt{E_P}+\sqrt{E_Q})\\
 &\qquad\quad +C_0 A_s\left[
             u^{2-2/s}+u^{2-4/s}(1+\|C\|_{L^2(P)})^{2/s}\right].
 \end{aligned}}                                                      \tag{3}
$$
$s=\infty$ 时无需 $C$ 二阶可积，括号直接取 $2u^2$。此处 $F$ 可为复数，两项协方差按双线性约定。

以小写字母记各密度。拆开
$$
    q-p-Cp=(\sqrt q-\sqrt p)^2
       +2\sqrt p(\sqrt q-\sqrt{\widetilde q})
       +2\sqrt p(\sqrt{\widetilde p}-\sqrt p)+ pR ,
$$
$$
          R=2\sqrt{\widetilde q/p}-2\sqrt{\widetilde p/p}-C .
$$
乘 $F^\circ$ 后，两个带平方根差的中间项用各自真实的熵界及 Cauchy，给 (3) 的第一行上界。首项的总质量至多 $2u^2$，由 (1) 及先插入 $\sqrt{\widetilde q}$ 即知。它还被 $p+q$ 支配，故用 Hölder 后至多 $C_0 A_s u^{2-2/s}$。

对 $a>0$，$0\le 2(\sqrt a-1)-\log a\le a-1-\log a$。$R$ 是这个非负中项在 $\widetilde q/p$ 和 $\widetilde p/p$ 处的差。积分上界分别为 (1) 及 $E_P$，因此
$$
        \|R\|_{L^1(P)}\le2u^2,\qquad
        \|R\|_{L^2(P)}\le4+\|C\|_{L^2(P)} .
$$
插值到 $s/(s-1)$ 即得 (3)。不需要 $F$ 对截短概率的任何矩，也未要求 $Q$ 典型样本下的 $C$ 有二阶界。

## 格胞代价

在[单位球判据](uniform.md)中采用[真实格胞](noisy.md)的缩放参数 $D=\epsilon^K$，整体点数 $n\lesssim \epsilon^{-3(1+\gamma)}$。短表只需在所有位置有
$$
       \|C_i\|_{L^p(P)}\le C D\epsilon^{-\eta/4},\qquad
       B\le C n D^2\epsilon^{-\eta/2}.                               \tag{4}
$$
$p$ 如[单窗展开](cosine.md)。原来的固定阶运输条件仍足够，由[对数密度的高斯比较](score.md#高斯平滑下的短前史比较)及 (2) 即得。前史尾仍取 $E_P+E_Q=o(D^2)$。现在可以取
$$
                       K>3(1+\gamma)+\eta/2 .
$$
因为 $u^2\lesssim D^{1+\theta}$ 有某个 $\theta>0$，且 $\|C\|_{L^2(P)}\lesssim n D\epsilon^{-\eta/4}=o(1)$。对充分大的固定 $s$，(3) 末行有严格高于一次的 $D$ 幂。所有固定复振幅的去噪测试都有全部固定矩的统一上界。故[整函数展开 (1)–(3)](entire.md)仍成立，包括总条件信息尾为 $O(D^{2+\tau})$ 时的严格幂增益。若有空间平均使 $\|F^\circ\|_{L^2(P)}=O(L^{-3/2})$，则 (3) 首项还允许 $E_P+E_Q=O(D^{2-\rho})$，其中 $0\le\rho<3\gamma/K$，此时仍有某个严格的 $D$ 幂增益。

这一改动只涉及整表的二次余量。共享噪声、近球的低谱消去及远区界仍分别使用[格胞原证](noisy.md#先撤去局部噪声)。若保留简便的 $k>K+5$，再生误差及乘上各点数后的局部噪声改换仍有正幂余量。这里未证明临界 XY 原格的 (4) 或条件信息尾界。
