# 横截面传递谱与大电荷判据

以下归约既不假设临界指数存在，也不预设标度极限的唯一性。三维格点取任意固定 $0<\beta<\infty$。令 $B_R=[-4R,4R]^2\cap\mathbb Z^2$，$L=2R+2$。在 $[0,L]\times B_R$ 两个端平面把自旋分别固定为角 $0,\varphi$，其余边界自由。端面内部的常数能量可任取，所有相位比值不变。记对数配分函数在 $\varphi=0$ 处负二阶导数为 $\mathcal T_R$，与[两端柱体](../os/vector/twist.md)完全同一几何。

**结论。** 令 $E_q(R)$ 为无限长同一自由横截面柱体中相对于中性基态的格点传递能量，正整数 $q$ 为整体 $O(2)$ 旋转的电荷。若 $\mathcal T_R$ 无界，存在 $R_j\to\infty$、$q_j\to\infty$ 和绝对常数 $C<\infty$ 满足

$$
\tfrac12\mathcal T_{R_j}\le q_j\le 2\mathcal T_{R_j},\qquad
R_j E_q(R_j)\le C q\quad(1\le q\le q_j).\tag{1}
$$

所以只要能证明

$$
\limsup_{q\to\infty}\liminf_{R\to\infty}
\frac{R E_q(R)}q=\infty,\tag{2}
$$

就有全尺度 $\sup_R\mathcal T_R<\infty$。其中只要求先对每个固定大荷做长尺度下界。结合[两端扭转的四阶亏损](../os/vector/twist.md)，(2) 在临界点会给出非高斯极限的存在性，并排除所有具有非接触二点函数的高斯子列。本文没有证明 (2)。

## 传递算子

令 $\omega,\omega'$ 为一整层的角，积分按层上积 Haar 概率。设 $U(\omega)=\beta\sum_{\{x,y\}\subset B_R,\ x\sim y}\cos(\omega_x-\omega_y)$。记核

$$
K(\omega,\omega')=\exp\left(\frac{U(\omega)+U(\omega')}2+
\beta\sum_{x\in B_R}\cos(\omega_x-\omega'_x)\right).
$$

这是紧、正定、自伴算子。事实上中间卷积核的 Fourier 系数是正数 $\prod_x I_{n_x}(\beta)$，左右乘函数 $e^{U/2}$ 均可逆。最大特征值 $\lambda_0$ 单重，正的单位基态 $\psi_0$ 在整体旋转下不变。令 $P_q$ 为层 Fourier 指标满足 $\sum_x n_x=q$ 的正交投影。其上算子范数为 $\lambda_q>0$，定义

$$
E_q(R)=\log(\lambda_0/\lambda_q).
$$

这些量随 $R$ 变，$E_0=0$，$E_q=E_{-q}$，非零荷有 $E_q>0$。在每个扇区的 Fourier 基中，$K$ 的矩阵元非负，因 $e^{U/2}$ 有非负 Fourier 系数。可以选取系数逐项非负的 $\lambda_q$ 特征函数。具体以最大 Rayleigh 商向量的 Fourier 系数取模即得。此特征函数连续，且在全零层取正值。后一点也可由非负 Fourier 系数的 Fejér 平均看出。

在同一截面允许任意长度 $n\ge2$，记

$$
Z_n(\varphi)=K^n(\mathbf0,\boldsymbol\varphi),\qquad
b_q(n)=\int e^{-\mathrm i q\varphi} Z_n(\varphi)\frac{d\varphi}{2\pi},
\qquad t_n=-(\log Z_n)''(0),
$$

其中角为常数的层用黑体表示。$Z_n$ 就是取端层各半边界能量的配分函数，$t_L=\mathcal T_R$。由谱分解，置 $w_q=P_q K(\cdot,\mathbf0)$，则

$$
b_q(n)=\langle w_q,K^{n-2}w_q\rangle\ge0,\qquad
b_q(n)^{1/n}\longrightarrow\lambda_q.
$$

符号约定交换 $q$ 与 $-q$ 无影响。极限使用了 $w_q$ 在最大特征空间上投影非零，正由上段的取值保证。特别地对于 $n\ge k\ge2$，

$$
b_q(n)\le \lambda_q^{n-k} b_q(k),\qquad
Z_n(0)\ge \lambda_0^n\psi_0(\mathbf0)^2.\tag{3}
$$

## 对齐边界的精确归一化

还有反向上界

$$
Z_n(0)\le \exp(2\log(2)\,t_n)\lambda_0^n\psi_0(\mathbf0)^2.\tag{4}
$$

考虑同一无限柱体的自由极限。正传递核的基态给单层密度 $\psi_0(\omega)^2$，间距 $n$ 的两层联合密度为 $\lambda_0^{-n}\psi_0(\omega)K^n(\omega,\omega')\psi_0(\omega')$。这些公式由有限柱体两侧长度同时趋于无穷得到，端向量与基态内积非零，末次乘连续核使密度收敛可逐点取值。按[正交钉扎负比较](../ising-ii/annulus/twist.md#正交钉扎的负比较)，在两层分别全取 $0$ 和 $\pi/2$ 时，联合密度不超过两个边缘密度之积。因此

$$
Z_n(\pi/2)\le \lambda_0^n\psi_0(\mathbf0)^2 .
$$

再用[相对角零点分解](phase/angle.md)给出的 $\log[Z_n(0)/Z_n(\pi/2)]\le2\log(2)t_n$ 即得 (4)。这里控制的是中性基态和端点的重叠，无需假设自由层与固定层的密度比一致有界。

## 傅里叶系数与凸性

按[相对角分解](phase/angle.md)，$Z_n(\varphi)/Z_n(0)$ 为若干因子 $1-p+p\cos\varphi$ 的极限，$0\le p\le1/2$，并且 $\sum p$ 在逼近中趋于 $t_n$。因此 $b_q(n)/Z_n(0)$ 是一组独立变量的和的概率质量，理解成逐点极限即可。每个变量按概率 $p/2,1-p,p/2$ 取 $-1,0,1$。这组质量对 $q$ 对数凹，没有内部缺口，卷积保留该性质。例如，其 Toeplitz 矩阵所有二阶子式非负，卷积对应矩阵相乘，故由二阶 Cauchy–Binet 得出。取极限及 $n$ 次根，得到 $\lambda_q^2\ge\lambda_{q-1}\lambda_{q+1}$。即 $E_q(R)$ 对整数荷凸，$E_q(R)/q$ 随正整数 $q$ 不减。

令 $N$ 为上述和中非零项数。它的均值为 $t_n$，方差不超过 $t_n$。这里可以先沿一个子列令有限逼近的计数分布收敛，因二阶矩一致有界，均值收敛，再由 Fatou 取二阶矩上界。条件于 $N$ 为独立等概率符号之和的性质也在极限中保持。若 $t_n\ge8$，至少一半概率落在 $[t_n/2,2t_n]$，故其中某整数 $q$ 的计数概率至少为 $1/(4t_n)$。取全部符号同为正，得

$$
\frac{b_q(n)}{Z_n(0)}\ge\frac{2^{-2t_n}}{4t_n},
\qquad t_n/2\le q\le 2t_n.\tag{5}
$$

用 (3)–(5)，取 $n=L$、$k=L/2$，并用 $b_q(k)\le Z_k(0)$，得

$$
\frac L2 E_q(R)
\le 2\log(2)\,[t_L+t_{L/2}]+\log(4t_L).\tag{6}
$$

## 较短柱体与纪录半径

当 $R\ge16$，令 $r=\lfloor R/8\rfloor$。将较短柱体的第一端面分为至多 $C_0$ 个贴片，每片位于以某一端点为中心的半径 $r$ 立方体中。另一端在距离 $R+1$ 的平面，故在相应半径 $4r$ 的立方体外。先在自由柱体的两端面上分别施加大小 $s$ 的正场，把第一端写成 $u=\sum_\alpha u_\alpha$，第二端场记为 $v$。由横向核随正场减小，

$$
T(u,v)\le\sum_\alpha T(u_\alpha,v).
$$

每个读数用[角曲率单调性](phase/rayleigh.md)把柱体补成足够大的自由盒，再增大两组场至分别锁住整个半径 $r$ 的内盒和半径 $4r$ 盒之外的所有点。由[环带压到标准柱体](../os/vector/twist.md#把三维环带压到一个标准柱体)，每一项至多 $6\mathcal T_r$。令 $s\to\infty$，得

$$
t_{L/2}\le 6C_0\mathcal T_r.
$$

若 $\mathcal T_R$ 无界，挑创纪录的半径，较短柱体的右端至多 $6C_0 t_L$。式 (6) 与整数凸性给 (1)。

## 未证的能量加强

初步的格点下界可直接由虚角度得到。对 $s\ge0$，把端角 $-\mathrm i n s$ 等距分摊到各层，实角恒等式由配分函数的解析性延续。逐边取模得

$$
b_q(n)e^{n s q}
\le Z_n(-\mathrm i n s)
\le Z_n(0)\exp\{n\beta |B_R|(\cosh s-1)\}.
$$

令 $n\to\infty$ 后优化，

$$
E_q(R)\ge q\,\operatorname{arsinh}\!\left(\frac{q}{\beta |B_R|}\right)
-\beta |B_R|\left(\sqrt{1+\frac{q^2}{\beta^2|B_R|^2}}-1\right).
$$

对 $q\ll R^2$ 这只有 $q^2/R^2$ 的量级。式 (2) 需要先在大横截面中得到 $1/R$ 能标，并使其系数相对 $q$ 超线性。另一个充分条件是对每个固定 $s>0$ 有 $\limsup_{R\to\infty}\sup_{q\ge0}(s q-R E_q(R))<\infty$，即在 $s/R$ 大小的固定化学势尺度上控制全部电荷的相对自由能。此式尚未证出。
