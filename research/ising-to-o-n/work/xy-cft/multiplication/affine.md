# 带最高阶步长的条件方程及一阶约化

**固定共形聚点上的推导，待复核。** 用[最高阶方程 (1)–(3)](socle.md)中的 $E\subset\mathfrak m\subset\mathcal A$、$\mathfrak m E=0$、$\chi,D,C,\nu(x),f(x)$。先构造给定步长的非驻定形式律，再将[实际余项定理](extension.md)中最高阶弱势的要求换成只涉及一阶切向的判据。

## 一条仿射形式链

任给 $x\in\mathfrak m^r$ 且 $a=f(x)\in E^r$。对全部整数 $j$，定义
$$
        u_j=u(x)+j\chi(a),\qquad
        \rho_j=\nu(x)+C(a)+jD(a).
$$
则
$$
 \boxed{\qquad
        \Psi(u_j)=u_{j+1},\qquad
        \rho_j=\rho_{j+1}\mathscr L_{u_j},\qquad
        \rho_j K=\rho_{j+1}.
       \qquad}                                                       \tag{1}
$$
$\rho_j$ 平移不变，单点条件比对数相对 $q$ 的变化为 $u_j$。其有限盒各阶密度有任意固定矩的多项式盒界，对数密度有[指数四角差 (1)](stationary.md#驻定有限代数的盒对数自动具有指数四角差)，常数允许乘 $C(1+|j|)^C$。若把 $x$ 换成 $x-C(a)\varphi$，则 $a$ 不变，新的 $\rho_0\varphi=x$。

因 $L\chi=\chi$，第一式由 $\mathfrak m E=0$ 立即成立。记 $\mathscr L=\mathscr L_{u(x)}$，$\mathcal L'_a$ 为实部上沿 $\chi(a)$ 的一次后验变化。则 $\mathscr L_{u_j}=\mathscr L+j\mathcal L'_a$。由[一阶归一公式](contact.md#取根与驻定泛函)和 $C$ 的定义，有 $q\mathcal L'_a=D(a)(1-\mathcal L)$、$C(a)(1-\mathcal L)=D(a)\mathcal L$。故
$$
        \rho_{j+1}\mathscr L_{u_j}
              =\nu(x)+C(a)\mathcal L+(j+1)D(a)\mathcal L
                             +jD(a)(1-\mathcal L)=\rho_j .
$$

记 $\Gamma^{j}_z$ 为 $u_j$ 在第 $z$ 位的单点条件算子，$\pi z$ 为祖先位置。由[单点 Bayes 恒等式 (5)](../relative/formal.md#条件算子与两种消去)的证明，细端用 $\Gamma^{j}$，粗端用 $\Gamma^{j+1}$，有
$$
    \Gamma^{j+1}_{\pi z}\mathscr L_{u_j}(1-\Gamma^{j}_z)=0 .
                                                                    \tag{2}
$$
这里粗端的根预测恰为 $u_{j+1}$。对 $G=(1-\Gamma^j_z)F$，令
$$
                  G_n=\mathscr L_{u_{j+n-1}}\cdots\mathscr L_{u_j}G.
$$
则 $\Gamma^{j+n}_{\pi^n z}G_n=0$。去掉常数后的 $G_n$ 在每个 $\mathcal S_\infty$ 范数中指数趋零。确实，在模常数空间实部幂由[反向收缩 (4)](../relative/graded.md#反向指数收敛保留)控制，展开时至多插入幂零阶数那么多次正阶项。每项在所需连续性估计中只多付 $1+|j|+n$ 的固定幂，故[驻定幂的证明](../relative/formal.md#单点条件缺陷沿祖先上推)仍适用。$\pi^n z$ 最终为零，$\Gamma^{j+n}_0$ 保常数，范数亦至多多项式增长，因此 $G_n$ 全部指数趋零。$\rho_j G=\rho_{j+n}G_n$ 随之为零，得单点 DLR。再依同一 Bayes 等式逐个消去有限个粗位，得到
$$
         \rho_{j+1}(g\,\mathscr L_{u_j}F)=\rho_j(F K^*g)
$$
于粗柱 $g$。取 $F=1$ 得 (1) 第三式。

为证平移不变，写 $\delta_y=\rho_j\tau_y-\rho_j$。它只取值于 $E$，因为模 $E$ 后已回到驻定情形。它与 $j$ 无关，因 $D(a)$ 平移不变。两份平移前后的正式 DLR 相减，得 $\delta_y$ 满足实部的齐次 DLR。因此对任一固定 $y$ 和柱 $F$，$z\mapsto\delta_y(\tau_z F)$ 是整数上的多项式，由[平移差的实引理](../relative/formal.md#平移差先是多项式)。取三个单位 $y$ 就得到 $z\mapsto\rho_j(\tau_z F)$ 本身为多项式，沿三条坐标轴按序作离散求和即可。由 (1) 第二式和后验平移相容，
$$
                  \delta_{b^n y} F=\delta_y(\mathcal L^n F)\to0 .
$$
左侧是 $b^n$ 的多项式，只能恒为零，特别 $n=0$ 时为零。

最后，$\nu(x)$ 的密度多项式盒界由[反向逆的矩证明 (2)](stationary.md#泛函只损失固定幂)直接给出，该证明只用 $\nu(x)\mathscr L=\nu(x)$。$C(a),D(a)$ 也有同样的连续性，由实部指数收缩及 $D(a)$ 的平方零驻定律。用 (2) 后已证的 DLR，按[消去内盒的全部势](stationary.md#先消去内盒的全部势)先得任意负幂的四角误差，常数多付 $1+|j|$ 的固定幂。再利用所有祖先 $j-1,j-2,\dots$ 上 (1) 的第三式做同文[指数提升](stationary.md#沿驻定链升为指数)。末端任意负幂和失败指数都能吸收额外的时间多项式。

## 只需排除一阶的线性增长

在同一 $q$ 上提出下列一阶判据。$\zeta$ 是平移及所用有限群不变的零质量实柱泛函。其有限盒密度 $S_N$ 关于 $q$ 在某个 $L^p$、$p>1$ 中有多项式上界，且有[四角 (8)](../armmotion/rectangle.md#其它矩与量词)。要求
$$
 \boxed{\quad
       \zeta K-\zeta=D(w),\qquad \zeta\varphi=0
                 \quad\Longrightarrow\quad w=0 .
       \quad}                                                       \tag{3}
$$
减去 $D(\zeta\varphi)$ 可使任何 $\zeta$ 满足第二个条件，不改第一个等式。若还要求 $\zeta=0$，称为加强判据。两项判据在 $\zeta$ 的根有一份三次方权的弱势时，由[最高阶公式](socle.md#允许一份未驻定的最高阶)成立。

取[实际归一余项](extension.md#一阶已知时所需的剩余条件)，给定其 (1)、(3)，先不要求该文的第三条弱势假设。在该文 (4)–(8) 构造的代数与 $\mu$ 上，记 $x=\mu\varphi$，$\mu K-\mu=\epsilon D(v)$。令 $\epsilon a=f(x)$。以 $x-\epsilon C(a)\varphi$ 为中心参数，用 (1) 得另一份律
$$
          \rho_0=\nu(x)+\epsilon\big(C(a)-D(C(a)\varphi)\big),
           \qquad
          \rho_0\varphi=x,\qquad
          \rho_0 K-\rho_0=\epsilon D(a).
$$
两律在模 $E=\mathbb R\epsilon$ 后相同。故 $\mu-\rho_0=\epsilon\zeta$，并且
$$
             \zeta\varphi=0,\qquad
                   \zeta K-\zeta=D(v-a).                            \tag{4}
$$
这一 $\zeta$ 满足 (3) 的真实矩及四角假设。因为两份密度实部为一且差仅在 $E$，取对数时差保持原样。$\mu$ 的四角界用[实际余项 (8)](extension.md#分开提升概率和对数后的四角估计)，$\rho_0$ 用本页首节。特别地，不必把低阶非线性余项当成另一项未知外源。

由 (3) 得 $v=a$，即实际余项的[漂移识别 (9)](extension.md#读出有限阶方程)。若使用的归一量没有额外放大，这已足够得到该文 (2)。若允许放大，用加强判据还得 $\mu=\rho_0$，故原证明中的非消失反证和固定柱展开 (10) 全部保留。因而在一阶缓增分类能作用于这样的切向时，同一证明自动处理全部高阶。

只需对整数 $j$ 的仿射列 $\zeta_j=\zeta+jD(w)$ 作分类。它逐步满足 $\zeta_{j+1}=\zeta_j K$，$S_{j,N}$ 的矩和四角常数至多线性增长。由[一次补读](../comparison/step.md#每张混合表的根差分)和[临界回拉](../weakform/closure.md#真实输入和结论)，可先在每个 $3-\eta$ 的层权及较低的固定实矩上得到严格整格轨道。这里使用的是已给出的密度矩、四角和有限盒相容性，均不再需要两份真实概率差的表示。
