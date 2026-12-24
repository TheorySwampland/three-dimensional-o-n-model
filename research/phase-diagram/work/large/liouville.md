# 带零对角余项的连续格林核

研究推导，待复核。这里证明在放大格距极限所需的 Liouville 定理。离散原型见[不齐次鞍点](gram.md)，应用见[拼合小盒](patch.md)。取 $G_0=U(0)$，$\Gamma(x)=1/(4\pi G_0 |x|)$。

## 结论

在 $\mathbb R^3$ 上，令
$$
       K(x,y)=\Gamma(x-y)+W(x,y),\qquad
       \mathcal B=-G_0\Delta+D(x),
$$
其中 $W$ 有界连续、对称、$W(x,x)=0$，$D$ 实有界可测。假设 $K$ 为半正定核（作用于紧支撑光滑测试），且分布意义下 $\mathcal B_x K(x,y)=\delta(x-y)$。则必有 $W=0$，$D=0$ 几乎处处。也可取有限多个互不相交的全空间副本，$\Gamma$ 和 $\delta$ 在不同副本间置零，$W$ 在副本间仍只要求有界连续。

证明先将核分为有限区域 Dirichlet 逆及调和余项，再对余项用精确到常数项的点容量比较。最后通过格点逼近使用已有的矩阵单调性。

## 有限区域分解

取各副本中半边长 $M$ 的开立方体，记其并为 $\Omega$。核 $K$ 在有界集上是有界的 $L^2$ 算子。用 Hilbert 空间向量 $Z(f)$ 实现其内积 $\langle f,K g\rangle$，允许紧支撑 $L^2$ 函数。对紧支撑光滑 $f$ 置 $Y(f)=Z(\mathcal B f)$。则
$$
     (Y(f),Z(g))=\int f g,\qquad
     (Y(f),Y(g))=\int (G_0\nabla f\cdot\nabla g+Dfg).
$$
特别右边二次型在 $H^1_0(\Omega)$ 上非负。由第一式及 $K$ 的局部算子界，取 $g=f$ 即得右边还控制 $\|f\|_2^2$。因此 $\mathcal B$ 在 $\Omega$ 的 Dirichlet 逆 $T$ 存在。投影到 $f\in H^1_0(\Omega)$ 对应的 $Y(f)$ 的闭张成，$Z(g)$（$g$ 支撑在 $\Omega$）的投影即为 $Y(Tg)$。故
$$
              K|_{\Omega^2}=T+H,\qquad H\succeq0,\qquad
                               \mathcal B_x H=0                      \tag{1}
$$
在内点成立。

记 $\Gamma_\Omega$ 为 $-G_0\Delta$ 的 Dirichlet 逆。由
$$
           T-\Gamma_\Omega=-\Gamma_\Omega D\Gamma_\Omega
                        +\Gamma_\Omega D T D\Gamma_\Omega             \tag{2}
$$
知左端有连续核，直到边界，并在任一变量到边界时为零。事实上立方体的正弦级数给 $x\mapsto\Gamma_\Omega(x,\cdot)$ 连续取值于 $L^2$，在边界为零，平方尾用 $\sum_{n\in\mathbb N^3}|n|^{-4}<\infty$ 即可。$\Gamma-\Gamma_\Omega$ 在每个副本的内部是两变量分别调和的光滑函数（分布的奇点抵消）。故 $H$ 连续，取近似点质量得到 $H(x,y)=h(x)\cdot h(y)$，$h$ 为连续的 Hilbert 空间值函数。其各分量满足 $\mathcal B h=0$，在内部 $h$ 为 $C^1$。可在小球中从 $h$ 减去 $-D h$ 的局部 Newton 势，剩下调和，势的一阶导数核局部可积，证明对 Hilbert 空间同样成立。置 $a(x)=|h(x)|^2$，由零对角余项得
$$
                (T-\Gamma)(x,x)=-a(x) .                             \tag{3}
$$
这里先相减再取连续延拓到对角的值。

## 点容量的常数项

断言在每个中心半盒中 $a(x)\le C/M$，常数与 $D$ 无关。固定其中一点作原点，取半径 $L=M/3$ 的欧氏球。在其内最大化 $a(x)d(x)$，其中 $d(x)=(L^2-|x|^2)/L$。最大值为零则已证。令 $x_*$ 为最大点，简记 $a_*=a(x_*)$，$d_*=d(x_*)$，$r=d_*/16$。如[离散屏障 (6)](gram.md#带误差的向量解)，有
$$
       \tfrac12(a(x_*+z)+a(x_*-z))\le
                        a_*(1+C |z|^2/d_*^2)\quad (|z|\le r).
$$
取光滑非负径向概率密度 $\rho_\epsilon$ 支撑于 $x_*$ 的 $\epsilon$ 邻域，$\epsilon<r/4$，由固定密度缩放。记 $u=\Gamma*\rho_\epsilon$，$E=\langle\rho_\epsilon,u\rangle\asymp1/\epsilon$。乘以径向光滑截断 $\psi$（以 $x_*$ 为心，半径 $r/2$ 内为一，$r$ 外为零，梯度至多 $C/r$），令 $\varphi=u\psi$。则
$$
         G_0\int|\nabla\varphi|^2\le E+C/r,\qquad
         G_0\int|z|^2|\nabla\varphi(x_*+z)|^2\,dz\le Cr.
$$
前者用未截断能量等于 $E$，后者用 $|\nabla u|\le C/(|z|+\epsilon)^2$。

对向量测试 $\varphi h$ 用 $T$ 的能量对偶，然后用 $\mathcal B h=0$，
$$
 \begin{aligned}
 \left|\int\rho_\epsilon\varphi h\right|^2
   &\le \langle\rho_\epsilon,T\rho_\epsilon\rangle
                      \langle\varphi h,\mathcal B(\varphi h)\rangle\\
   &= (E-a_*+o(1))\,G_0\int |\nabla\varphi|^2 a\\
   &\le (E-a_*+o(1))a_*(E+C/d_*).
 \end{aligned}
$$
由 $C^1$ 性和径向对称，$\int\rho_\epsilon\varphi h=E h(x_*)+o(1)$，因为线性项为零且 $\epsilon E$ 有界。左端为 $E^2a_*+o(E)$。消去主项，除以 $E a_*$ 并令 $\epsilon\downarrow0$，得 $a_* d_*\le C$，断言成立。于是 (1) 的余项在各中心半盒之间一致为 $O(1/M)$。

## 用格点比较有限区域的逆

固定 $M$ 及一个副本。取步长 $\delta=2M/n$ 的内部网格，按 Dirichlet 条件在边界面补零。把 $D$ 换为各网格点周围边长 $\delta$ 小格胞上的均值 $D^\delta$。记有限阵
$$
 T^\delta=(G_0\mathcal L_{\rm grid}+\delta^2 D^\delta)^{-1},\qquad
 G^\delta=(G_0\mathcal L_{\rm grid})^{-1}
$$
其中离散 Laplace 尚未除 $\delta^2$。当 $\delta$ 足够小时第一式正定，并有
$$
 \sup_{x,y\ {\rm grid}}\left|
    \delta^{-1}(T^\delta-G^\delta)_{xy}
                     -(T-\Gamma_\Omega)(x,y)\right|\to0 .            \tag{4}
$$

给出细节。用格胞常数嵌入 $L^2(\Omega)$，网格内积取 $\delta^3$ 倍求和，未覆盖的半层补零。作为积分算子，$\delta^2 G^\delta$ 的核为 $\delta^{-1}G^\delta$，算子趋于 $\Gamma_\Omega$（算子范数），且核的各行在 $L^2$ 中一致趋于 $\Gamma_\Omega(x,\cdot)$。这是因为三重离散正弦基在该归一化下与连续正弦基在网格点同值，特征值为
$$
     \frac{\delta^2}{4G_0\sum_{a=1}^3\sin^2(\pi k_a/(2n))},
           \qquad 1\le k_a<n ,
$$
一致受 $C_M/|k|^2$ 控制，对固定指标趋于连续特征值。按前述平方尾截断即可。乘子 $D^\delta$ 一致有界，强收敛到 $D$（先对连续函数作格胞逼近）。故
$(\delta^2G^\delta)^{1/2}D^\delta(\delta^2G^\delta)^{1/2}$ 算子范数趋于 $\Gamma_\Omega^{1/2}D\Gamma_\Omega^{1/2}$，因为两侧平方根范数收敛到紧算子。后一阵加恒等严格正定，由第一节的型下界和 $D$ 有界即知。于是 $\delta^2 T^\delta$ 正定于网格子空间并在算子范数下趋于 $T$。最后用 (2) 的离散形式与行收敛，乘子强收敛在紧的行向量族上一致，得到 (4)。

全空间网格的逆为 $G((x-y)/\delta)$，$G=U/G_0$。有
$$
   \delta^{-1}\big(G((x-y)/\delta)-G^\delta_{xy}\big)
                        \longrightarrow (\Gamma-\Gamma_\Omega)(x,y) \tag{5}
$$
在内部紧集上一致，包括对角。说明理由。全格核在离开对角后的一致极限为 $\Gamma$，可由零附近用光滑截断把 $1/\lambda(p)$ 换为 $1/|p|^2$ 得到。差的 $j$ 阶导数为 $O(|p|^{-j})$，二进分部积分给格点 Fourier 系数 $O((1+|z|)^{-3})$。截断的连续 Newton 核只差任意高次衰减的尾。全格行亦在盒内 $L^2$ 中趋于连续行，因为距离小于 $\epsilon$ 的平方积分至多 $C(\epsilon+\delta)$。结合上段即有行收敛。相减后两变量分别离散调和，内点绝对值有界，因任一变量固定在内部，另一变量可用边界上的全格核作最大值比较。内点一致等度连续可将调和函数乘内截断再作格林反演，一阶差分移到全格格林核，截断处距观察点为固定物理距离，按[差分估计](../../../ising-to-o-n/work/phase-diagram/diagonal.md#二未截断的核)得格步差 $O_M(\delta)$，常数也依赖内部距离。因此行收敛给 (5)。

由 (3)–(5)，内部紧集上
$$
               (T^\delta)_{xx}=1-\delta a(x)+o(\delta).
$$
而 $G^\delta_{xx}\le1$，(4) 的连续极限在边界为零，故整个网格有 $\sup_x (T^\delta)_{xx}\le1+o(\delta)$。中心半盒上对角又至少为 $1-C\delta/M-o(\delta)$，其中 $C$ 绝对。对 $T^\delta$ 用[固定对角的比较 (1)、(2)](gram.md#工具)，耦合为 $G_0$，中心四分之一盒内
$$
       |T^\delta_{xy}-G((x-y)/\delta)|\le C\delta/M+o(\delta).
$$
除以 $\delta$ 取极限，得 $|(T-\Gamma)(x,y)|\le C/M$。异副本之间两核皆零。与 (1) 的余项界合用，对任意固定两点让 $M\to\infty$ 即有 $W=0$。原方程给出 $D=0$。
