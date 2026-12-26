# 同一弱背景下的整面交比

取任意固定 $\beta>0$，可取 $\beta_\chi$。在 $\mathbb Z^3$ 的连通有限诱导子图上用最近邻 XY，自由边界，内部有向量场 $h$。$A,B$ 是与两个同心立方体表面的交，半径为 $R,2R$。给两端固定角型 $a,b$ 后的配分函数记为 $Z_h(a,b)$，设
$$
 \Gamma_h(a,a';b,b')=
 \log\frac{Z_h(a,b)Z_h(a',b')}{Z_h(a,b')Z_h(a',b)},\qquad
 U_h=\sup|\Gamma_h|.
$$
记 $V_h$ 为四个角型各自限为常角时的上确界，四个方向任取。$P_h$ 表示同一场下的真 Gibbs 律，记
$$
 T_h=\|P_h^{A,B}-P_h^A\otimes P_h^B\|_{\mathrm{TV}},
$$
总变差用事件差上确界。

**结论，待复核。** 任给 $\delta>0$，可取图和场使
$$
 \|h\|_\infty\le\delta,\qquad
 \sum_x|h_x|^2\le C,\qquad
 V_h=o(T_h),\qquad V_h=o(U_h)                                   \tag{1}
$$
沿 $R\to\infty$ 成立，其中 $C$ 与 $\delta$ 无关。场只在两面之间的中间三分之一。两端常角可看过整个场再选。允许预先指定许多非常角测试时，对 $U_h$ 也有下述障碍。

这里比较的两边用**同一个场**。与[给定钉扎和自由图的比较](../../ising-ii/background.md)不同，(1) 涉及 [Ising 的整面交比](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/ExternalField/BandCost.lean)中固定端型这一步。图很稀，$U_h$ 本身也趋零。未排除完整盒、带绝对误差的估计或用场来设计非常角的测试。

## 一条链上的矩阵

在一条链的两端固定单位向量 $a,b$，从左至右标出 $n$ 个内部顶点，只在这些点施场。相邻标记之间以及两端至最近标记的段长依次为 $\ell_0,\ldots,\ell_n$。记
$$
 \lambda=I_1(\beta)/I_0(\beta),\quad
 t_j=2\lambda^{\ell_j},\quad t_*=\max_j t_j,\quad
 p=\prod_{j=0}^n t_j .
$$
这里 $I_k$ 是 $e^{\beta\cos\theta}$ 对圆周概率的第 $k$ 个 Fourier 系数，$0<\lambda<1$。第 $j$ 段积分去掉常数后的核为
$$
 1+t_j D_j(u,v),\qquad D_j(u,v)=u\cdot v+O(t_j).
$$
确实，第 $k$ 阶系数是 $(I_k/I_0)^{\ell_j}$，且 $I_k/I_0\le\lambda^{|k|}$，见[单边对数凹证明](../risk/binary.md)。余项在两角上一致。

令 $\mu_j$ 为第 $j$ 个标记只受本点场时的自旋律，即密度正比于 $e^{h_j\cdot s}$，$C_j$ 为其二阶协方差矩阵。固定 $n$，$t_*\to0$ 时
$$
 \Gamma_h(a,a';b,b')=
 p\big[(a-a')^{\mathsf T}C_1\cdots C_n(b-b')+O_n(t_*)\big].        \tag{2}
$$
误差在所有场值与角型上一致，包括无界场值。

从 $\nu_0^a=\delta_a$ 向右递推单端概率
$$
 \frac{d\nu_j^a}{d\mu_j}(s)=
 \frac{1+t_{j-1}\nu_{j-1}^a D_{j-1}(\cdot,s)}
 {1+t_{j-1}(\nu_{j-1}^a\otimes\mu_j)D_{j-1}} .
$$
设 $\Delta_j=\nu_j^a-\nu_j^{a'}$，$m_j=\int s\,d\Delta_j$，$\bar s_j=\int s\,d\mu_j$。分母为 $1+O(t_{j-1})$。相减并用 $D_{j-1}$ 的一致估计得
$$
 \frac{d\Delta_j}{d\mu_j}(s)
   =t_{j-1}(s-\bar s_j)\cdot m_{j-1}
    + O(t_{j-1}^2\|\Delta_{j-1}\|_{\rm TV}).
$$
故 $\|\Delta_j\|_{\rm TV}=O_n(\prod_{k<j}t_k)$，且
$m_j=(\prod_{k<j}t_k)(C_j\cdots C_1(a-a')+O_n(t_*))$。最后仅需保留 $\log(1+t_n\nu_n^a D_n(\cdot,b))$，其余单端项在交比里抵消。先对 $a,a'$ 相减得 $t_n b\cdot m_n+O_n(p t_*)$，再对 $b,b'$ 相减即得 (2)。

## 弱场下相反的两个乘积

单点场大小为 $H$ 时，平行、垂直方向的方差分别为
$$
 v_\parallel=(\log I_0)''(H)=\tfrac12-3H^2/16+O(H^4),\quad
 v_\perp=(\log I_0)'(H)/H=\tfrac12-H^2/16+O(H^4).
$$
置 $d=\sqrt{v_\parallel v_\perp}$，$\rho=\tfrac12\log(v_\perp/v_\parallel)=H^2/8+O(H^4)$，$D=\operatorname{diag}(e^\rho,e^{-\rho})$。场方向为 $R_\theta e_2$ 时 $C=dR_\theta D R_{-\theta}$，$R_\theta$ 表平面转角。

取大偶数 $n$，$\omega=2\pi/n$。选 $H>0$ 使
$$
             \cosh\rho=\frac{\cos(\pi/n)}{\cos(2\pi/n)} .
$$
右侧为 $1+3\pi^2/(2n^2)+O(n^{-4})$，由连续性和上面的展开可选 $H\asymp n^{-1/2}$。以下两组方向都用这一个大小。

* 第一组 $\theta_j$ 依次交替取 $0,\pi/2$。每两项相乘为 $d^2 I$，全乘积为 $d^n I$。
* 第二组 $\theta_j=(j-1)\omega$。全乘积为 $d^n(D R_\omega)^n R_{-n\omega}=-d^n I$。因为 $D R_\omega$ 行列式为一，迹为 $2\cos(\pi/n)$，两个不同特征值为 $e^{\pm i\pi/n}$。

## 两条链与真端抽样

取 $\ell_0=\ell_n=n\ell$，其余段长均为 $\ell$，$R=(3n-1)\ell$。在 $z=0$ 平面沿 $x=R,\ldots,2R$ 放两条链，分别取 $y=0,2$，在 $x=R,2R$ 两端各添 $y=1$ 的连接点。所有标记的 $x$ 在 $4R/3$ 与 $5R/3$ 之间。所得诱导图与 $\|\cdot\|_\infty=R,2R$ 两面的交各有三个点。给定两端后两条链独立，连接边的贡献在交比中全消。分别用上述两组场，取 $n$ 足够大再令 $\ell\to\infty$。于是
$$
 \Gamma_h=p d^n\sum_{i=1}^2(-1)^{i-1}
            (a_i-a'_i)\cdot (b_i-b'_i)+O_n(p t_*),                  \tag{3}
$$
下标 $i$ 指链端。常角时主项为零。任意角型时主项上确界为 $8p d^n$。场平方和为 $2nH^2=O(1)$。

取两份独立的真端 $(a,b),(a',b')$。互换 $b,b'$ 后的密度与原密度之比为 $\exp(-\Gamma_h)$，故两律总变差为 $\frac12 E|1-\exp(-\Gamma_h)|$。各自与两个独立端边缘乘积的两份副本相距至多 $2T_h$，由三角不等式
$$
            T_h\ge \tfrac18 E|1-\exp(-\Gamma_h)|.
$$
各段归一核一致趋一，端角联合律趋于两个独立三点自由链的乘积，密度处处正。因 (3) 的主项除以 $p$ 连续且不恒零，故 $T_h\ge c_{\beta,n}p$。这证明 (1)。

## 预先给定的多组端型

改放 $M$ 条链，$y=0,2,\dots,2(M-1)$，仍只在两端补齐间隔。令 $\ell\to\infty$，$M\to\infty$ 且 $2M\le R$。预先给出 $K$ 组四元端型，允许它们知道图、场的位置和大小。每一组的四个端型都可再各自作任意共同正交变换。记这些测试的交比绝对值上确界为 $V_h^{(K)}$。可选场的方向使
$$
 \frac{V_h^{(K)}}{U_h}
   \le C\sqrt{\frac{\log(2K)}{M}}+O_n(t_*) .                       \tag{4}
$$
这里平方和上界是 $O(M)$。特别地，$\log K=o(M)$ 时比值趋零。

每条链各自等概率选两种场之一。写 $\varepsilon_i$ 为所得独立符号。对每组四端型，只须控制四个 $2\times2$ 矩阵
$\sum_i\varepsilon_i u_i v_i^{\mathsf T}$，其中 $u=a,a'$，$v=b,b'$。每个分量为独立有界中心和。Hoeffding 界及并集界让全部 $16K$ 个分量同时为 $O(\sqrt{M\log(2K)})$，有正概率。分别作共同正交变换，内积和只用这些分量的有界线性组合。乘回 $p d^n$，再加 $O_n(Mp t_*)$，即为测试上界。任意角型可逐链取 $4p d^n$ 的主项，给出 (4)。同样将并集尾界积分，若给的是与场方向无关的随机测试表，可选定一组方向使表平均比值也满足 (4)。
