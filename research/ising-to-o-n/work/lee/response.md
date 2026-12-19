# 从单点外场响应到四阶累积量

以下证明适用于有限无向图、任意非负边耦合、自由边界及零背景场。$XY$ 自旋取单位圆上的均匀概率。沿 $e_1$ 加场的指数写作 $\sum_i h_i X_i$，已把逆温度吸入参数。记 $X_i=\cos\theta_i$，$Y_i=\sin\theta_i$，$C_{ij}=\langle X_i X_j\rangle_0$。固定 $f\ge 0$ 不恒零，写 $F=\sum_i f_i X_i$，$V=\langle F^2\rangle_0$，$c_i=(Cf)_i$，$m_i(t)=\langle X_i\rangle_{tf}$。

## 单点谱表示

**命题 1。** 每个 $i$ 有正测度 $\rho_i$ 使得

$$
\frac{m_i(t)}{t}=\int_{[0,V/2]}\frac{d\rho_i(y)}{1+t^2 y},
\qquad
\int d\rho_i=c_i,
\qquad
\int y\,d\rho_i(y)=\frac{-\kappa(X_i,F,F,F)}{6}.
$$

结论包括所有 $t>0$。测度在零点没有原子。若 $Z(t)=\langle e^{tF}\rangle_0$ 的正虚轴零点为 $i\alpha_j$，按重数列出，则 $\rho_i$ 的支撑包含于 $\{0\}\cup\{\alpha_j^{-2}\}$，且

$$
\sum_i f_i\rho_i=2\sum_j\alpha_j^{-2}\delta_{\alpha_j^{-2}}.
$$

因此除了总磁化值，还能对反应很小、甚至在源支撑外的单个格点作相对误差估计。

**证明。** 以下给出稳定多项式证明，避免把总方向的 Lee–Yang 结论误用成逐点偏导数的正性。写 $z_i^\pm=h_i^1\pm\mathrm i h_i^2$。单点拉普拉斯变换为

$$
I_0(\sqrt{z_i^+z_i^-})
=\sum_{n\ge0}\frac{(z_i^+z_i^-/4)^n}{(n!)^2}
=\prod_{k\ge1}\left(1+\frac{z_i^+ z_i^-}{j_{0,k}^2}\right),
$$

其中 $j_{0,k}$ 为 $J_0$ 的正零点，使用 [Bessel 乘积公式](https://dlmf.nist.gov/10.21#iii)。截断各点乘积，得一个非负系数多项式，所有变量实部为正时非零。边耦合 $J_{ij}\ge0$ 对应算子

$$
\exp\left(2J_{ij}(\partial_{i+}\partial_{j-}+\partial_{i-}\partial_{j+})\right).
$$

它保持上述稳定性。事实上，非零稳定多项式 $P$ 的偏导 $\partial_a P$ 或恒零或稳定。将其视为一个变量的多项式，最高次系数作为其余变量的多项式在右半平面乘积上不消失，由沿正实轴趋于无穷的缩放极限及 Hurwitz 定理即得。故若关于 $a$ 的次数正，$\partial_aP/P$ 是若干实部严格为正的倒数之和。若 $\partial_b\partial_aP$ 不恒零，则

$$
\frac{\partial_b\partial_aP}{P}=
\frac{\partial_b\partial_aP}{\partial_aP}\frac{\partial_aP}{P}
$$

不能取负实数。故 $1+s\partial_a\partial_b$ 对 $s\ge0$ 保稳定，取指数极限仍然成立，常数项正排除恒零。最后让截断阶趋于无穷。因所有系数非负，按项单调极限给出完整配分函数。算子级数等同于展开边指数并对各点独立积分，绝对收敛来自有界自旋及有限图。在任一紧多圆盘上，取各变量模长上界处的正值即可控制余项。因此配分函数与偏导数均在紧集上一致收敛。

先令 $f_i>0$ 对所有 $i$ 成立。将上面的有限多项式限制到 $z_i^+=z_i^-=t f_i$，除以常数项，记为 $P_n(t)$。它是实偶多项式，由稳定性，全部零点位于虚轴，故为 $\prod_j(1+t^2/\alpha_{nj}^2)$。将其原多元多项式的对数作 $\partial_{i+}+\partial_{i-}$，再限制到同一直线，得实奇有理函数 $r_{ni}(t)$。在 $\Re t>0$ 上其实部非负，所有极点位于虚轴。每个极点为简单极点且留数非负，因为从右半平面内沿各角度接近极点时，首项实部必须非负。由非负系数与 $f_i>0$ 知 $r_{ni}(t)=O(t^{-1})$。配对相反极点后，

$$
r_{ni}(t)/t=\int (1+t^2y)^{-1}\,d\rho_{ni}(y),
\qquad
\sum_i f_i\rho_{ni}=2\sum_j \alpha_{nj}^{-2}\delta_{\alpha_{nj}^{-2}}.
$$

右侧总质量为 $V_n=P_n''(0)\to V$，所以每个原子的坐标不超过 $V_n/2$。各 $\rho_{ni}$ 总质量由 $r_{ni}'(0)\to c_i$ 控制。弱紧性给出所需谱表示，支撑外的小邻域由紧集上一致收敛与 Hurwitz 定理排除。允许 $f_i=0$ 时，先用 $f+\varepsilon\mathbf1$，再取极限，单点总质量仍由 $c_i$ 控制。极限中 $m_i(t)\le1$ 排除 $y=0$ 的原子，正坐标处的重数按局部零点计数传递。最后在 $t=0$ 展开即得两项矩公式。证毕。

此证明也适用于每点可有不同非负整数 $k_i$、投影自 $S^{2k_i+1}$ 到前两坐标的自旋。$k_i>0$ 时径长平方服从 $\mathrm{Beta}(1,k_i)$，$k_i=0$ 时径长为一。只须把单点因子换成 $2^{k_i} k_i! I_{k_i}(\sqrt{z_i^+z_i^-})/(z_i^+z_i^-)^{k_i/2}$，零点换成 $j_{k_i,j}$。Ising 情形用 $\cosh h$ 的正系数乘积及 $\exp(J_{ij}\partial_i\partial_j)$ 同证。这里的可变径结论只指命题 1 和由它得到的推论，不自动移植下文单位圆的全部相关不等式。

作为文献对照，[Fröhlich–Rodriguez，第 2 节定理 4](https://arxiv.org/pdf/1205.6643#page=6) 给出 $J^1\ge\sum_{a\ge2}|J^a|$ 下的多分量无零点结论，涵盖各向同性 $XY$。仅据此条件不能代入各向同性的一般 $O(N)$。该文命题 6 对 $N=3$ 单独处理。下文涉及总方向零点的公式只需该方向的 Lee–Yang 性质，逐点谱表示的证明则使用上面的偏导稳定性。

## 直接下界

**命题 2。** 令 $A_i>0$ 满足 $m_i(t)\le A_i$ 对所有 $t>0$ 成立。则

$$
-\kappa(X_i,F,F,F)\ \ge\ \frac{3 c_i^3}{2A_i^2},
\qquad
-\kappa_4(F)\ \ge\ \frac32\sum_i f_i\frac{c_i^3}{A_i^2}.
$$

证明只需 $c_i>0$ 情形。对 $\rho_i/c_i$ 用 Jensen 不等式，

$$
m_i(t)\ \ge\
\frac{t c_i}{1+t^2[-\kappa(X_i,F,F,F)]/(6c_i)}.
$$

在 $t=2A_i/c_i$ 处代入即得。更一般地，只须在这一个场强处有上界。所有有限图和耦合下 $A_i=1$ 总可用，从而

$$
-\kappa_4(F)\ \ge\ \frac{3V^3}{2\|f\|_1^2}.
$$

当 $f$ 非零时这严格排除了单个格点尺度上的高斯性，但其归一化常数一般会随格距消失。对单个圆周自旋，$V=1/2$，实际 $-\kappa_4=3/8$，此式给出 $3/16$。

**判据。** 写 $p_j=2/(V\alpha_j^2)$，则 $\sum_jp_j=1$。令 $d=-\kappa_4(F)/(3V^2)$。命题 1 给出

$$
d=\sum_jp_j^2,
\qquad
1-\frac{\langle F\rangle_{t f/\sqrt V}}{t\sqrt V}
=\sum_j\frac{t^2p_j^2}{2+t^2p_j},
\qquad
\frac{t^2d}{2+t^2\sqrt d}
\le 1-\frac{\langle F\rangle_{t f/\sqrt V}}{t\sqrt V}
\le\frac{t^2d}{2}.
$$

因此沿任一图序列，固定 $t>0$ 时的相对响应损失、$d$、$1/(\alpha_1\sqrt V)$ 三者中任一个有一致正下界即另外两个都有。若 $d\to0$，命题 1 还给出对所有 $c_i>0$ 同时成立的

$$
\frac{1}{1+t^2\sqrt d/2}
\le \frac{m_i(t/\sqrt V)}{t c_i/\sqrt V}
\le1.
$$

在固定 $t$ 时即使 $c_i$ 很小，单点响应的相对误差也趋零。因为 $\prod_j(1+z^2p_j/2)\to e^{z^2/2}$ 在复紧集上一致，$F/\sqrt V$ 趋向标准正态。反过来，$\langle e^{tF/\sqrt V}\rangle\le e^{t^2/2}$ 保证所有矩一致可积，弱收敛到标准正态即推出 $d\to0$。

以上结果对格点自由无限体积态中的有限支撑 $f$ 原样成立。确实，对每个固定支撑，立方体穷竭时磁化和一切有限自旋矩有极限，可由圆周谐波的 Ginibre 比较得到。变量仍有界，配分函数及单点分子在复紧集上一致收敛，故上述极限论证直接适用。

## 正场与分离源

令 $h_i\ge0$ 为沿第一分量的任意实场。记 $K_h(i,j)=\langle Y_iY_j\rangle_h$，$M_i(h)=\langle X_i\rangle_h$。对全局角度转动在 $Y_i$ 上分部积分得精确恒等式 $M(h)=K_h h$。同分量与异分量的 Ginibre 不等式给出

$$
0\le \partial_j M_i(h)
=K_h(i,j)+\sum_k h_k\,\partial_j K_h(i,k)
\le K_h(i,j)\le C_{ij},
\qquad
\partial_j K_h(i,k)\le0.
$$

这里用的是 [Benassi–Lees–Ueltschi，定理 1.1 与第 3.1 节](https://arxiv.org/pdf/1611.06019#page=2)。重复格点可直接从其证明得到。给定 $u_i=\cos^2\theta_i$ 后，两组符号为独立的铁磁 Ising 自旋，第一组带场 $h_i\sqrt{u_i}$，第二组无场，$u$ 的密度相对于逐点弧正弦律为两配分函数之积。由 GKS 两个对数配分函数的不同坐标混合二阶导数非负，故振幅律满足 FKG。条件期望 $\langle X_j\rangle_u$ 随 $u$ 递增，$\langle Y_iY_k\rangle_u$ 递减，包括 $i=k$。这证明所需的负协方差。同理及条件正关联给出平行响应非负。于是对 $u,v\ge0$ 有

$$
M(u+v)\le M(u)+M(v),
\qquad
0\le M(u+v)-M(u)\le K_u v.
$$

这是逐坐标不等式，并不推出任意符号场下的协方差支配。

设 $B_r(i)$ 为 $\ell^\infty$ 球，取其外顶点边界自旋全部固定于 $e_1$，中心磁化记为 $W_r$。在足够大的有限自由图内，任意非负支撑在球外的外场所产生的中心磁化都不超过 $W_r$。只需在外顶点边界加场趋于正无穷，利用 $M_i$ 的单调性与最近邻分离性质。故

$$
m_i(t)\le W_r+t\!\sum_{j\in B_r(i)} C_{ij} f_j.
$$

若 $\sum_{j\in B_r(i)} C_{ij}f_j\le c_i/4$，在 $t=4W_r/c_i$ 处有 $m_i(t)\le 2W_r$。用命题 2 得

$$
-\kappa(X_i,F,F,F)\ge \frac{3c_i^3}{8 W_r^2}.
$$

若 $f$ 在 $B_r(i)$ 上为零，常数可改为 $3/2$。更一般地，若 $g\ge0$ 与 $f$ 支撑距离大于 $r$，写 $H=\sum_i g_i X_i$，则

$$
-\kappa(H,F,F,F)
\ge \frac{3}{2 W_r^2}\sum_i g_i c_i^3
\ge \frac{3\operatorname{Cov}(H,F)^3}{2 W_r^2\|g\|_1^2}.
$$

此外 $W_r\ge c_i\alpha_1/2$，这是取 $t=\alpha_1$ 的单点谱下界。于是若在某个尺度序列上 $\operatorname{Cov}(H,F)\gtrsim\|g\|_1\sqrt V\,a_R$ 且 $F/\sqrt V$ 趋向高斯，则必有 $W_r/a_R\to\infty$。该必要条件完全不需要对 $H$ 的高斯性作假设。

## 需要补足的临界输入

在临界自由态写 $\chi_R=\sum_{|x|_\infty\le R}C_{0x}$，$a_R=(\chi_R/R^3)^{1/2}$。以 $F$ 为 $B_R$ 上的和为例。若在一列尺度可取固定 $\varepsilon\in(0,1/2)$ 和常数 $D$ 使得

$$
\chi_{\lfloor\varepsilon R\rfloor}\le \chi_{\lfloor R/2\rfloor}/4,\qquad
\chi_{2R}\le D\chi_{\lfloor R/2\rfloor},\qquad
W_{\lfloor\varepsilon R\rfloor}\le D a_R,
$$

则 $-\kappa_4(F)/V^2$ 在该列有正下界。事实上 $i\in B_{R/2}$ 有 $c_i\ge\chi_{\lfloor R/2\rfloor}$，而 $V\le |B_R|\chi_{2R}$。将前式逐点相加即可。测试函数可换成有内平台的非负紧支撑光滑函数，估计内球时将平台取为一、全局上界取为一、支撑取在 $B_R$ 中间的固定比例球上，并相应缩小 $\varepsilon$ 和调整固定倍率的 $\chi$ 条件。

尚未由本段证明 $XY$ 的上述临界单臂上界。这个路线省去单泡求负四阶累积量的一步，但不能把 Ising 的单臂证明直接代入。[Ising I 的正场响应](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/Magnetic/Response.lean#L45) 的关键输入仍是正场反泡不等式。其[分离面补偿证明](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/Barrier/Compensation.lean#L50) 在优化过程中用到任意符号的场。这里的 $M$ 次可加性可替代其中[六面拼接](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/Wired/FaceField.lean#L96) 所需的那一项比较，却不足以替代有符号场补偿。反过来，已知 Ising 的单臂上界后，本判据给出同一测试窗上四阶缺口的另一条推导，分离源版本也可用。它本身不声称任意四个指定窗的统一缺口。
