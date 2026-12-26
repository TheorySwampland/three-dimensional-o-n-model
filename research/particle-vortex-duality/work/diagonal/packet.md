# 每胞一次的长波角标号

**研究推导，待复核。** 为了在[共同尺度](simultaneous.md)上使用有界截断，不需要全体矩随阶数的统一增长估计。以下先取固定间距的物理立方胞，每胞只读一次角的线性平均。其平方就只需每胞两枚荷，常数可以按胞数作指数控制。

## 格网与乘积二范数

取物理胞宽 $d$，即每边 $\ell=5^N$ 个格步。胞壁在原格站点，中心在对偶站，原点取一胞中心，胞用 $j\in\mathbb Z^3$ 编号，中心的物理位置 $dj$。选择 $\delta<d/20$。固定光滑非负径向窗 $\psi$，积分一，支撑半径小于 $d/10$，令
$$
     D_j=\frac{\sum_x\psi(\epsilon x-dj) C_1^\delta(x)}
                    {\sum_x\psi(\epsilon x-dj)},\qquad
     V_j=D_j\bar U_1,\qquad E V_j=\gamma_{\epsilon,1} .
$$
以下取[单位平台正的普通质量](longitudinal.md#结论)。先每层热力学极限，$N$ 充分大。对任一有限胞集 $I$，
$$
                     \boxed{\quad E\prod_{j\in I}|D_j|^2
                                            \le C^{|I|} .\quad}    \tag{1}
$$
$C$ 与胞数、相对位置及格距无关。

**证明。** 展开各胞内的两重平均，每胞出现 $+1,-1$ 两枚荷，表记为 $q_j$，允许同点。各 $\delta$ 球连同一格扩大完全在本胞内。按[局部梯度配方 (3)](coat.md#矩恒等式)，单项期望是
$$
             z\left(\sum_j q_j\right)\prod_j c_j
$$
其中 $c_j>0$ 只依赖本胞位置。只在这个**未经 Coulomb 扣除**的 $z$ 上应用[原周期棋盘 (3)](../bound/chess.md#带实面源的棋盘)。单胞复制后的代价按[镜像八胞 (2)](../bound/chess.md#结论)给出
$$
        z\left(\sum_j q_j\right)
              \le \prod_{j\in I} C_0 e^{-E(q_j)/(2c)-\mathcal D(q_j)} .
$$
确实本胞内任一荷距胞壁有固定正下界，八份表只有不同胞之间的交叉项，故可按[截断回路分离](constellation.md#截断回路)及 Green 交叉项作这个替换。每次比较只有同一胞的八份副本，故 $C_0$ 不读 $|I|$。对空胞不作收费。

将 $c_j$ 乘回，按[矩恒等式 (2)](coat.md#矩恒等式)，每胞上界变成 $C_1\epsilon^{-2\Delta_1}e^{-\mathcal D(q_j)}$。内距为 $s_j$ 时至多 $C_2(\epsilon+s_j)^{-2\Delta_1}$，由[近对角幂次](smear.md#碰撞界)的确定回路估计。逐胞取平均，每胞都有共同上界，得 (1)。这不需要 $|I|$ 个任意接近的点共用一个棋盘胞。

## 固定间距抽样

$L\to\infty$，$r=L/\epsilon$，取光滑紧支实径向 $f$，$\int f=1$。写
$$
    a_j=\frac{d^3}{\gamma_{\epsilon,1}L^{5/2}}f(dj/L),
          \quad T_L=\sum_j a_j\operatorname{Im}V_j,\qquad
          P_L=\prod_j(1+i a_j\operatorname{Im}V_j),\quad
          A_L=\operatorname{Im}P_L .
$$
下标 $L$ 省去 $\epsilon$。在格距与长度的任意共同序列都有
$$
       \|T_L-\Phi_{1,r}^\delta(f)\|_2\to0,\qquad
         \frac1{\sqrt L}\sum_j a_j\operatorname{Re}V_j
                              \longrightarrow 1 \quad\text{按二范数}. \tag{2}
$$
这里只是空间抽样，不抽取随机子集。两种物理位置权的总变差一致有界，重标后同样弱收敛到 $f(x)\,d^3x$。在固定紧盒内相对于重标格点体积元还有共同上界，因为各胞的 $\psi$ 及其归一化固定，胞内位置仍在一只有固定正体积的球中求和。将 (2) 第一式平方展开，在宏观距离至少 $\eta$ 处，重标二点及一阶差商由[留隙界 (4)](lock.md#从分离值控制更远处)控制，故各项对权差的积分趋零。另一部分由[共同尺度的近对角估计](simultaneous.md#共同尺度)至多 $C\eta^2+O(L^{-2})$。第二式在减去均值后同理估计，另有 $1/L$，均值为胞心 Riemann 和。

## 用乘积代替正弦

记 $\dot A_L$ 为将所有显式 $V_j$ 同乘 $e^{is}$ 后在 $s=0$ 求导。则
$$
  \boxed{\begin{aligned}
      \|P_L-e^{iT_L}\|_2&=O(L^{-1}),\\
      E\dot A_L/\sqrt L-E\cos T_L&=o(1).
  \end{aligned}}                                                     \tag{3}
$$
确实 $\sum_j a_j^2=O(L^{-2}),\ \sum_j|a_j|=O(\sqrt L)$。由 (1)，
$$
        1\le E|P_L|^2\le\prod_j(1+C a_j^2)\le1+C'L^{-2}.
$$
故 $|P_L|$ 与一的二范数差为 $O(L^{-1})$。辐角用 $\sum_j\arctan(a_j\operatorname{Im}V_j)$，因 $|\arctan s-s|\le C s^2$，与 $T_L$ 的一范数差为 $O(L^{-2})$。用 $|e^{iu}-1|^2\le C|u|$ 得第一式。同一估计对删去一个因子的乘积成立。求导时逐项用
$$
           i a_j\operatorname{Re} V_j
                         \prod_{k\ne j}(1+i a_k\operatorname{Im}V_k).
$$
把所乘的积换成 $e^{i T_L}$，二范数代价至多 $C(L^{-1}+|a_j|)$。对 $\operatorname{Re} V_j$ 只用 (1) 的单胞二范数，求和再除以 $\sqrt L$ 后误差趋零。此时取虚部，按 (2) 得第二式。特别 $E|A_L|^2$ 一致有界。由于 $f,\psi$ 径向且格网以一胞为中心，$A_L$ 是立方标量。
