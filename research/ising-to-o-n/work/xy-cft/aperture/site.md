# 原格切圆盘的一枚自旋

**研究推导，待复核。** 三维临界自由 XY。取[时间零面平方根态](../../ising-ii/plane.md#平面平方根态的局部实现)，在有限平面区域 $C_R$ 的约化密度算子记为 $\rho_R$，局部因子作用在单点 Haar 空间的张量积上。对自伴有界 $X$ 记
$$
       S_R(X)=\operatorname{Tr}(\sqrt{\rho_R}\,X\sqrt{\rho_R}\,X),
         \qquad s_i^1=\sqrt2\cos\theta_i .
$$
于是 $\sqrt{S_R}$ 是半范数。若 $k_R(\alpha,\beta)$ 为 $\sqrt{\rho_R}$ 的 Hilbert–Schmidt 核，则 $S_R(s_i^1)$ 等于在概率密度 $|k_R(\alpha,\beta)|^2$ 下对 $\cos(\alpha_i-\beta_i)$ 取期望。这只需同时旋转两边。核本身可以不取正值。

## 极限与判据

令 $C$ 为时间零面的有界开圆盘，$C_R=RC\cap\mathbb Z^2$，$i_R/R\to x\in C$。用 $g_R=G_\infty(0,Re_1)=a_R^2$。若[全格距磁极限 W](../normalization.md#只需要哪一种唯一性)成立，第一实分量的二点归一为 $|z|^{-2\Delta}$，则
$$
  \boxed{\qquad \lim_{R\to\infty}\frac{S_R(s_{i_R}^1)}{g_R}
       = m_{\operatorname{dev} C}(0,x).\qquad}                     \tag{1}
$$
右边为[磁外网的点磁模中点平方](diamond.md#点磁模中点)。可任意改动宽度 $o(R)$ 的圆周格点带内的归属。极限对内紧集一致，亦有任意两内点的实极化版本。

特别，中心在零的单位圆盘上
$$
 \limsup_{R\to\infty} S_R(s_0^1)/g_R\le1.
$$
若取等，则有全阶磁共形。对 $0<l<1$，令 $i_R$ 舍入 $R(1-l,0)$，则
$$
   \limsup_{l\downarrow0}\frac1l
      \left(\lim_{R\to\infty}\frac{S_R(s_{i_R}^1)}
                         {g_{\lfloor2lR\rfloor}}-1\right)\ge\Delta    \tag{2}
$$
也足够。此处先取格距极限，使用 W 下的[正则变化](../normalization.md)及[双锥的一阶判据 (3)](diamond.md#点磁模中点)。这些下界均未证明。

## 撤去平面平均

这一节不需 W。只要求 $C_R$ 包含以 $i$ 为中心、半径 $cR$ 的平面方盒，$c>0$ 固定。令 $\nu=3/4$，由[全尺度增长 (1)](kernel.md#原格的接线谐波与真盒条件密度)有 $a_l/a_R\lesssim(R/l)^\nu$。若 $X$ 是 $s_j^1/a_R$ 在距 $i$ 至多 $2l$ 的两种概率权下的平均之差，每份最大单点质量不超过 $C/l^2$，则存在 $\eta>0$ 使
$$
        S_R(X)\lesssim(l/R)^\eta,\qquad 1\le l\le c_0 R,            \tag{3}
$$
其中 $c_0$ 依 $c$ 取小。$l=1$ 时允许一份平均取单个点。

先取 $X=(s_j^1-s_k^1)/a_R$，暂不限制单点质量。记 $\Omega$ 为整面的真空，$\omega$ 为向量态，$H$ 为格步能量。按[固定能带](../energy/band.md#固定原始能带)取截断 $D_0$，它在 $H\le1$ 时等于 $H$，以上至少为一。由[整补因子交换 (1)](../action/defect.md#结论)，对 $C_R$ 的任意补因子收缩 $Y$，在 $|t|\le c_1R$ 上
$$
    \left|\partial_t^m
       \omega([e^{itD_0}Xe^{-itD_0},Y])\right|
             \le C_N R^{-N}\|X\|,\qquad m=0,1 .
$$
这里 $c_1>0$ 固定。取实偶 $\chi\in C_c^\infty(-c_1,c_1)$ 在零附近恒一，写
$$
   h_R(E)=\frac12-\frac1\pi\int_0^\infty
                       \chi(t/R)\frac{\sin(tE)}{t}\,dt .
$$
正半轴上有 $|h_R(E)|\le C_N(1+RE)^{-N}$，由对 $RE$ 求导和正无穷处的极限得到。照[实时间空档的分解 (5)](../equality/phase.md#只要求实时间有一个空档)，
$$
  \omega(XY)=\langle X\Omega,h_R(D_0)Y\Omega\rangle+
              \langle Y^*\Omega,h_R(D_0)X\Omega\rangle+
              O_N(R^{-N}\|X\|).
$$
确实 $t=0$ 时交换，两个正弦项之和由 $t,-t$ 的交换差给出，靠近零用一阶估计，其余只损失对数。

对 $1\le L\le R$，
$$
   \|\mathbf1_{H\le L/R}s_0^1\Omega\|^2
       \le e\,\omega(s_0^1 e^{-\lfloor R/L\rfloor H}s_0^1)
       = e\,g_{\lfloor R/L\rfloor}\lesssim L^{2\nu}g_R .
$$
由[原格谱锥 (1)](../../ward/flux/cone.md#联合谱的下界)，在此能带上两平移之差的范数至多 $C l L/R$。按 $L$ 二进分带，高于一的能量连同转移的零空间直接用 $R^{-N}/a_R$，得 $\|h_R(D_0)X\Omega\|\lesssim l/R$。于是对上述任意两份概率平均之差均有
$$
     \sup_{\|Y\|\le1,\ Y\ {\rm 在补因子}}|\omega(XY)|
                          \lesssim l/R.                            \tag{4}
$$

现在使用最大单点质量条件。由平面上的两点和及 Wick 上界，$\|X\|_{L^{16}(\omega)}\lesssim (R/l)^\nu$。确实平面半径 $l$ 内每行的二点和至多 $Cl^2g_l$，因为 $2\nu<2$，用绝对权即可。令 $B=R/l$，$X_{\le M}=X\mathbf1_{|X|\le M}$。在 Schmidt 基下把 $X_{\le M}$ 的正支撑压缩转置到补因子，零延拓后得到范数至多 $M$ 的算子 $Y$，满足
$$
      \omega(XY)=\operatorname{Tr}(\sqrt{\rho_R}\,X
                                      \sqrt{\rho_R}\,X_{\le M}).
$$
余项用 $S_R(Z)\le\omega(Z^2)$ 和 Cauchy，至多
$\|X\|_2\|X-X_{\le M}\|_2\lesssim B^{9\nu}M^{-7}$。故
$$
                S_R(X)\lesssim M/B+B^{9\nu}M^{-7}.
$$
取 $M=B^\lambda$，$9\nu/7<\lambda<1$，即为 (3)。

由单点开始，按倍数二取半径直至 $\epsilon R$，最后一档可只放大一至二倍。每档用任一固定光滑紧支概率密度按此半径缩放并舍入。由 (3) 及半范数的三角不等式，终端平均 $X_{\epsilon,R}$ 满足
$$
          \sqrt{S_R(s_i^1/a_R-X_{\epsilon,R})}
                       \lesssim \epsilon^{\eta/2} .                 \tag{5}
$$
这一步没有以 $\|s_i^1/a_R\|$ 控制整个模中点。

## 固定宽度的约化

以下取 W。记 $D=\operatorname{dev} C$，$E(D)$ 为 $\mathcal N(D)$ 的自伴真空实空间，$\delta_D$ 为其模算子。沿任一格距超积记磁嵌入为 $j$，原格切分的自伴真空实空间超积为 $E[C]$。由[有界片比较 (3)](../fixed/reduction.md#固定格距列的有界片)，对任一同心稍大圆盘 $P$ 有
$$
              jE(D)\subset E[C],\qquad
              j^*E[C]\subset E(\operatorname{dev} P).
$$
W 给出连续伸缩酉，作用于楔及其交并，故也作用于 $\mathcal N$。令 $P\downarrow C$，右侧实投影强收敛到 $E(D)$ 的实投影。因此两槽图在磁输入上精确约化，原格的图读数 $R_{\rm gr}$ 在磁空间上就是 $(1+\delta_D)^{-1}$。

固定 $\epsilon>0$，记极限平面概率窗为 $f_\epsilon$。由[直接取迹 (5)](../normalization.md#由格点直接取低维磁迹)，
$$
         [X_{\epsilon,R}\Omega]=j\phi^1(0,f_\epsilon)\Omega .
$$
具体可先在正欧氏时间侧作光滑逼近。反射正空间的差范数由原概率空间的均方差控制，平面核可积，故误差一致趋零。中心平移 $o(R)$ 同理。极限向量也可由双锥内实时间光滑窗逼近，因平面向量的时间平移强连续。

在[Schmidt 读数](../equality/compression.md#压缩的模读数与虚幂)中，谱变量 $\lambda=(1-R_{\rm gr})/R_{\rm gr}$ 在正支撑积上为 $p_i/p_j$。对 $X_{\epsilon,R}\Omega$，对应坐标的质量为 $p_j|(X_{\epsilon,R})_{ij}|^2$。若 $p_i=0<p_j$ 则 $\lambda=0$，$p_j=0$ 的坐标无质量。故 $\sqrt\lambda$ 的积分恰给 $S_R(X_{\epsilon,R})$，$\lambda$ 的积分至多 $\|X_{\epsilon,R}\Omega\|^2$。先把 $\sqrt\lambda$ 截为常数 $\sqrt L$，作为 $R_{\rm gr}$ 的连续函数传递。尾部至多 $L^{-1/2}\|X_{\epsilon,R}\Omega\|^2$，对固定 $\epsilon$ 一致趋零。极限实向量的同一尾界由 Tomita 等距性给出。遂有
$$
          \lim_{R\to\infty} S_R(X_{\epsilon,R})
             =\|\delta_D^{1/4}\phi^1(0,f_\epsilon)\Omega\|^2 .
$$
极限不依赖超积。对实向量模中点范数至多普通范数，故可先用实时间光滑窗再撤去时间平均。由[解析收缩 (4)](diamond.md#中点的解析收缩)及其连续点核，右端在 $\epsilon\downarrow0$ 时趋于 (1) 的右端。合用 (5) 即得 (1)。该论证适用于任意内点收敛列以及固定多个实系数的线性组合，故有内紧集一致性及实极化。
