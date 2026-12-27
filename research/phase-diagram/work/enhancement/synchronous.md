# 半径可变时的同步正核和插入行列式

研究推导，待复核。取[两份圆周](../anisotropy/replica.md)的有限图与全部非负系数作用，先验可任意逐点独立。以
$$
 P_i=r_i e^{\mathrm i\theta_i},\quad
 P_i'=r_i'e^{\mathrm i\theta_i'},\qquad
                   \theta=\alpha+\eta,\quad \theta'=\alpha-\eta
$$
记两份活动自旋。$X,Y$ 在本页表示实读数，均由非负系数活动余弦词组成再加任意常数。允许同时读许多位置。写 $D_X=X'-X,\ D_Y=Y'-Y$。

## 给定无序半径

令 $\mathcal U$ 记录各点无序半径对。对任意有限批有界实测试 $g_j(\alpha,\mathcal U)$，要求对 $\alpha\mapsto-\alpha$ 为偶，有
$$
     \boxed{\qquad
       E\left[D_X D_Y
              \prod_j g_j(\alpha,\mathcal U)g_j(\eta,\mathcal U)
                                            \mid\mathcal U\right]\ge0 .
            \qquad}                                                \tag{1}
$$
半角可以用双角变换的 Haar 提升。下文全部物理用例都是两份自旋的单值函数。也可将两个差换成偶数个同类差，或者保留没有差的版本。

确实[副本式 (2)](../anisotropy/replica.md#逐点展开)在给定 $\mathcal U$ 后有非负的号系数，负号只随第一块每个 $ss$ 因子出现一次。两个差改成相反次序时的两负号已经抵消。每个非零号积分逐点为偶，角积分是两份相同实积分的平方，第一块因所乘的 $g_j$ 全部为偶，仍消去所有奇数个 $ss$ 的项。由 Taylor 绝对收敛得 (1)。固定功率的有限窗可用相同证明，不把 $\mathcal U$ 内的系数移到角积分以外的不同测度上。

## 物理的磁腿权

取每一枚带号的位置表 $p=(\mathbf x,\boldsymbol\sigma)$，$\sigma_j=\pm1$，记
$$
    W_p=\Re\prod_j P_{x_j}^{(\sigma_j)},\qquad
           p\theta=\sum_j\sigma_j\theta_{x_j},\qquad
         b_p=\prod_j r_{x_j}r'_{x_j}.
$$
上标正号保留原值，负号表示共轭。$b_p$ 恰是 $\mathcal U$ 可测的。定义任意实系数表
$$
                      B(\alpha)=\sum_p k_p b_p\cos(2p\alpha).
$$
同步测试取 $g=1+tB$。则 (1) 给所有实 $t$ 的二次式
$$
    \begin{aligned}
            0&\le 2\operatorname{Cov}(X,Y)
                    +4t\sum_p k_p
                    \left[(E W_p)\operatorname{Cov}(XW_p,Y)
                           - E(XW_p)\operatorname{Cov}(W_p,Y)\right]
                    +t^2 K,\\
            K&=E[D_X D_Y B(\alpha)B(\eta)]\ge0 .                  \tag{2}
    \end{aligned}
$$
这是因为 $B(\alpha)+B(\eta)=2\sum k_p W_p W'_p$。不出现以只有一份半径作归一的虚假权。特别
$$
    \left|\sum_p k_p\{(E W_p)\operatorname{Cov}(XW_p,Y)
                     - E(XW_p)\operatorname{Cov}(W_p,Y)\}\right|^2
                               \le K\operatorname{Cov}(X,Y)/2 .
                                                                    \tag{3}
$$
也允许在 (1) 的不同因子使用不同的表与实系数。

## 与首标量步骤的关系

在[实际温带](interior.md#结论)上对每个固定尺度可以先送周期极限。任意固定的 $B(\alpha),B(\eta)$ 在两份自旋上由同步磁腿组成，例如
$$
             b_p\cos(2p\alpha)
                 =\Re\prod_j P_{x_j}^{(\sigma_j)}
                                  (P'_{x_j})^{(\sigma_j)} .
$$
因此只要沿一列有磁场收敛，且格点二点在磁单位下有严格小于 $3/2$ 的一致短距幂，即可按[同步积分](../../../ising-to-o-n/work/xy-cft/oddgain/neutral.md#磁场极限的正锥)取全部固定阶的极限矩。每个格点出现时每层各一腿，平方可积性来自两份独立层，普通磁矩由[最强平面的有限阶配对](../../../ising-to-o-n/work/phase-diagram/slot.md#二切平面与重复度)控制。该界只有阶数常数 $k^k/k!$ 的额外损失，取任意固定阶时无影响。由 (1) 可以直接使用[两层半和差的定号](../scalar/unit.md#两层半和差上的定号)所需的全部符号。由 (2) 也可对[两端行列式](../scalar/determinant.md#同步余弦的二次式)原样使用 $K/H=O(1)$、$\operatorname{Cov}(X,Y)/H=o(1)$ 推出归一化线性项趋零。这里 $H$ 是该处两端的非零参考协方差。

这些是正性和有限阶磁矩的输入。此处没有假设当前温带自动具有需要的短距幂、远端作用界、真壳预测的强紧性或共形窗口。尤其 (1) 本身不赋予任意**有号差分**的 $X$ 非负性，给定 $\mathcal U$ 后也不能将两份副本的有序半径分别固定。
