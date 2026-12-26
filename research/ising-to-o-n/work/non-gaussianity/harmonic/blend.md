# 任意层间收缩达到最高发散阶的条件

**研究推导，待复核。** 三维最近邻单位球面，零场，偶周期磁化率端点先取周期热力学极限，固定有限 $N\ge3$。沿 W 与可积二荷纪录，取[有号收缩](fock.md)和[主模压强](layer.md#只给主模耦合)的共同子列。以下不要求层边把主磁窗送到主磁窗。先把全部空间和颜色一起收缩，再算出主模和其余模式混合造成的修正。

## 一层的乘积近似

记 $Y=(M,X)$ 是一层自旋的本征模式坐标，$M$ 是主磁窗，$X$ 是其余坐标。$K_0$ 为 $X$ 的协方差，含全部颜色，$\|K_0\|_{\rm op}\le\theta<1$。取独立标准圆复高斯 $z=(z_0,z_1)$，各复坐标的绝对值平方期望为一。定义
$$
    \Psi_R(z)=\mathbb E e^{z_0^{\mathsf T}M+z_1^{\mathsf T} X},
    \qquad
    \widehat\Psi_R(z)=
          (\mathbb E e^{z_0^{\mathsf T}M})e^{z_1^{\mathsf T}K_0 z_1/2}.
$$
则
$$
        \boxed{\quad
          \eta^{N/2}\|\Psi_R-\widehat\Psi_R\|_{L^2}\longrightarrow0 .
              \quad}                                                \tag{1}
$$
这保留原来的主模分布，把余信号换成与主模独立、协方差不变的高斯。两式中的期望均读原图，范数读复高斯。

确实取第二份独立原图，写 $U=M\cdot M',\ B=X^{\mathsf T}X'$。有
$$
 \begin{aligned}
       \|\Psi_R\|_2^2&=\mathbb E e^{U+B},\\
       \|\widehat\Psi_R\|_2^2
               &=(\mathbb E e^U)\det(I-K_0^2)^{-1/2},\\
       \langle\Psi_R,\widehat\Psi_R\rangle
               &=\mathbb E e^{U+X^{\mathsf T}K_0 X/2}.
 \end{aligned}
$$
各式是圆复高斯的指数向量内积。前两式除以 $\mathbb E e^U$ 后，都趋于 $\prod_{j\ge2}(1-\ell_j^2)^{-N/2}$，由[双层全压强](terminal.md)和空间谱平方尾。末式同除后只保留 $K_0$ 的前几根正极限特征值。由[主模倾斜图的联合收敛](layer.md#只给主模耦合)，在这几根上 $X$ 收敛到独立的对应高斯。Fatou 再送模式数趋于无穷，下极限至少为上面同一乘积。上极限由 Cauchy 给出。最后用 $\mathbb E e^U\asymp\eta^{-N}$，即得 (1)。

## Schur 补

取任意固定 $m\ge2$ 层，直和仍写 $Y=(M,X)$，$\mathcal K$ 为 $m$ 份 $K_0$ 的直和。令 $\mathcal B$ 为任意实对称收缩，**每层对角块均为零**，按主、余模另分块为
$$
        \mathcal B=\begin{pmatrix}C&D^{\mathsf T}\\ D&S\end{pmatrix},
        \qquad T=\mathcal K^{1/2}S\mathcal K^{1/2}.
$$
这里矩阵均可随图任意变化，$T$ 表当前矩阵。令
$$
       A=C+D^{\mathsf T}\mathcal K^{1/2}(I-T)^{-1}\mathcal K^{1/2}D .
$$
有关于 $\mathcal B$ 一致的等价
$$
 \boxed{\quad
    \eta^{mN/2}\mathbb E e^{Y^{\mathsf T}\mathcal B Y/2}
        =\eta^{mN/2}\det{}_2(I-T)^{-1/2}
                          \mathbb E e^{M^{\mathsf T}A M/2}+o(1).
      \quad}                                                       \tag{2}
$$
其中 $A\succeq-I$ 且
$$
         \frac{1-\theta}{1+\theta}(I-C)
                              \preceq I-A\preceq I-C .              \tag{3}
$$

用[联合圆复边缘及其收缩 (2)](fock.md#一个有限维的复高斯估计)，将所有模式都放入 $Z=(Z_i)$，令 $\mathbb E ZZ^{\mathsf T}=\mathcal B,\ \mathbb E ZZ^*=I$。则 (2) 左边为
$\mathbb E_Z\prod_i\eta^{N/2}\Psi_R(Z_i)$。每一层的二次均值范数都有界，由 (1) 和该收缩式可同时换成 $\widehat\Psi_R$。换后先作复高斯积分，等价于用 $m$ 份独立余高斯替换 $X$ 再算层作用。若担心交换积分，可先把每层余高斯截到球上。截断的全纯报告在二次均值收敛到不截断者，直接在两份余高斯的内积中用正被积式和 $\|K_0\|<1$。层作用一侧用单调收敛即可。
对余高斯作实二次积分，$I-T\succ0$，一次迹因层对角块为零而消失，得到 (2)。

最后 $I-\mathcal B\succeq0$。用 $\mathcal K^{1/2}$ 夹住余块行列，得半正定阵
$$
       \begin{pmatrix}
         I-C&-D^{\mathsf T}\mathcal K^{1/2}\\
         -\mathcal K^{1/2}D&\mathcal K-T
       \end{pmatrix}.
$$
因为
$$
              0\preceq\mathcal K-T
                      \preceq\frac{2\theta}{1+\theta}(I-T)
$$
（代入 $\mathcal K\preceq\theta I,\ T\succeq-\theta I$），把右下块增大至最后一项再取 Schur 补即得 (3)。下界 $A\succeq-I$ 由 $A\succeq C$。

## 最高阶及过渡系数

设 $C$ 沿子列趋于 $C_*$。令 $r=\dim\ker(I-C_*)$，则 $r\le mN/2$。若 $r<mN/2$，(2) 两侧都趋于零。若 $r=mN/2$，必有 $C_*=2J-I$，$J$ 为 $\ker(I-C_*)$ 的正交投影，$J_{ii}=I_N/2$。且 $\|D\|_{\rm op}\to0$。这些结论分别由[投影维数 (1)](partial.md#临界空间的维数)及
$D^{\mathsf T}D\preceq I-C^2$ 得到。

记 $A$ 的最大 $r$ 个特征值为 $\lambda_j$，相应标准正交列为 $p_j$。按 (3) 它们恰是趋于一的那些特征值。可再取子列使
$$
      p_j\to p_j^*,\qquad
      (1-\lambda_j)/\tau\to b_j\in[0,\infty],\qquad
                             T\to T_*\quad\text{在二范数下}.
$$
$T$ 的取法见[余空间谱截断](fock.md#主模以外的任意收缩)。在 $r=mN/2$ 时有
$$
 \boxed{\quad
   \begin{aligned}
      \lim_R\eta^{mN/2}\mathbb E e^{Y^{\mathsf T}\mathcal B Y/2}
       &=\frac{\det{}_2(I-T_*)^{-1/2}}{(4\pi)^{r/2}}
         \int_{\mathbb R^r} e^{-\sum_j b_j u_j^2/2}
                   \prod_i\mathcal L\left(
                        \pi_i\sum_j p_j^* u_j\right)\,du .
   \end{aligned}
    \quad}                                                         \tag{4}
$$
$\pi_i$ 是第 $i$ 层的主模坐标映射。若某个 $b_j=\infty$，积分计零。因此达到严格正的最高阶只可能在 $mN$ 为偶数，且 $C$ 自己最大的 $mN/2$ 个特征值离一均为 $O(\tau)$。反过来，满足这两项的任意序列在该单位下都有正下界。这是因为 (3) 及极小极大原理使这组距离对 $A$ 和 $C$ 相互可比。

给出主模积分的细节。在 $\mathbb E e^{M^{\mathsf T}A M/2}$ 中，每个 $\lambda_j\to1$ 的模式用 $u_j/\eta$ 作标准高斯积分，其它正特征值用普通标准高斯积分，非正的二次项保留不动。把各层的实磁源合成 $h=(h_i)$，则
$$
       \eta h=\sum_{j=1}^r\sqrt{\lambda_j}\,p_j u_j+\eta h_0 ,
$$
其中 $h_0$ 是其余正模式给的源，和前一项正交。提出 $\prod_i e^{|h_i|^2/2}$ 后，主积分出现
$$
        (2\pi)^{-r/2}\eta^{-r}
         e^{-\sum_{j=1}^r(1-\lambda_j) u_j^2/(2\tau)}
                      \prod_i l_R(h_i),\qquad
          l_R(y)=e^{-|y|^2/2}\mathbb E e^{y\cdot M_i} .
$$
$h_0$ 所用高斯的密度乘上 $e^{|h_0|^2/2}$ 后仍有统一高斯尾。由[单层剖面](layer.md#只给主模耦合)，$\prod_i l_R(h_i)\le C e^{-c|u|^2}$。故上述主模期望为 $O(\eta^{-r})$，证明严格小于最高维数时的断言。

在 $r=mN/2$ 时，$D\to0$，故 $A\to C_*$。余下 $r$ 个主模特征值全趋于负一，$h_0=0$。在各自 $h_i$ 实场下，其余主模特征方向与 $h$ 正交，故由[强场下的中心极限](../largefield/pressure.md#初始强场的重叠)联合趋于标准实高斯。保留的负二次项有界，极限的积分给 $2^{-r/2}$。将 $u$ 的积分用上面的高斯界支配，连同 (2) 即得 (4)。

(2) 的误差在统一的最高阶单位下趋零。当 $r<mN/2$ 时，这不足以确定 $\eta^r$ 单位的首项。主余分裂且各层投影另满足维数等号时，可改用[低维片公式 (2)](partial.md#临界空间的维数)。
