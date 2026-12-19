# 固定度树上的弱观测与四阶间隙

本页在一个有界度、固定耦合的树族上完成[弱观测判据](../observation.md)的两项估计。后验估计不使用全振幅静态向量的二矩，甚至其条件于叶子振幅后的二矩也不满足所需的统一上界，见[旁枝检验](branch.md)。

## 模型与结论

取根树，每个内点有 $d\ge3$ 个子点，所有叶子深度均为 $L$。每条边取固定耦合 $J>0$，叶自由、零外场。记

$$
g=I_1(J)/I_0(J),\qquad s=I_2(J)/I_0(J),\qquad \lambda=d s^2.
$$

假设 $\lambda>1$。对每个固定 $d\ge3$，将 $J$ 取得充分大即可。此时 $0<s<g<1$。最后一个严格次序也可从 $s\le g^2$ 看出，后者是[两点拆点](../identity.md)在单边图上的结论。

根角取均匀分布，给定父角 $\theta$，各子角 $\psi$ 独立，转移核相对圆上归一化 Haar 测度 $d\omega$ 的密度是

$$
p(\theta,\psi)=\exp(J\cos(\theta-\psi))/I_0(J).
$$

这是自由树模型的直接分解。设 $r_i=\cos(2\theta_i)/2$，$I_L$ 为叶集，$n=d^L$，只在叶上作观测。置

$$
Q_L=n^{-1/2}\sum_{i\in I_L}r_i,\quad
\chi_L=\operatorname{Var}Q_L,\quad
Y_i=\sqrt t\,r_i+Z_i,\qquad t\ge0,
$$

其中 $Z_i$ 为独立标准高斯，独立于树。存在只依赖 $d,J$ 的常数 $C$，对所有 $L,t$ 有

$$
\boxed{\operatorname{Var}\big(\mathbb E[Q_L\mid Y]\big)\le Ct\chi_L^2.}\tag{1}
$$

若 $M_L$ 为叶集 $X_i=\cos\theta_i$ 之和除以其标准差，则存在只依赖 $d,J$ 的 $c>0$，使

$$
3-\mathbb E[M_L^4]\ge c.\tag{2}
$$

证明 (2) 用到的代价是观测 (1) 以及一个均匀的荷二投影。此树的几何与三维立方格不同，(1) 的树证明并未推广到后者。

## 角后验的递推

考虑同类型、深度为 $h$ 的子树，叶观测使用同一个 $t$。记 $\nu_h(\psi)$ 为给定叶观测后子树根角相对 $d\omega$ 的后验密度，定义

$$
x_h=\mathbb E\int |\nu_h-1|^2\,d\omega.
$$

由于同时平移全部角 $\pi$ 不改变观测，后验密度逐个观测值都是 $\pi$ 周期的。核 $p$ 在零均值、$\pi$ 周期的 $L^2$ 函数上的算子范数为 $s$。确实，偶次非零 Fourier 模的乘数为 $I_{2k}(J)/I_0(J)$，由 $I_{j-1}-I_{j+1}=2j I_j/J>0$ 可知最大者为 $s$。

深度零时，给定根角 $\psi$，观测是均值 $\sqrt t\,r(\psi)$、方差一的高斯。相对标准高斯的似然 $\ell_\psi(y)$ 的 Haar 平均至少为 $e^{-t/8}$，由 Jensen 不等式和 $|r|\le1/2$ 即得。因此

$$
x_0\le e^{t/8}\int\mathbb E_{Z}(\ell_\psi(Z)-1)^2d\omega(\psi)
\le e^{t/8}(e^{t/4}-1)\le C_0 t\qquad(0\le t\le1).
$$

合并 $d$ 棵深度 $h$ 的树。先用各子树叶观测边缘的乘积作参考测度，记其期望为 $\mathbb E_*$。各子树的后验 $\nu_i$ 在此测度下独立。置

$$
f_i(\theta)=\int p(\theta,\psi)\nu_i(\psi)\,d\omega(\psi)=1+u_i(\theta),\quad
P=\prod_i f_i,\quad W=\int P\,d\omega.
$$

则真实观测律对参考测度的相对密度是 $W$，新根后验是 $P/W$。每个 $f_i$ 的空间平均为一，且对每个角 $\mathbb E_* u_i(\theta)=0$。单边核有固定的正上下界，所以 $f_i,W$ 也有固定的正上下界。记 $a_i=\|u_i\|_\infty$，则

$$
\mathbb E_*\|u_i\|_2^2\le s^2 x_h,\qquad
\mathbb E_* a_i^2\le C x_h,\qquad a_i\le C.
$$

第二个估计由核的 $L^2\to L^\infty$ 范数有限得到。下文常数均只依赖 $d,J$。

对 $0\le x_h\le1$ 展开子集乘积，利用不同子集的项在 $\mathbb E_*$ 下正交，

$$
\mathbb E_*\int(P-W)^2d\omega\le
\mathbb E_*\int(P-1)^2d\omega
\le d s^2 x_h+C x_h^2.
$$

同时 $|W-1|\le C\sum_{i<j}a_i a_j$，因为每个 $u_i$ 的积分都为零。又 $|P-W|^2\le C\sum_i a_i^2$。由独立性与 $a_i$ 的界，

$$
\mathbb E_*\Big[|W-1|\int(P-W)^2d\omega\Big]\le C x_h^{3/2}.
$$

例如共享一个指标的项至多是 $\mathbb E_*a_i^3\,\mathbb E_* a_j\le C x_h^{3/2}$。这样，保留一次项的精确系数可得

$$
x_{h+1}=\mathbb E_*\frac{\int(P-W)^2d\omega}{W}
\le\lambda x_h+C x_h^{3/2}.\tag{3}
$$

若 $t\lambda^L\le c_0$ 且 $c_0$ 充分小，则对 $0\le h\le L$，

$$
x_h\le 2C_0t\lambda^h.\tag{4}
$$

事实上，在此界成立的已有层数上，(3) 中各步额外乘数的乘积至多为 $\exp(C'\sum_{j<h}\sqrt{t\lambda^j})\le\exp(C''\sqrt{c_0})$。选择 $c_0$ 使其至多为二，同时 $2C_0c_0\le1$，归纳即可。

## 叶和后验的递推

两片叶的荷二关联是 $s$ 的图距离次幂。按最近公共祖先分组，

$$
\chi_h=\tfrac18\left(1+\tfrac{d-1}{d}\sum_{j=1}^h\lambda^j\right)\asymp\lambda^h.
$$

写 $m_h=\mathbb E[Q_h\mid Y]$、$y_h=\|m_h\|_2$。仍以上节的独立参考测度合并子树。令 $Q_i,m_i,\theta_i$ 分别为第 $i$ 棵子树的归一叶和、其后验均值和子树根角。定义

$$
g_i(\theta)=\mathbb E[Q_i p(\theta,\theta_i)\mid Y^{(i)}],\qquad
D_i(\theta)=g_i(\theta)-m_i f_i(\theta).
$$

这里的条件期望按该子树自身的自由律计算。$\int D_i d\omega=0$ 且 $\|D_i\|_\infty\le C\mathbb E[|Q_i|\mid Y^{(i)}]$。代入条件平均的乘积公式可得

$$
m_{h+1}=\frac1{\sqrt d}\sum_i m_i+
\frac1{\sqrt d}\sum_i \frac{\int D_i\prod_{j\ne i} f_j\,d\omega}{W}.
$$

首项在真实观测律下的二矩至多 $(1+Cx_h)y_h^2$。对角项直接用边缘律，对 $i\ne j$，有

$$
\mathbb E_*[Wm_im_j]=\int(\mathbb E_*[m_i u_i(\theta)])^2d\omega
\le y_h^2s^2x_h.
$$

余项第 $i$ 个分子可以把乘积减一，因 $D_i$ 积分为零。其绝对值不超过 $C\mathbb E[|Q_i|\mid Y^{(i)}]\sum_{j\ne i}a_j$。由独立参考测度与 $W$ 一致正下界，余项在真实律下的 $L^2$ 范数至多 $C\sqrt{\chi_h x_h}$。因此

$$
y_{h+1}\le (1+C x_h)y_h+C\sqrt{\chi_h x_h}.\tag{5}
$$

由 Cauchy–Schwarz，$y_0^2\le x_0/8$。当 $t\lambda^L\le c_0$，由 (4) 知 (5) 中乘数总积一致有界，故

$$
y_L\le C\sqrt t\big(1+\sum_{h<L}\lambda^h\big)\le C'\sqrt t\,\chi_L.
$$

若 $t\lambda^L>c_0$，只用 $y_L^2\le\chi_L$ 并放大常数。由此得到 (1)。

## 叶磁化的投影

设 $L\ge1$。令 $f_a=1/\sqrt{\operatorname{Var}(\sum_{a\in I_L} X_a)}$ 在叶上取值，其他点为零。按与 $\chi_L$ 相同的行和计算，因 $d g^2>1$，有 $f_a\asymp (n g^L)^{-1}$。对固定叶 $i$，选择有序叶对 $a,b$，使 $a,b,i$ 分别属于根的三个不同子树。这样的有序对有 $(d-1)(d-2)n^2/d^2$ 个，且由角增量独立，

$$
C(a+b-2i)=g^{2L}s^L.
$$

其他端点项皆非负，故

$$
\operatorname{Cov}(M_L^2,Q_L)=\frac1{8\sqrt n}
\sum_{i,a,b\in I_L}f_af_b C(a+b-2i)
\ge c\sqrt n\,s^L\ge c'\sqrt{\chi_L}.
$$

对足够小的固定 $b_0>0$ 取 $t=b_0/\chi_L$，式 (1) 即给[弱观测判据的第二项](../observation.md)。故有 (2)。$L=0$ 时是单自旋的直接计算。这个应用检验了观测方法的可行性，在树上也可以直接用分枝结构研究叶磁化。
