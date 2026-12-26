# 从全空间压力推出全部闭场的大偏差

**研究推导，待复核。** 本页是独立的推论。只用实磁源极限、指数紧性及[局域凸组合](laminate.md#一个连续切割)。无需假定恒源方程状态无一阶转变，不假定极限率函数的严格凸性。特别可在任意质量折点分别用于满足输入的各份全空间概率。

## 压强输入

取速度 $s_L\to\infty$ 的向量随机分布 $Y_L$。对任一实光滑紧支测试要求
$$
   \lim s_L^{-1}\log E\exp(s_L Y_L(F))
    = {\cal P}(F)=\sup_{\operatorname{div} v=0}
                  \left(\langle F,v\rangle-\int A(v)\right)
    =\inf_{\phi\in C_c^\infty}\int G(F+\nabla\phi).
                                                                    \tag{1}
$$
这里 $G=G(t,\cdot),A=A(t,\cdot)$ 为[物理恒源的凸共轭](../convex/constant.md#结论)，可用任何有相同二次夹逼、反号置换对称及归一的双共轭。若 $Y_L$ 在强分布拓扑指数紧，则满足速度 $s_L$ 的完整大偏差原理，率为
$$
       \boxed{\qquad
      {\cal R}(v)=\int A(v(x))dx\quad
               (v\in L^2,\ \operatorname{div}v=0)
       \qquad}                                                      \tag{2}
$$
其它点为 $+\infty$。强弱拓扑均可用。

对单位磁通，$s_L=L^3,\ Y_L(F)=L^{-3}J(F(\cdot/L))$，或用同列 $J_N$，真空有 Maxwell 上界。固定物理盒中总变差有界的中性点表，亦有[整张实源表上界 (4)](intensity.md#通过点荷时的锐上界)。因此这些律的指数紧性由[局部 Fourier 系数](induction.md#指数紧性和率上界)直接给出，不需先有 (1)。率函数的好性、指数 Markov 与闭集上界也由该处证明，换成相应 $A,G$ 即可。

## 足够多的可微源

固定球半径 $B_0$，给任意 $\eta>0$。可以选择**有限个** $G$ 的可微点 $H_\alpha$，$b_\alpha=\nabla G(H_\alpha)$，使每个 $|v|\le B_0$ 均有
$$
  v=\sum\lambda_\alpha b_\alpha,\qquad
  \sum\lambda_\alpha A(b_\alpha)\le A(v)+\eta,
    \qquad \lambda_\alpha\ge0,\quad\sum\lambda_\alpha=1 .
                                                                    \tag{3}
$$
证明与[周期样本表 (1)](laminate.md#一张有限的周期表)相同。取足够大源球，使其球面上 $G(H)-H\cdot v>4$。有限凸函数的可微点稠密，在稍大球内斜率有界，故用可微点的支撑平面在该球上一致从下逼近 $G$，误差至多 $\min(1,\eta)$。这些平面的截距恰为 $-A(b_\alpha)$。最大分片线性函数减去 $H\cdot v$ 的极小点在球内，活跃斜率的凸包给 (3)。另加 $H=0$，该处由 $G$ 的二次上界可微，梯度零。按仿射消元每次只需四个斜率。此处只取**源函数的可微点**，没有要求 $A$ 可微，$v$ 可以处在任一平坦区内部。

## 一个几乎取等的实偏置

由[有限费用场的逼近](induction.md#有限代价场的逼近)，只需对光滑紧支闭场 $v$ 证明弱开集下界。给定有限测试 $F_j$ 及弱邻域
$|Y(F_j)-\langle F_j,v\rangle|<\delta$。选固定立方 $D$ 包含支撑，按 (3) 和[连续切割](laminate.md#一个连续切割)构造 $w$，在 $D_\alpha$ 内等于 $b_\alpha$，例外区域体积至多 $\tau$。先固定 $\eta$ 及可微点表，$\tau$ 随后可以任意小。令
$$
       H(x)=H_\alpha\text{ 于 }D_\alpha,\qquad
       H(x)=0\text{ 于其它处},\qquad
                     w_*(x)=\nabla G(H(x)).
$$
$w_*$ 不要求自身闭。由 (1) 的闭试探 $w$、点态共轭关系和例外区域界，
$$
 \begin{aligned}
        0&\le\int G(H)-{\cal P}(H)\le C\tau,\\
        \left|\langle F_j,w_*-v\rangle\right|&\le C\tau,\qquad
        \int(H\cdot w_*-G(H))\le\int A(v)+\eta|D|+\tau .
 \end{aligned}                                                       \tag{4}
$$
此处 $\mathcal P$ 按连续的凸变分式定义在 $L^2$ 上。上确界、下确界两式在 $L^2$ 上相同，因二者是梯度商空间上连续凸函数及其双共轭，见[凸对偶](induction.md#有限代价场的逼近)。还没有把随机分布直接作用于阶梯函数。

取小 $r>0$。因 $H$ 只取固定有限多个可微值，$F_j$ 及 $H$ 有共同上界、支撑有共同体积界，对 $U=\pm F_j,H$ 有
$$
     \frac{{\cal P}(H+rU)-{\cal P}(H)}r
             \le\langle U,w_*\rangle+o_{r\downarrow0}(1)+C\tau/r .
                                                                    \tag{5}
$$
小量与切割几何及 $\tau$ 无关，这是使用有限表的原因。先让其小于 $\min(\delta/8,\eta)$，再取 $\tau$ 小。最后以一份足够近的光滑紧支 $H'$ 替换所有作为测试的 $H$，包括 (5) 中 $U=H$ 的测试。右端仍用原来的 $H,w_*$；由 $L^2$ 连续性误差可任意小。

按 $e^{s_L Y_L(H')}$ 改权后，用 (1)、(5) 作单方向指数 Markov，在目标弱邻域内且
$Y_L(H')\le\langle H,w_*\rangle+4\eta$
的概率趋一，补集指数小。换回原概率，体积对数下极限至少
$$
       {\cal P}(H')-\langle H,w_*\rangle-4\eta
               \ \ge\ -\int A(v)-\eta |D|-C\tau-5\eta .
$$
令 $\eta$ 任意小，得到开集下界。指数紧性及紧集上的强弱拓扑一致性提升为强开集结论。每次选择偏置后都固定它再取 $L\to\infty$，因此没有要求随机场在越来越快振荡的测试上有一致光滑性。

由此，任意沿列只要能从上下两个质量端点夹得 (1)，便同样有 (2)。不需要先对每一份中间态分别构造倾斜后的局部 Gibbs 分解。
