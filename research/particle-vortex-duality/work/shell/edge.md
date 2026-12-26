# 标准柱曲率给单键流的整壳二阶预测

**条件定理，研究推导待复核。** 取三维最近邻零场铁磁 XY，$\beta=\beta_\chi$。只假设[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)一致有界。令 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$\partial Q_R$ 为最外一层，$j_b=\beta\sin(\theta_{b^+}-\theta_{b^-})$。则
$$
  \boxed{\qquad
    h_j(R)=\|\mathbb E[j_{(0,e_1)}\mid s_{\partial Q_R}]\|_1
          \le\|\mathbb E[j_{(0,e_1)}\mid s_{\partial Q_R}]\|_2
          \le C R^{-2},\qquad R\ge1 .
  \qquad}                                                                \tag{1}
$$
范数与条件平均都在 $Q_{4R}$ 的自由律中取。坐标方向任选。给定整层和其外部全部自旋的结论相同。外盒也可放大直到自由极限，用下文相同的单向删边比较。这里不用单环报告检验、全列标度极限、磁场分隔或反演。结论直接供[热形变的一阶输入](../thermal/collar.md#结论)使用，并给出[局域流所需的二阶预测 (1)](../../../ising-to-o-n/work/ising-iii/current-shell.md#记录尺度上的输入)。对该文的球外记录，只要先在球内保留半径固定倍数的立方体，再作条件 Jensen。二阶预测本身没有给出该文 K2 的磁场可读性。

## 由任意边系数到两个壳

只看充分大的整数 $R$，取 $N=4\lfloor R/8\rfloor$。在 $G=Q_{2R}$ 的自由律中读
$$
               S=s|_{\partial Q_{N/2}},\qquad Z=s|_{\partial Q_N}.
$$
取正 $e_1$ 方向、两端在 $Q_{aN}$ 内的键组成 $\mathcal D$，$a$ 用[方差差阵](difference.md)中的常数，$|\mathcal D|\asymp R^3$。

在 $S,Z$ 之间约 $3N/4$ 处切断立方盒出边。记 $P$ 为 $G$ 的原律，$Q_S,Q_Z$ 为切后两边缘，$G'$ 为切后的内侧自由盒。切后两端独立。

记 $B:\ell^2(\mathcal D)\to L^2(Q_S)$ 为
$$
                      B A=\mathbb E_{G'}\left[\sum_{b\in\mathcal D} A_b j_b
                                                     \,\middle|\, S\right].
$$
给定 $S$ 后内核只用 $S$ 及内部的边，所以 $B A$ 在 $G$ 和 $G'$ 中是同一个函数。关键是先在**切后内侧**估计其范数。由[全壳平方比较 (3)](gram.md#给定整壳的流窗)，
$$
           \|B A\|_{L^2(Q_S)}^2
             \le K_{W_N}[A,A]-K_{G'}[A,A]
             \le D_N[A,A]\le (C/N)\|A\|_2^2 .                           \tag{2}
$$
其中 $K_{W_N}$ 是把 $S$ 全钉零的整数流方差。固定 $S$ 后外侧在内配分比中消去。$H_N$ 是 $G'$ 的删边子图，故第二个不等式用[纯虚偏移的增边比较](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)，最后一步用[行和 (2)](difference.md)。这一估计对任意系数成立，不能只取一组光滑窗。

由[整壳删边比较](../thermal/collar.md#整块与整壳的总变差)或[任意记录 (9)](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意记录与删边集合)，
$$
       dP_{S,Z}\le C\,dQ_S\,dQ_Z.
$$
设 $v=dQ_Z/dP_Z$。对算子 $T:L^2(Q_S)\to L^2(P_Z)$，$Tf=\mathbb E_G[f(S)\mid Z]$，写核
$$
         k(z,s)=\frac{dP_{S,Z}}{dQ_S\,dP_Z}\le C v(z) .
$$
因每行对 $Q_S$ 积分一，
$$
           \|T\|_{\mathrm{HS}}^2
             =\int k^2\,dQ_S\,dP_Z\le C\int v\,dP_Z=C .                  \tag{3}
$$
这里不要求 $v$ 有二阶矩，外端直接使用原律。

给定 $S$ 后内外条件独立，故 $T B\mathbf e_b=\mathbb E_G[j_b\mid Z]$，$\mathbf e_b$ 为第 $b$ 个单位向量。由 Hilbert–Schmidt 理想不等式、(2)、(3)，
$$
      \sum_{b\in\mathcal D}
          \|\mathbb E_G[j_b\mid Z]\|_{L^2(P_Z)}^2
       =\|T B\|_{\mathrm{HS}}^2
          \le \|T\|_{\mathrm{HS}}^2\|B\|^2\le C/N .                     \tag{4}
$$
这个步骤把任意系数的一条二次型估计转为逐键可选不同外测试的总和。

## 回到原盒

对每一枚 $b\in\mathcal D$，以 $b^-$ 为心读整层 $S_b=s|_{b^-+\partial Q_R}$。原问题的大盒平移后为 $b^-+Q_{4R}$，含有 $G$。切出 $G$ 时，记录 $S_b$ 距切口有固定比例空隙，故原盒记录密度至多为 $G$ 中的常数倍。内条件核不变，因而
$$
    \|\mathbb E_{Q_{4R}}[j_{(0,e_1)}\mid s_{\partial Q_R}]\|_2
          \le C\,\|\mathbb E_G[j_b\mid S_b]\|_2
          \le C\,\|\mathbb E_G[j_b\mid Z]\|_2 .
$$
第二个不等式用 $Z$ 完整分隔 $b$ 与 $S_b$ 及条件 Jensen。对 $\mathcal D$ 逐项平方求和，再用 (4)，得原盒二阶范数平方至多 $C/(N|\mathcal D|)\le C R^{-4}$。小 $R$ 直接用 $|j_b|\le\beta$。整壳包含全部六面及接缝，无需用六个单侧条件期望相加。

## 依赖

* [正场开迹分组](wire.md)与[虚偏移平方比较](gram.md)给光滑窗条件次高斯界及任意系数的二次型差界。
* 光滑窗一阶预测、删边比较、周期热迹与三次反射给[两种盒壁下的分离差分](period.md)。
* 局部窗高阶矩、[小接线严格幂](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md)及该差分给[方差差阵的行界](difference.md)。
* 二次型差界、行界及一次双壳删边给 (1)。

## 若只控制原图内壳

保留一个需要更弱算子输入的版本。若 (2) 只知道在 $L^2(P_S)$ 的上界，也可先得 (1) 的一阶部分。此时用 $T_0:L^2(Q_Z)\to L^2(P_S)$，$T_0 f=\mathbb E_G[f(Z)\mid S]$。其核 $dP_{S,Z}/(dP_S\,dQ_Z)$ 至多 $C\,dQ_S/dP_S$，同样有 $\|T_0\|_{\rm HS}\le C$。写 $B_0$ 为取值于 $L^2(P_S)$ 的内壳算子，则 $T_0^*B_0\mathbf e_b=\mathbb E_G[j_b\mid Z]/v$。从而
$$
       \sum_{b\in\mathcal D}\|\mathbb E_G[j_b\mid Z]\|_{L^1(P_Z)}^2
       \le\sum_{b\in\mathcal D}
               \|\mathbb E_G[j_b\mid Z]/v\|_{L^2(Q_Z)}^2
       \le C/N .
$$
按相同换盒即得一阶预测。前文取得原律的二阶结论，用到了切后内侧也保留相同的内壳算子范数上界。
