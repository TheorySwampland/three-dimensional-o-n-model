# 非均匀单环上一条充分强的闭合键

取 $N=d+1\ge3$。在任意固定有限路径 $0,\ldots,m$ 上用正强度单位球面铁磁边，强度可任意不同。另加作用 $J C_{0m}$，$C_{ij}=\sigma_i\cdot\sigma_j$，记点积二点矩阵为 $g_J$。则对于充分大的 $J$，有
$$
      \boxed{\qquad
       g_J(0,w)g_J(m,w)
          -\frac N2\operatorname{Cov}_J(C_{0m},|S_w|^2)>0
                \quad(w\in\mathbb R^{m+1},\ w\ne0).
            \qquad}                                                 \tag{1}
$$
这里 $S_w=\sum w_i\sigma_i$，$g_J(i,w)=\mathbb E_J[\sigma_i\cdot S_w]$。阈值可以依赖于原路径。证明将[热核环的 Fourier 行和法](heat-loop.md)改在[单环路径的共用预解式](../../dimer-hit/cubic/cycle-matrix.md#共用的预解式)上使用。无需旋转路径、反射路径或要求任何两条边等强。

## 闭合与无穷小时间

先以球面热半群 $e^{\epsilon\Delta/2}$ 的核闭合路径。令 $G,F$ 为 $\epsilon=0$ 时的点积矩阵及其关于 $\epsilon$ 的右导数，此时 $0,m$ 两点重合。用[次数的分布](../../dimer-hit/cubic/cycle.md#次数的分布)的 $C_l=l(l+d-1)$、路径转移特征值 $h_l$、球谐维数 $d_l$、升降概率 $\gamma_l,\mu_l^{\rm down}$，置
$$
 \lambda_l=l+d/2,\quad a_l=h_{l+1}/h_l,\quad
 \pi_l=d_l h_l\big/\sum_j d_jh_j,\quad b_l=\gamma_l\pi_l .
$$
记 $U_l(i,j)$ 为内部区间 $[i,j]$ 的相邻次数特征值比，空区间取一，允许交换 $i,j$。定义矩阵
$$
 P_l(i,j)=\frac{U_l(i,j)+a_l/U_l(i,j)}{2\lambda_l(1-a_l)},\qquad
 A_l(i,j)=\frac{U_l(i,j)-a_l/U_l(i,j)}{2\lambda_l(1+a_l)} .
$$
再写
$$
 p_l=P_l e_0,\quad q_l=A_l e_0,\quad
 \kappa_l=\lambda_l\frac{1+a_l}{1-a_l},\quad
 \nu_l=2\lambda_l b_l(1-a_l)/d,\quad
 c=\sum_l\pi_l C_l+d(d-2)/4 .
$$
$\nu_l$ 是概率。事实上 $b_l a_l=\pi_{l+1}\mu_{l+1}^{\rm down}$，而
$2\lambda_l\gamma_l-(2\lambda_l-2)\mu_l^{\rm down}=d$。
以下记 $\nu$ 平均为 $E$。由两弧公式，
$$
      G=d E P_l,\qquad
      2F/d=E[(c-\lambda_l^2)P_l+\kappa_l A_l].                       \tag{2}
$$
求导时需将 $b_l$ 按 $h_l\mapsto h_l e^{-\epsilon C_l/2}$ 改变并重新归一化，将 $a_l$ 乘上 $e^{-\epsilon\lambda_l}$，而内部 $U_l$ 不动。因 $C_l+\lambda_l=\lambda_l^2-d(d-2)/4$ 得 (2)。同时对 $\sum\nu_l=1$ 微分得到
$$
                E(c-\lambda_l^2+\kappa_l)=0,\qquad E p_l(0)=1/d .    \tag{3}
$$
后式由 $G_{00}=1$ 得到。以上级数同任意固定阶导数都绝对收敛，因为 $0<a_l\le a_0<1$，球谐系数快速衰减，$U_l,a_l/U_l$ 均至多一。

由区间乘积还得到
$$
 A_l-P_l=2\kappa_l q_l q_l^\mathsf T-
             \frac{2\lambda_l^2}{\kappa_l}p_l p_l^\mathsf T,\qquad
 H:=F(e_0-e_m)=d E[\kappa_l q_l] .                                   \tag{4}
$$
第一式将 $i\le j$ 时的 $U_l(i,j)$ 换成 $U_l(0,j)/U_l(0,i)$，展开即得。第二式用 $P_l e_m=p_l,\ A_l e_m=-q_l$ 及 (2)。

## 端点相识别后的预解式

令 $B_l$ 为下列环上能量的矩阵。在路径上令 $z_m=z_0$，对每条边取 $u=U_l(i,i+1)$，$z_\pm=(z_i\pm z_{i+1})/\sqrt2$，将
$$
      \lambda_l\frac{1-u}{1+u}z_+^2+
          \lambda_l\frac{1+u}{1-u}z_-^2
$$
求和。则 $B_l^{-1}$ 复制首行首列到末行末列后，正好是 $P_l$。事实上对固定 $j$，用 $U_l(i,j)$ 与另一弧的乘积之和作为第 $i$ 点的值。每条弧递推使 $i\ne j$ 处的能量矩阵作用为零。在 $j$ 处，两个方向各给出 $\lambda_l(1-a_l)$，即得公式。$m=1$ 时可从单项能量直接计算。相同证明给出 $P_l$ 除 $e_0-e_m$ 外没有零方向。

[半轴公式 (4)–(5)](../../dimer-hit/cubic/cycle-matrix.md#共用的预解式)中只保留实际边的半轴并令 $z_m=z_0$。对同一网格的有限元近似作谱分解可得
$$
 P_l=\int_{[0,\infty)} r_l(t)\,dM(t),
             \qquad r_l(t)=(\lambda_l^2+t)^{-1},                    \tag{5}
$$
其中 $M$ 是半正定矩阵值测度，$\int r_0\,d\operatorname{tr} M<\infty$。说明通过极限的细节。截断半轴并用分段线性函数后，总能量为 $B+\lambda_l^2 D$，其中 $B\succeq0,\ D\succ0$ 不依赖 $l$。取逆后限制到原端点并作上述复制，即得到 (5) 的有限谱和近似。该近似在每个 $l$ 上收敛，故乘以 $r_0$ 后的矩阵测度质量一致有界。在 $[0,\infty]$ 上作弱收敛子列，$r_l/r_0$ 延拓到无穷远的值为一。由于 $P_l\to0$，极限正测度在无穷远处无原子，在有限处除回 $r_0$ 即得 (5)。

## 一条矩阵值谱的行和

由 (2) 和 (4)，
$$
 \frac{2F}{d}
   = E[(c-\lambda_l^2+\kappa_l)P_l]
               -2E[\lambda_l^2 p_l p_l^\mathsf T]
               +2E[\kappa_l^2 q_l q_l^\mathsf T].                   \tag{6}
$$
取 $w^\mathsf T G e_0=0$。以下证明前两项之和在 $w$ 上非负。记
$$
 \rho=e_0^\mathsf T M e_0,\qquad
 w^\mathsf T M e_0=x\,\rho,\qquad w^\mathsf T M w=x^2\rho+\sigma .
$$
这里 $x$ 是实密度，$\sigma$ 是非负测度。可用迹测度作共同支配，由矩阵密度半正定得到这样的分解。由 (5) 和约束，
$$
      w^\mathsf T p_l=\int (r_l(t)-E r_l(t))x(t)\,d\rho(t).
$$
定义
$$
 \begin{aligned}
 f(t)&=E[(c-\lambda_l^2+\kappa_l) r_l(t)],\\
 W(t,u)&=2E[\lambda_l^2(r_l(t)-E r_l(t))(r_l(u)-E r_l(u))] .
 \end{aligned}
$$
$r_l(t)$ 关于 $l$ 严格递减。在 $\nu$ 乘以 $\lambda_l^2$ 后重新归一化的律下，两个这样的函数协方差严格正，均值均不比原来的大，故 $W(t,u)>0$。由 (3) 和
$\int r_l\,d\rho=p_l(0)=\kappa_l/(2\lambda_l^2)$，
$$
         f(t)-\int W(t,u)\,d\rho(u)
             =(2/d-1)\operatorname{Cov}_\nu(r_l(t),\lambda_l^2)
             \ge0.                                                   \tag{7}
$$
所以 $f(t)>0$。这里可直接使用 Fubini，因为 $|r_l|\le r_0$，$\nu$ 的各阶矩有限，且 $\int r_0(1+x^2)d\rho$ 与 $\int r_0 d\sigma$ 都有限。

(6) 前两项在 $w$ 上的二次型因此至少为
$$
       \int f\,d\sigma+
           \frac12\iint W(t,u)(x(t)-x(u))^2\,d\rho(t)d\rho(u).
$$
末项用 Cauchy 不等式，得
$$
    w^\mathsf T F w\ge \frac1d (w^\mathsf T H)^2
                  \qquad(w^\mathsf T G e_0=0).                      \tag{8}
$$
若取等，必有 $\sigma=0$ 且 $x$ 在 $\rho$ 下恒定。于是 $w-a e_0$ 属于每个 $P_l$ 的核，其中 $a$ 是此常数。约束使 $a=0$，故 $w$ 是 $e_0-e_m$ 的倍数。由 $q_l(0)=1/(2\kappa_l)$ 可知 $H_0-H_m=d$，因而在约束空间的任意非零向量上都有
$$
           \frac{N}{2}w^\mathsf T Fw-\frac14(w^\mathsf T H)^2>0 .     \tag{9}
$$

## 强闭合真键

将归一化的强边卷积换成热时间 $J^{-1}$ 的一阶展开，有
$$
       g_J=G+J^{-1}F+O(J^{-2}),\qquad
                      J^2\partial_J g_J\longrightarrow-F .
$$
这里 $g_J$ 表示全部点积矩阵。只需将路径内点先积分，在两个端点的光滑核上使用[强场球面卷积公式](../../dimer-hit/cycle-limit.md#从时间导数回到一条真键)。读数也包含端点时，先将相应坐标乘入光滑核即可。

从 (1) 左侧扣去
$[w^\mathsf T g_J(e_0+e_m)]^2/4$，所得乘 $J^2$ 后趋于 (9) 左侧。若 (1) 沿 $J\to\infty$ 失败，取相应单位实列的收敛子列。由未放大的极限，其极限列必满足 $w^\mathsf T G e_0=0$。再用放大后的极限及 (9) 得矛盾。

此处 (8) 对所有固定路径都成立，但不依赖于路径的统一阈值尚未证明。保留 $J$ 有限而不够大，或将测量点对换成彼此不相邻的两个环点，也不在 (1) 的结论中。
