# 按跳跃起点取样时两侧占据的分解

**条件定理，研究推导待复核。** 用[全空间重配开迹](openjump.md)的条件和记号。取右连续代表，令 $A_t,C_t$ 为跳时 $t$ 以前和以后的占据，$x=X_{t-}$。写 $\mathcal B(a,b;dL)$ 为条件于两个端点的单路占据概率乘 $c(a,b)/2$。故对有正常数下界的有界势 $v$，
$$
              \int e^{-L(v)}\,\mathcal B(a,b;dL)=R_v(a,b),\qquad
                       R_v=(2c^{-1}+v)^{-1} .
$$
这里 $2c^{-1}$ 指 Fourier 乘子 $2/\widehat c$。预解式先在正常数加有界紧支非负势上读出，再按测度延拓。起终点权为非负紧支连续窗 $f,g$。

对实际跳跃按计数取样并记录 $a,b,x,A_t,C_t$，所得测度为
$$
  \boxed{\qquad
       2 f(a)g(b)\, da\,db\,dx\,
         \mathcal B(a,x;dA)\int\mathcal J(dz)\,\mathcal B(x+z,b;dC).
       \qquad}                                                     \tag{1}
$$
其中 $\mathcal J$ 为[离零跳跃测度](openjump.md#计数的极限)。这是正测度等式，质量可以无穷。$z$ 已积掉，(1) **没有同时指定实际跳跃终点**。若以跳跃终点取样而不记录起点，交换时间方向即可。仅在读起点、终点及两侧占据之和时，另有末节的公式。

## 先固定一个末离区域

固定有界开盒 $U$，只选 $x\in U$ 且 $C_t(U)=0$ 的跳跃。对非负光滑紧支 $\phi$ 于 $U$，$u,v$ 为正常数加有界非负紧支势，则
$$
 \begin{aligned}
 &\int\sum_{t\in\mathcal T}\phi(X_{t-})
          \mathbf1_{\{C_t(U)=0\}}e^{-A_t(u)-C_t(v)}\,d\mu\\
 &\quad=2\int\phi(x)(R_u f)(x)\,dx
               \int\mathcal J(dz)\,(R_v^{U^c}g)(x+z),              \tag{2}\\
 &\hspace{16mm} R_v^{U^c}g=\lim_{\lambda\to\infty}
                                   R_{v+\lambda\mathbf1_U}g .
 \end{aligned}
$$
核按占据律下降，故最后一项正对应于在 $U$ 占据为零。该函数按 Lebesgue 几乎处处版本读取即够，因为 $x$ 按体积积分，且跳幅在所用紧支上离零。

在[一次切口 (1)](opencut.md)把标记位置乘 $\lambda\phi(x)$，两边的势取 $u,v+\lambda\mathbf1_U$。全空间式由[盒穷竭](openspace.md#全空间时间)和有界势的能量极限得到，位置指示可用有界逼近。所得右侧为
$$
                  2\int \phi(x)(R_u f)(x)
                       \lambda (R_{v+\lambda\mathbf1_U}g)(x)\,dx .
$$
在实际路径上，$\lambda e^{-\lambda C_s(U)}\mathbf1_U(X_s)\,ds$ 总质量至多一，$U$ 有正占据时集中到最后一段占据的终时左侧。确实作变量代换为剩余 $U$ 时间即可。若此时左极限在 $U$ 内，按右连续性和左极限，或为 (2) 选中的唯一跳跃，或就在终时 $m$。若左极限不在 $U$ 内，$\phi$ 给零。故左侧除 (2) 的左边外还有终端项
$$
                   2\int\phi(x)(R_u f)(x)\,g(x)\,dx .
$$

记 $\mathcal L=2c^{-1}$，$r_\lambda=R_{v+\lambda\mathbf1_U}g$，$r_\infty=R_v^{U^c}g$。对光滑紧支于 $U$ 的 $\chi$，
$$
    \int\chi\,\lambda r_\lambda
        =\int \chi g-\int r_\lambda(\mathcal L+v)\chi
         \longrightarrow\int\chi g-\int r_\infty\mathcal L\chi .
$$
$L^2$ 支配由 $0\le r_\lambda\le R_vg$，极限在 $U$ 为零。由[高斯与跳跃的分解](openrange.md#无序占据的比较过程)，$U$ 外
$$
                    \mathcal L\chi(y)=-\int\chi(y-z)\,\mathcal J(dz).
$$
因 $\chi$ 支撑离外部有正间隔，也可直接按半群在零时间求导。故 $\lambda r_\lambda$ 在 $U$ 内模糊趋于 $g(x)+\int r_\infty(x+z)\mathcal J(dz)$ 乘体积。$(R_u f)(x)$ 连续，由写成正常数预解式对有界函数的卷积即得。将 $\chi$ 换为 $\phi R_u f$，与终端项相消，证 (2)。

## 从每个盒到全部跳跃

在测试中同时变化两端窗和两势，按 Laplace 唯一性，(2) 给 (1) 在集合
$$
                    x\in U,\qquad C(U)=0
$$
上的限制。先只取紧支于 $U$ 的 $x$ 并留总时间正折扣即可使用有限测度。再放开折扣与紧集。以下证明这些集合的可数并盖住两边。

真实开迹一侧由[跳后不返 (1)](openreturn.md)，直接取足够小的有理开盒。另一侧只需说明，对固定 $z\ne0$，从 $x+z$ 走出的比较过程给 $x$ 的某一邻域零占据，按 (1) 的端点积分几乎处处成立。给出一个预解式证明。取单位常数势，$w$ 为有界非负终端窗，记 $D=Q_r(x)$，$\rho=\mathbf1_{2D}$，
$$
        H(r)=\int_{Q_r(0)}c .
$$
在 $D$ 上有 $R_1\rho\gtrsim H(r)$。事实上 $R_1=C_0-C_0 R_1$，其中 $C_0=c/2$。在半径 $r$ 内积分卷积修正，先取 $R_1$ 在充分小的固定近球中的一阶质量，乘 $O(H(r))$；近球外的费用为 $O(r^3)$，因 $C_0$ 离零有界且 $R_1$ 可积。再用 $H(r)\gtrsim r^2$，得所需下界。

在 $D$ 中，$R_1w\le C_w R_1\rho/H(r)$。由预解式恒等式，
$$
  0\le R_1w-R_{1+\lambda\mathbf1_D}w
       =R_{1+\lambda\mathbf1_D}\lambda\mathbf1_D R_1w
       \le C_w R_1\rho/H(r).
$$
最后一步对 $\rho$ 再用同一恒等式。取 $\lambda\uparrow\infty$，便知 $D$ 上占据非零的折扣质量，在 $|y-x|\ge\delta$ 的起点 $y$ 上至多 $C_{\delta,w}r^3/H(r)$，渐近趋零。可只对可数个有理盒取版本。令 $x$ 落在相同宽度的二进开胞中，胞界有零体积，$y=x+z$ 随 $x$ 平移，故此上界在 (1) 中适用。按 $\delta\downarrow0$ 恢复所有非零跳幅，去掉严格正的时间折扣即得覆盖。于是 (1) 成立。

## 保留两个跳端而只读总占据

设 $w$ 为正常数加有界连续紧支非负势，$\phi$ 为在离对角线处紧支的非负连续函数，则
$$
 \begin{aligned}
   \int e^{-L(w)}\sum_{t\in\mathcal T}\phi(X_{t-},X_t)\,d\mu
      &=2\int \phi(x,x+z)(R_w f)(x)(R_w g)(x+z)
                                      \,dx\,\mathcal J(dz).          \tag{3}
 \end{aligned}
$$
确实在[有向两切口](opendirection.md)取外段势 $w$，内段势为常数 $q$，再乘 $q^2$。按[实际跳跃的网格计数](openjump.md#逐次加点)，以 $q^2e^{-q(t-s)}$ 读相邻内点的期望，就是速率 $q$ 的 Poisson 网上的相邻边求和。先在总时长的紧区间中取极限，外段权可换为全程权，因为最大网宽趋零，且网格上落在测试支撑内的边数一致可积，可用略大的 Lipschitz 上盖。取极限时区间端点可避开零测例外。放开时长限制也可先在势中加任意固定正常数，用 (1) 所引跳跃计数式和两时网格公式比较：无额外空间势时，全部网格求和的期望由 $q^2R_q(z)\,dz\to\mathcal J(dz)$ 和 $R_{\inf w} f,R_{\inf w}g$ 的连续有界性直接收敛到相应实际跳跃的期望，因此截断外没有损失。再以这份无空间势的读数作上盖。这样 (3) 由同一模糊极限得到。正折扣的常数大小可任取。
