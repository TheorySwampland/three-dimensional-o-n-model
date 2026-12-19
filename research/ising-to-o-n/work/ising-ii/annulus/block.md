# 多个隐藏点共用内部网络的比较

## 有限图定理

考虑[平面接缝](../seam.md)中的半图。把隐藏平面点分成任意多个互不交叠的块。每一块有顶点 $x_1,\ldots,x_k$，其中 $k$ 任意。它们可在同一张任意有限铁磁 XY 网络内相连，包括彼此直接有边。该网络还有一个外部记录端点 $z$。除这些端点外没有外接边。各 $x_i$ 另以强度 $c_{ij}\ge0$ 接到共同记录 $m_j$。不同块可共用 $m,z$，其余背景任意铁磁。以下数均逐块计算。

* $a_i$ 为该网络中 $x_i,z$ 的零场自由关联。
* $b_i$ 为将除 $x_i$ 以外的所有端点合为一个端点后，$x_i$ 与合并点的关联。合并点包括 $z$。
* 置 $a=\max_i b_i$，$B=\sum_i b_i$。

对每个固定 $K\ge1$，存在与块数、各块大小及内部图无关的 $\varepsilon_K>0$。若各块满足
$$
a\le K\min_i a_i,\qquad
B+\sum_{ij}c_{ij}\le\varepsilon_K,
\tag{1}
$$
则有
$$
\frac{\int A_z(m) A_{z'}(m)\,dm}{\int A_0(m)^2\,dm}
\le\frac{\int B_z(m) B_{z'}(m)\,dm}{\int B_0(m)^2\,dm}.\tag{2}
$$
这里的 $z,z'$ 在全图公式中均为所有外部记录的向量。每个块自身只接到其中一个坐标。此定理允许不同 $x_i$ 共用未观测的内部自旋，和[多外端单隐藏点](rotation.md)的结论互补。条件 (1) 对总接线关联及可比性有实质限制，尚未覆盖三维格上的大块。

以下所有无下标常数允许依赖 $K$。由增加铁磁边作合并及 Ginibre 比较，$a_i\le b_i$。所以 $a/K\le a_i\le b_i\le a$，$ka\le K B$。若 $a=0$，下文的角密度是常数，可直接取零转角。

## 一块的角密度

令 $z$ 为零角，积分所有内部自旋后，记 $x=(x_1,\ldots,x_k)$ 的归一化密度为 $T$。用归一化 Haar 测度，写
$$
T(x)=\sum_{\nu\in\mathbb Z^k}\kappa_\nu e^{i\nu\cdot x},
\qquad
N(\nu)=\sum_i\nu_i,
\qquad
q(\nu)=\|\nu\|_\infty+|N(\nu)|.
$$
角密度的 Fourier 系数是原零场图中电荷为 $(\nu,-N(\nu))$ 的关联，因而 $\kappa_\nu\ge0$，$\kappa_{-\nu}=\kappa_\nu$，$\kappa_{e_i}=a_i$。这些有限图密度光滑，下文还会给出一致的绝对可和界。

### 接线投影

对每个固定非负整数 $p$，
$$
\begin{aligned}
\sum_{\nu\ne0}(1+q(\nu))^p\kappa_\nu&=O_p(B),\\
\sum_{\nu_i\ne0}(1+q(\nu))^p\kappa_\nu&=O_p(a),\qquad
\sup_{\nu\ne0}(1+q(\nu))^p\kappa_\nu=O_p(a).\tag{3}
\end{aligned}
$$

先令 $S=\sum\kappa_\nu=T(0)$。固定除 $x_i$ 以外的全部端点为零，$x_i$ 的条件密度属于[二端角核](network.md)，第 $l$ 个 Fourier 系数至多为 $b_i^{|l|}$。故
$$
\sum_{\nu_i=l}\kappa_\nu\le S b_i^{|l|}.
$$
于是 $S-1\le S\sum_i 2b_i/(1-b_i)=O(B)S$，充分小时 $S=1+O(B)$。对 $\|\nu\|_\infty$ 的所有固定次幂同样作并集界。另将全部 $x_i$ 合为一个端点、令 $z$ 变化，所得第一个系数为
$$
b_z=\frac{\sum_{N(\nu)=1}\kappa_\nu}{\sum_{N(\nu)=0}\kappa_\nu}\le S-1=O(B).
$$
再次使用二端角核，$\sum_{N(\nu)=l}\kappa_\nu\le S b_z^{|l|}$。这证明 (3) 第一行。

为证第二行，使用[复 Wick 上界中只选第一条外腿的步骤](../../loop/overlap.md#极点以内)。对 $\nu_i>0$，令 $G_{ij}$ 为原图 $x_i,x_j$ 的自由关联，则
$$
\kappa_\nu\le
 N(\nu)_+ a_i\kappa_{\nu-e_i}
 +\sum_{j:\nu_j<0}|\nu_j| G_{ij}\kappa_{\nu-e_i+e_j}.\tag{4}
$$
这里 $N_+=\max(N,0)$，重复的外腿分别有标签。负的 $\nu_i$ 用整体反号。因为 $G_{ij}=\kappa_{e_i-e_j}$，故 $a_i+\sum_{j\ne i}G_{ij}\le S b_i$。乘以 $(1+q)^p$ 后求和，(4) 每次平移改变 $q$ 至多二，标签数由常数倍 $1+q$ 控制。用已证第一行及 $\kappa_0=1$ 即得第二行。特别地，$T=1+O(B)$ 一致成立。

### 移动单一外端

分别取 $z,z'$ 为 $-\alpha,+\alpha$，$|\alpha|\le\pi/2$。这只需将本块所有角转到两端的中点，在局部计算后可转回。记
$$
F(x)=T(x+\alpha\mathbf1),\quad
G(x)=T(x-\alpha\mathbf1),\quad
s=|\sin\alpha|,\quad
d_\nu=\widehat{F-G}(\nu)=2i\kappa_\nu\sin(N(\nu)\alpha).
$$
在系数上分成 $d=L+H$，$L$ 只保留 $\nu=\pm e_i$，$H$ 为其余项。记 $d_i=d_{e_i}$，$D_i=|d_i|=2a_i s$。则
$$
\|d\|_1=O(Bs),\qquad
\|H\|_\infty=O(a^2s),\qquad
\sum_{\nu_i\ne0}|H_\nu|=O(a B s).\tag{5}
$$
第一项由 (3) 和 $|\sin(N\alpha)|\le|N|s$。对其余两项，只考虑 $N\ne0$ 且 $\nu\ne\pm e_i$ 的高阶项。在 (4) 各项中，剩下的荷向量均非零。故用 (3) 对剩余系数取带权上确界得 $O(a)$，取带权总和得 $O(B)$，再乘 $O(a)s$ 即得 (5)。

## 二阶及以上 Fourier 系数的求和

为控制大块中的误差，下面给出一个不损失维数因子的估计。给定系数列 $U$，假设对任意 $\xi\in\mathbb Z^k$、$i$、符号 $\tau,\sigma\in\{\pm1\}$，有
$$
\sum_{j:\|\mu\|_1=\|\xi\|_1+2}|U_\mu|\le M,
\qquad
\mu=\xi+\tau e_i+\sigma e_j.\tag{6}
$$
对 $r_i\ge0$，$R=\sum_i r_i\le1/4$，有
$$
\sum_{\|\mu\|_1\ge2}(1+\|\mu\|_1)^p |U_\mu|\prod_i r_i^{|\mu_i|}
\le C_p M\sum_i r_i^2.\tag{7}
$$
事实上，从 $\mu$ 拿出两条有符号的腿，不发生抵消，至少有一种拿法。对固定的 $\xi$，把 (6) 中的四种符号求和，得到关于 $i,j$ 的非负对称矩阵，行和至多 $4M$。以 $r_i r_j$ 加权并求和，代价至多 $4M\sum r_i^2$。剩下的 $\xi$ 用 $\sum_{\|\xi\|_1=l}\prod r_i^{|\xi_i|}\le(2R)^l$ 即得。

本证明使用两次 (6)。

* $U=\widehat{T^2}$ 可取 $M=O(a)$。因 $\mu_i\ne0$，(3) 给出 $\sum_{\mu_i\ne0}\widehat{T^2}_\mu\le 2S\sum_{\nu_i\ne0}\kappa_\nu=O(a)$。同时 $\widehat{T^2}_{e_i}=2a_i+O(a^2)$，因为除两个含零指标的卷积项外，至少一侧的 $i$ 坐标非零，另一侧的系数由 (3) 上确界控制。
* $U=d*d-L*L=2L*H+H*H$ 可取 $M=O(B a^2s^2)$。对 $H*H$，至少一侧荷的 $i$ 坐标非零，所以 (6) 的和至多 $2\sum_{\nu_i\ne0}|H_\nu|\cdot k\|H\|_\infty=O(B^2 a^2s^2)$。对 $L*H$，需估计 $\sum_{j,l}|H_{\mu-\omega e_l}|$，其中 $\omega=\pm1$ 固定，$j$ 仍受 (6) 的约束。若 $l=i$ 或 $l=j$，共至多 $2k$ 项，代价 $O(k a^2s)=O(Bas)$。否则剩下的 $i$ 坐标非零，而 $\sigma e_j-\omega e_l$ 的重数至多二，故由 (5) 同样得 $O(Bas)$。再乘 $\max |L|\le 2as$ 即得。

另有
$$
|(d*d)_{e_i}|\le 2\|H\|_\infty\|d\|_1=O(Ba^2s^2),\tag{8}
$$
因为 $(L*L)_{e_i}=0$ 且 $\|L\|_1\le\|d\|_1$。

## 局部正核

写 $\sum_j c_{ij} e^{im_j}=r_i e^{i\gamma_i}$，$U(x)=\sum_i r_i\cos(x_i-\gamma_i)$，令
$$
V_F=\int e^U F,\quad P_F(\gamma)=\int e^{2U} F^2,\quad A_F=\sqrt{P_F},
\quad J_{FG}=\int e^{2U}FG.
$$
其他下标同义。置 $\lambda=0.7$，$\rho=0.3$，$t=0.55$，构造
$$
\begin{aligned}
Q={}&\lambda J_{FG}+\frac\rho2[P_F(\gamma+\omega)+P_G(\gamma-\omega)]\\
 &+\frac\lambda2\sum_\nu |d_\nu|^2
 \prod_{i:\nu_i\ne0}I_0(2\sqrt t r_i)
 \prod_{i:\nu_i=0}I_0(2r_i).
\tag{9}
\end{aligned}
$$
上式对每个 Fourier 荷，仅在该荷的支撑内弱化共同记录边。末行对应删去整个内部网络后各 $x_i$ 独立的积分。前两项由真实图分别在两份上固定端点并移动边相位得到。因此和[多外端正核](rotation.md)一样，$P_T(\phi-\psi)Q(\phi+\psi)$ 关于共同记录半正定。$Q$ 全对齐时恰为 $P_T$，并取 $\omega=0$。

### 消去首谐波

写 $\overline P=(P_F+P_G)/2$，$\Delta=F-G$。由于 $J_{FG}=\overline P-\frac12\int e^{2U}\Delta^2$，$Q-\overline P$ 按 $\gamma$ 展开，非零指标 $\mu$ 的系数为 $\prod_i I_{\mu_i}(2r_i)$ 乘
$$
-\frac\lambda2(d*d)_\mu+
\rho\,\widehat{T^2}_\mu
\left[\cos(N(\mu)\alpha+\mu\cdot\omega)-\cos(N(\mu)\alpha)\right].\tag{10}
$$
取 $\omega_i$ 使 (10) 在 $\mu=e_i$ 为零。因 $d_\nu$ 纯虚，(8) 与 $\widehat{T^2}_{e_i}\ge2a_i\ge2a/K$ 表明只需改变 $\cos\alpha$ 不超过 $O(B a s^2)$。在 $s>0$ 时，余弦的导数在 $\alpha$ 两侧半径 $s/2$ 内绝对值至少 $s/2$，故可取 $|\omega_i|=O(B a s)$。当 $s=0$ 取零。

### 剩余谐波

令
$$
P_* =\prod_i I_0(2r_i),\quad
w_i=I_1(2r_i)/I_0(2r_i),\quad
u_i=\Re(d_i e^{i\gamma_i}),\quad
Y=\sum_i w_i u_i,\quad E=a^2s^2\sum_i r_i^2.
$$
对所有 $\|\mu\|_1\ge2$，(10) 中余弦之差绝对值至多 $O(B a s^2\|\mu\|_1^2)$。用 (7) 及 $I_l(2r)/I_0(2r)\le r^{|l|}$，全部转角项对 $(Q-\overline P)/P_*$ 的此段贡献为 $O(B E)$。再用 (7) 的第二个应用将 $d*d$ 换为 $L*L$，代价也是 $O(B E)$。

对常数项，令 $v_i=I_0(2\sqrt t r_i)/I_0(2r_i)$。由 (9)，除以 $P_*$ 后的常数项是
$$
-\frac\lambda2\sum_\nu |d_\nu|^2
\left(1-\prod_{i:\nu_i\ne0} v_i\right)
=-\lambda(1-t)\sum_i r_i^2D_i^2+O((B+R^2)E).
$$
这里 $1-v_i=(1-t)r_i^2+O(r_i^4)$，而高次项用 $\sum_{\nu_i\ne0}|H_\nu|^2\le\|H\|_\infty\sum_{\nu_i\ne0}|H_\nu|=O(Ba^3s^2)$。

最后 $L*L$ 的非零项只有 $\pm2e_i$ 及 $\pm e_i\pm e_j$。前者贡献
$$
-\lambda\sum_i\frac{I_2(2r_i)}{I_0(2r_i)}(2u_i^2-D_i^2),
$$
后者贡献 $-4\lambda\sum_{i<j}w_i w_j u_i u_j$。用 $I_2(2r_i)/I_0(2r_i)=r_i^2/2+O(r_i^4)$ 及 $w_i^2=r_i^2+O(r_i^4)$，得
$$
\frac{Q-\overline P}{P_*}
=\lambda(t-1/2)\sum_i r_i^2D_i^2
+\lambda\sum_i r_i^2 u_i^2-2\lambda Y^2+O((B+R^2)E).\tag{11}
$$
此处保留同一个 $Y$，未用各项的绝对值之和代替它。

### 平方根余量

$F^2-G^2$ 在 $\nu$ 上的系数为 $2i\widehat{T^2}_\nu\sin(N(\nu)\alpha)$。用 (7) 控制二阶及以上，首阶用 $\widehat{T^2}_{e_i}=2a_i+O(a^2)$，得到
$$
\frac{P_F-P_G}{P_*}
=4Y+O\left(as\sum_i r_i^2+a^2s\sum_i r_i\right)
=4Y+O((B+R)\sqrt E).
$$
最后一步用了 $a\sqrt k\le ka\le KB$。又 $A_F,A_G,P_*=1+O(B+R)$，故充分小时
$$
\frac{\overline P-A_F A_G}{P_*}
=\frac{(P_F-P_G)^2}{2P_*(A_F+A_G)^2}
\ge 1.7Y^2-O((B+R)^2 E).
$$
结合 (11)，因 $1.7>2\lambda$ 且 $\sum_i r_i^2 D_i^2\ge4E/K^2$，可取只依赖 $K$ 的正阈值，使
$$
A_F A_G\le Q.\tag{12}
$$

## 多块还原

剩下需证对 $C=9/8$，$Q-CV_FV_G$ 的每个非恒定 Fourier 系数绝对值不超过 $P_T-CV_T^2$ 的对应系数，恒定系数则比较上界。这一步是[多外端网络比较](rotation.md)的乘积形式。

先将每条边上出现的 $m_j$ 视为独立变量，最后把相同的变量识别。识别把所有映到同一多指标的 Fourier 系数相加，只有恒定指标可能接受原来的恒定项，故比较仍成立。设各边多指标为 $\eta_{ij}$，按行求和得 $n_i=\sum_j\eta_{ij}$。照[多邻点证明](junction.md)，对每一行定义独立整值随机变量之和的分布 $p^{(i)}_l$，即取边变量的概率
$$
\Pr(Y_{ij}=l)=\frac{I_l(c_{ij})I_{\eta_{ij}-l}(c_{ij})}{I_{\eta_{ij}}(2c_{ij})},
\qquad p^{(i)}_l=\Pr(\textstyle\sum_j Y_{ij}=l).
$$
略去零强度边。写 $p_\nu=\prod_i p^{(i)}_{\nu_i}$。除去共同因子 $\prod_{ij}I_{\eta_{ij}}(2c_{ij})$ 后，$V_FV_G$ 的系数是 $\sum_\nu p_\nu f_\nu g_{n-\nu}$，其中 $f,g$ 是 $F,G$ 的系数。若 $n\ne0$，(9) 末行无贡献，$p_\nu\le1/2$ 使 $\lambda-Cp_\nu\ge0$。因此先把交叉项合并，再取绝对值即得所需比较。

若 $n=0$，令
$$
v_{i,\eta}=\prod_j I_{\eta_{ij}}(2\sqrt t c_{ij})/I_{\eta_{ij}}(2c_{ij}).
$$
则 $Q-CV_FV_G$ 除去共同因子后的系数是
$$
\sum_\nu(1-Cp_\nu)\kappa_\nu^2+
\frac12\sum_\nu\left[Cp_\nu-
\lambda\left(1-\prod_{i:\nu_i\ne0}v_{i,\eta}\right)\right]|d_\nu|^2 .
$$
第一项恰是对齐值。对 $\nu\ne0$ 选任一 $\nu_i\ne0$，由[单行不等式](rotation.md)得
$$
Cp_\nu\le C p^{(i)}_{\nu_i}\le\lambda(1-v_{i,\eta})
\le \lambda\left(1-\prod_{l:\nu_l\ne0}v_{l,\eta}\right).
$$
所以第二项非正。若 $\eta\ne0$，第一项中 $\nu=0$ 有至少 $7/16$ 的正贡献，其余项非负，第二项绝对值 $O(B^2)$，故整体为正。这证明比较。

由 $T=1+O(B)$ 及 $R\le\sum c_{ij}$，充分小时对齐背景中 $P_T-CV_T^2<0$。先对所有块使用 (12)，再用双角半正定背景和刚证的 Fourier 比较逐块将 $Q$ 还原成 $V_FV_G$，如[单隐藏点的还原](rotation.md)。即得 (2)。
