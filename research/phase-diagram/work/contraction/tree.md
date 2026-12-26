# 秩一层图树上任意阶外腿的逐对比较

研究推导，待复核。取一棵有限树。每个树点 $i$ 代表一层任意有限的零场铁磁 $O(N)$ 图，$N\ge2$。在层内取聚合量
$$
             S_i=\sum_{x\in B_i} a_{ix}s_x,\qquad
                  a_{ix}\ge0,\quad\sum_xa_{ix}>0 .
$$
层间作用是 $\sum_{ij}J_{ij} S_i\cdot S_j$，其中 $ij$ 遍历树边，$J_{ij}>0$。一个树点的所有邻层都使用这一点的同一个 $S_i$。记 $X_i=|S_i|^2$，坐标写成 $S_i^c$。本页把[两端径向比较](radial.md)推广到任意多个位置和任意阶。证明直接递推树上的条件均值，也给出该文径向上界的另一证法。

## 结论

记 $g_{ab}=\langle S_a\cdot S_b\rangle$。对任意四个层标签 $a,b,c,d$，允许重复，有
$$
 \boxed{\begin{aligned}
    0\le\langle S_a^1 S_b^1 S_c^2 S_d^2\rangle
                 &\le \frac{g_{ab}g_{cd}}{N^2},\\
    0\le \operatorname{Cov}(S_a\cdot S_b,S_c\cdot S_d)
                 &\le\frac{g_{ac}g_{bd}+g_{ad}g_{bc}}{N}.
 \end{aligned}}                                                      \tag{1}
$$
所以对 $S=\sum_i u_i S_i,\ T=\sum_i v_i S_i$，$u_i,v_i\ge0$，有
$$
      0\le\operatorname{Cov}(|S|^2,|T|^2)
                          \le\frac2N \langle S\cdot T\rangle^2 .
$$
这与[两窗锐常数](../../../ising-to-o-n/work/dimer-hit/amplification.md#等价定理)相同，仍要求两窗使用给定聚合量的非负组合。

另取 $1\le r\le N$，第 $k$ 根轴在 $a_k,b_k$ 各有一枚标签。则
$$
        0\le\left\langle\prod_{k=1}^r S_{a_k}^k S_{b_k}^k\right\rangle
                        \le\prod_{k=1}^r\frac{g_{a_k b_k}}N .        \tag{2}
$$
更一般地，给定任意偶数枚带编号的标签，每枚 $\ell$ 指定层 $x_\ell$ 及实向量 $u_\ell$，位置可以重复。对这些标签的任意完整配对 $P$，令 $W_P$ 为球面配对展开的相应权，即
$$
       \left\langle\prod_{\ell} (u_\ell\cdot S_{x_\ell})\right\rangle
              =\sum_P W_P\prod_{\{\ell,j\}\in P}
                                              (u_\ell\cdot u_j).
$$
用逐层的球面偶矩定义各 $W_P$，不用张量分解唯一性。任取 $P$ 中一对，沿用 $a,b$ 指它的两个层标签，在 $P'$ 中去掉此对，则
$$
        \boxed{\qquad 0\le W_P\le\frac{g_{ab}}N\,W_{P'} .\qquad}       \tag{3}
$$
$W_\varnothing=1$。逐对使用可得每一项的高斯 Wick 上界。若两组标签使用互不相交的坐标，且其中一组只有一对同色腿，这两组的混合矩不超过各自矩的积，另一组允许任意次数。这个结论只要在式中保留同色配对即可，并没有把不同的同色配对视为独立。

## 单支的一根标签

在一条边 $ij$ 处断开，考察 $j$ 所在一侧。给定 $S_i=s$，这侧的条件律就是其自由律按 $e^{J s\cdot S_j}$ 倾斜，$J=J_{ij}$。不同支路在给定中心聚合量后独立。对这侧的任一标签 $a$，写
$$
           \mathbb E[S_a\mid S_i=s]=h_a(|s|^2)s .
$$
相应的支路由上下文指定。$h_a(x)$ 非负、不增，$\sqrt{x}\,h_a(x)$ 不减。若标签就在给定点，取 $h=1$。

沿路径向外递推证明。设进入点 $j$ 时的读数是 $h(X_j) S_j$，已有两种单调性，第一次取 $h=1$。记 $Y=X_j$ 在断开的整支自由律下的分布为 $\nu$，其中已包含所有后续分支。令
$$
      z=J^2|s|^2,\qquad D(z)=\int\Phi_N(\sqrt{zy})\,d\nu(y),
$$
$\Phi_N$ 为球面单轴指数矩。因断开的整支仍为原来有限球面铁磁图，$D(z)$ 为 $\prod_l(1+\rho_l z)$，$\rho_l>0$ 可和，见[单层矩](rank.md#单层矩与两个矩阵)。设
$$
         d\nu_{p,z}(y)\ \propto\
                  y^p\Phi_{N+2p}(\sqrt{z y})\,d\nu(y),
                        \qquad p=0,1,\ldots .
$$
积分 $j$ 层的方向，所得新函数是
$$
      h_{\rm out}(|s|^2)
            =2J\,\frac{D'(z)}{D(z)}\,\nu_{1,z}(h).
$$
第一因子随 $z$ 不增。每个 $\nu_{p,z}$ 随 $z$ 以似然比序不减，因为 $\Phi_{N+2p}(\sqrt u)$ 有非负幂级数，从而其对数关于 $\log u$ 凸。因此第二因子也不增。另一方面
$$
       |s| h_{\rm out}(|s|^2)
          =\nu_{0,z}\big[\sqrt y\, h(y) m_N(\sqrt{zy})\big],
                     \qquad m_N=(\log\Phi_N)' .
$$
被积式关于 $y$ 和 $z$ 都不减，故有另一个方向的单调性。以上函数在零点用连续值。

## 未配标签沿树传递

为证 (3)，在 $a$ 所在层取树根。各子树从叶子向根积分，条件于上一级 $S_i=s$。所得带标签条件矩按**部分配对**展开。已经配对的标签给相应的 $u_\ell\cdot u_j$，每个尚未配对的标签给 $u_\ell\cdot s$。下列两条同时成立。

1. 每项余下的系数 $H(|s|^2)$ 都非负，且作为平方模的函数不增。
2. 在子树中另加一枚标签 $b$，要求它在该子树输出时仍未配对。对原来每一份部分配对，加腿后的系数至多是原来的 $H(|s|^2)$ 乘 $h_b(|s|^2)$。这里 $h_b$ 是上一节在同一子树中只插这一腿所得的函数。

给定本点的 $S_j$ 后，不同子支的各项直接相乘，来自本点的标签先全部未配对。故只需验证从 $j$ 向 $i$ 的一步。设某一项有 $k$ 枚未配标签。在本点选择 $c$ 对标签配上，余 $k-2c$ 枚标签继续向上，置 $p=k-c$。对该项按上一节的 $\nu$ 积分，其原系数 $H$ 变为
$$
        2^p J^{k-2c}\frac{D^{(p)}(z)}{D(z)}
                   \nu_{p,z}(H),\qquad z=J^2|s|^2 .                 \tag{4}
$$
这是对 $\int H(y)\Phi_N(|w|\sqrt y)\,d\nu(y)$ 按 $k$ 枚标签方向各微分一次，再取 $w=Js$，除以 $D(z)$。每个配对是平方范数的一次二阶导数，未配的标签各给一次一阶导数。故每种标记配法各有上式一次。直接把 $\Phi_N$ 展开后作球面配对也给同一公式，包含标签数超过维数的情形。由非负展开，各层各步可按所指定的最终配对求和。

由 $D$ 的乘积，对 $z\ge0$，
$$
      D^{(p)}(z)/D(z)
          =p!\,e_p\!\left(\left(\frac{\rho_l}{1+\rho_l z}\right)_l\right)
$$
非负不增。$\nu_{p,z}$ 随 $z$ 随机不减，故第一条保持。若新增的 $b$ 不能在本步配对，按归纳假设只须在 (4) 中把 $H$ 换成 $Hh$，$k,p$ 各加一。这里 $h$ 为新增单腿在本步以前的函数，在 $j$ 本点新增时是常数一。首先有
$$
          \frac{D^{(p+1)}}{D^{(p)}}\le \frac{D'}D ,
$$
因为对上式中的非负表，$(p+1)e_{p+1}\le e_p e_1$。其次有
$$
     \nu_{p+1,z}(Hh)
              \le \nu_{p,z}(H)\,\nu_{p+1,z}(h)
              \le \nu_{p,z}(H)\,\nu_{1,z}(h) .                        \tag{5}
$$
第一步用 $H$ 不增，且 $d\nu_{p+1,z}/d\nu_{p,z}$ 乘 $h$ 不减。实际上相邻密度比正比于
$$
      y\,\frac{\Phi_{N+2p+2}(\sqrt{zy})}{\Phi_{N+2p}(\sqrt{zy})}
         =\frac{N+2p}{\sqrt z}\sqrt y\,m_{N+2p}(\sqrt{zy}).
$$
这在乘 $h$ 后仍不减，因 $\sqrt y\,h(y)$ 不减。$z=0$ 时取左侧。第二步用 $h$ 不增及相邻密度比自身不减。新增系数因而至多为原系数乘 $2J(D'/D)\nu_{1,z}(h)$，恰为单腿经过本步后的函数。这证明第二条。当有多个内部实现给同一个部分配对时，逐项求和仍成立。

## 根处去掉指定的一对

在根处 $a$ 尚未开始积分时，标记 $a$ 在本点，故要与它配对的 $b$ 必须一直未配，若 $b$ 也在本点则直接取 $h_b=1$。先去掉这两枚标签。固定其余标签在各子支内的所有选择，设根处剩下 $2p$ 枚未配标签，来自各支的系数乘积为 $H(X_a)$。按 $P'$ 在根处把这些标签配完，这一项给出
$$
                   \frac{\langle X_a^p H(X_a)\rangle}
                           {N(N+2)\cdots(N+2p-2)} .
$$
根处用的是 $S_a$ 在**全树**中的实际边缘。恢复两枚标签并按 $P$ 配对，分母多一个 $N+2p$，分子至多变成
$\langle X_a^{p+1}H(X_a)h_b(X_a)\rangle$。令 $Y=X_a$。所需的均值比较为
$$
 \begin{aligned}
  \frac{\langle Y^{p+1}H h_b\rangle}{\langle Y^p H\rangle}
        &\le\frac{\langle Y^{p+1} h_b\rangle}{\langle Y^p\rangle}\\
        &\le\frac{\langle Y^{p+1}\rangle}{\langle Y^p\rangle}
                          \frac{\langle Y h_b\rangle}{\langle Y\rangle}
         \le\frac{N+2p}{N}\,g_{ab}.
 \end{aligned}
$$
第一步因 $H$ 不增而 $Y h_b$ 不减，第二步因 $h_b$ 不增，末步对全树用[单层正规化矩对数凹](rank.md#单层矩与两个矩阵)，且 $\langle Y h_b\rangle=g_{ab}$。没有贡献的项可以直接略去。由此得 (3) 及 (2)、(1) 第一行。

## 点积

给定所有 $X_i$，各方向在树上作球面对称的 Markov 传递，沿边 $ij$ 用核正比于
$\exp[J_{ij}\sqrt{X_iX_j}\,\omega_i\cdot\omega_j]$。$X$ 的密度相对于各单层平方模的独立律正比于
$$
                    \prod_{ij}\Phi_N(J_{ij}\sqrt{X_i X_j}).
$$
逐边因子对数超模，仍由非负幂级数可见。故 $X$ 有正关联。点积条件均值为端点两半径的积乘路径上各边 $m_N(J_{ij}\sqrt{X_i X_j})$ 的积，非负且逐点不减。两点积给定全部 $X$ 后的协方差也非负。若两路没有共同边，沿边的独立转动给零。若有一段公共路，先积分公共路以外的四条余支，得到公共路两端方向点积的条件方差乘非负系数。这就证明 (1) 第二行的下界。

最后由共同旋转不变性，写 $W_{ab|cd}=\langle S_a^1 S_b^1 S_c^2 S_d^2\rangle$，则
$$
    \langle (S_a\cdot S_b)(S_c\cdot S_d)\rangle
         =N^2 W_{ab|cd}+N W_{ac|bd}+N W_{ad|bc}.
$$
这是球面配对展开的三种外腿连接，也可对第一根坐标向两根轴的角平分线旋转得到。三项各用 (1) 第一行即得第二行上界。
