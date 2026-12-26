# 物理质量的压强二阶差

**研究推导，待复核。** 取[质量稳定区间](stability.md#结论)，固定 $\kappa>0$ 和充分小的 $\delta_0>0$。这里的误差对充分大的 $\ell$、所有 $N\ge1$、每层充分大容许环面一致。记
$$
 L=5^N,\quad n=ML,\quad V=n^3,\quad E=e^{-\ell}=e\sqrt{\delta_0},
       \quad x_0=\epsilon=\delta_0/L,\qquad
                 \mu=\mu_*+\frac{s}{L}.
$$
其中 $d=2g^2\mu$，$g=E/\sqrt L$。这对应物理质量改变量 $t=2e^2 s/\delta_0$。$s$ 在一个固定对称区间 $[-s_*,s_*]$ 内。令 $Z(s)$ 为原有限环面配分，所有规范体积常数取同一份。

## 结论

若 $s,s\pm a$ 均在此区间，记 $\Delta_a^2 F(s)=F(s+a)-2F(s)+F(s-a)$，则
$$
 \boxed{\quad
  \left|\frac{\Delta_a^2\log Z(s)}{M^3}
                      -\frac{E^2 a^2}{2\kappa}\right|
         \le C E^2 a^2\ell^{-4}+ C E^6 .
       \quad}                                                       \tag{1}
$$
这一步控制有限间隔，$O(E^6)$ 误差不能直接除以趋零的 $a^2$。在[质量导数场](response.md)中将用聚簇处理这个问题。

## 分解配分

仍按从细到粗编号，记
$$
 L_j=5^j,\quad x_j=x_0 L_j,\quad
      r_{j+1}=g\sqrt{L_j},\quad
      m_j=V/L_j^3,\qquad 0\le j\le N.
$$
在第 $j$ 层定义一个带窗的实积分 $\mathcal Z_j(U)$，其中 $U$ 是第 $j$ 局部类的相互作用。

* $0\le j<N$ 时，取[从 $j$ 到 $j+1$ 的一步积分](window.md#统一的一步输入)，背景为真空 $F_{x_0}$，相互作用以 $U$ 代 $W_j$。即在原步窗口上积分 $e^{-\mathcal V_j(y;U)}$，$y$ 为各实标签，$\mathcal V_j$ 为步指数减去在零标签的值。记该窗口半径为 $P=K^2(-\log r_{j+1})^8$。此时 $\sum_q S_{j+1}(W_j)(q,F_{x_0})$ 与 $-\log\mathcal Z_j(W_j)$ 只差与 $s$ 无关的常数，见[密度公式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperEni.lean#L131-L141)。
* $j=N$ 时，取[最粗幺正规范标签](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L62-L78) $y$，$P=\ell^4$。在 $|y_u|\le P$ 的全立方内，最粗归一化数据为实模长 $\delta_0+E y_{\rm rad}$ 和键角 $E y_{\rm bond}$。称它们在最细单位的临界解为 $F(y)$。取
  $$
   \mathcal V_N(y;U)=
             g^{-2}\sum_q\mathrm{mE}_q(F(y))
         +\sum_q\big(U_q(F(y))-U_q(F_{x_0})\big)
         -\sum_q\log(1+E y_{q,\rm rad}/\delta_0).
  $$
  此时 $\mathcal Z_N(U)$ 为 $e^{-\mathcal V_N}$ 在该立方的积分。真空经典能量为零。

有
$$
              \log Z(s)=\mathrm{aff}(s)+
                  \sum_{j=0}^N\log\mathcal Z_j(W_j(s))
                            +O(M^3 E^6),                            \tag{2}
$$
其中 $\mathrm{aff}$ 为仿射函数，$W_j(s)$ 是实际 $\mu_*+s/L$ 的无移除递推。下式仅依赖 (2) 的二阶差。说明 (2) 的依据如下。

[末层分母的估计](../gauge/coarse.md#分母)中，原有符号和与空结构项的对数差至多 $C M^3 e^{-\ell^2}$。在空结构的指数和[真空常数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L65-L95)中，$\sum_q \mathrm{v0}_q$ 和参考 Hessian 项逐项抵消。站点雅可比留下上面的对数，$\exp(-\mu x_0^2 V)$ 只给仿射项，各步常数的全部质量依赖是[真空位置的 $\mathrm{vS}$](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L50-L55)，正给前 $N$ 个积分。其余是最粗格实际无保留集的局部能量及相互作用。

把这最后两项换成最粗层无孔的全数据函数，每站误差可取 $O(E^6)$。第一步由[最粗数据可容许](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L141-L147)及[逐层第一类比较](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L221-L228)，实际局部能量和相互作用与半径 $\lfloor r_{\rm geo}/4\rfloor$ 的折叠版本误差各至多 $e^{-\gamma K\ell/200}$，$r_{\rm geo}=\mathrm{rh}(0)\ge K\ell$。第二步用[局部类的指数界 (3)](fluctuation.md#内部的-hessian-比较)。在折叠球内的径向规范可作为全局规范变换延出，路径和大小 $O(r_{\rm geo} E P)$，故延拓后的全数据也满足统一小球条件。球内折叠数据与变换后数据相同，球外的差付 $C E^{-2} e^{-c r_{\rm geo}}$。原相互作用在真空为零。两种小量均可在选固定 $K$ 时达到所需指数。这里先用小场解和能量、相互作用的固定速率，再按需增大 $K$，随后才定小的 $\delta_0$ 和大的 $\ell$。这给 (2)。

## 带窗实积分的统一二次界

以下一律允许 $U$ 为任意两份端点 $W_j$ 的线性插值。写 $r=r_{j+1}$，包括 $j=N$ 时 $r=E$。令 $\mathcal H_j$ 表示经典能量（当前步包括核）在真空处对实标签的 Hessian。全窗口有
$$
 \begin{gathered}
            c I\le\mathcal H_j\le C I,\qquad
    \|\nabla_y^2\mathcal V_j(y;U)-\mathcal H_j\|\le C r(1+P),\\
       \|\nabla_y\mathcal V_j(0;U)\|_2\le C r\sqrt{m_j}.
 \end{gathered}                                                       \tag{3}
$$
对 $j<N$ 第一项用[一步 Hessian 的统一界](window.md#统一的一步输入)，取 $x_{j+1}\le\delta_0$ 足够小。对 $j=N$ 用[末层正下界](../gauge/coarse.md#末层的输入)。对任意第 $j$ 层局部作用 $B$，以 $\mathcal B_j(y)$ 记其在当前数据临界解上的总站点和减去真空值。在 $j<N$ 时，当前数据是相对于固定下一层真空的线性标签，在末层是上述幺正规范标签。有
$$
  \sup_y\|\nabla^2\mathcal B_j(y)\|\le C r^2\|B\|_j,\quad
  \|\nabla\mathcal B_j(0)\|_2\le C r\sqrt{m_j}\|B\|_j,\quad
  \sup_y|\mathcal B_j(y)|\le C m_j r P\|B\|_j .                     \tag{4}
$$

为核实 (3)–(4)，在 $r y$ 坐标中，各站函数在统一小复球内有界，经典项的界为 $C/r^2$，局部作用为 $C\|B\|_j$。这是小数据解、能量类及 Loc 的全纯条件。改变单个标签只改变其固定邻域的数据，故用[单开关局部界](fluctuation.md#内部的-hessian-比较)及 Cauchy 估计，任意至三阶的偏导在给定站点的界还带有到最远标签的指数衰减。取混合导数时，可先把最远的一个变量固定为原值，做函数差，其余变量保持同一复扰动。回到 $y$ 坐标每阶再付 $r$。每个固定指标所在行的二、三阶绝对值可求和，给 (4) 和经典二阶变化的 $C r P$。一步核为二次式，真实标签在树上为零。经典一阶在真空消失，末层雅可比的导数另按显式公式估计，得 (3)。

用上述正实积分归一为期望 $\langle\cdot\rangle$。有
$$
       \langle\|y\|_2^2\rangle\le C m_j,\qquad
       \operatorname{Var}(F)\le
           \langle(\nabla F,(\nabla^2\mathcal V_j)^{-1}\nabla F)\rangle .
                                                                        \tag{5}
$$
第一式对 $y e^{-\mathcal V_j}$ 取散度，窗口边界外法向与 $y$ 内积非负，再用 (3)。第二式为凸域上的 Brascamp–Lieb 界。简要证明是在光滑凸域以 Neumann 条件解 $-(\Delta-\nabla\mathcal V_j\cdot\nabla)u=F-\langle F\rangle$。分部积分两次，右边的平方积分等于 $\langle\|\nabla^2u\|_{\rm HS}^2+(\nabla u,\nabla^2\mathcal V_j\nabla u)\rangle$ 加非负的边界第二基本形式项。再用 $\operatorname{Var} F=\langle\nabla F\cdot\nabla u\rangle$ 及加权 Cauchy–Schwarz 即得。圆盘和区间的乘积可用光滑凸域从内逼近，取每个因子的归一半径高偶次幂之和小于一即可。

## 常径向方向

令 $\mathbf u$ 为在每个站点的实标量标签上取一、其余坐标取零的向量。记
$$
      D_j^{\,v}=1+\frac{8\kappa x_j^2}{\mathrm{pin}(j)},\qquad
      D_0^{\,v}=1 .
$$
这是在真空数据的导数，与[零背景的 $D_j$](stability.md#变量和局部界)不同。$\mathbf u$ 是 $\mathcal H_j$ 的本征向量，特征值为
$$
 \Lambda_j=\begin{cases}
        (2/25) D_{j+1}^{\,v}/D_j^{\,v}, & j<N,\\
        8\kappa\delta_0^2/D_N^{\,v},    & j=N .
       \end{cases}                                                   \tag{6}
$$
确实，实径向与键、虚方向在真空二次型中解耦，见[经典变分](../gauge/hessian.md#线性化)。常量径向模式消去此前各层后，由[合并的软钉 (5)](tree.md#合并高斯消元)将原质量 $8\kappa x_j^2$ 换为 $8\kappa x_j^2/D_j^{\,v}$，三维块体积及标签 $g/\sqrt{L_j}$ 给这一单位换算。尚有下一步时，该步方块平均的平方核在常量上再加 $2/25$，因 $2L_{j+1}/(125 L_j)=2/25$。用 $D_{j+1}^{\,v}-D_j^{\,v}=100\kappa x_j^2$ 即得 (6)。

实际积分中有
$$
            m_j^{-1}\operatorname{Var}(\mathbf u\cdot y)
                 =\Lambda_j^{-1}+O(P^{-1}+r(1+P)).                   \tag{7}
$$
上界由 (3)、(5)。下界取沿实标签的向量场 $b$，每个站点的分量为所在标量标签半径除以 $P$ 后的光滑截断，半径不超过 $P/2$ 取一，达到 $3P/4$ 取零。末层用实标签的绝对值。其余方向取零。则由第一矩估计 $\langle\|b-\mathbf u\|^2\rangle\le C m_j P^{-2}$，$\|\nabla b\|_{\rm HS}^2\le C m_j P^{-2}$。对 $D_b=b\cdot\nabla\mathcal V_j-\operatorname{div}b$，分部积分给
$$
 \langle D_b\rangle=0,\qquad
 \langle(\mathbf u\cdot y)D_b\rangle=\langle\mathbf u\cdot b\rangle,
 \qquad
 \langle D_b^2\rangle=
     \langle(b,\nabla^2\mathcal V_j b)+\operatorname{tr}((\nabla b)^2)\rangle .
$$
边界上每个相应的法向分量都在邻域内消失。代入 (3) 用 Cauchy–Schwarz 即得 (7)。

## 真空上的质量差

取 $B=W_j(s\pm a)-W_j(s)$，$b=\pm a/L$。有
$$
 \nabla\mathcal B_j(0)
   =\left(\frac{2 x_j r L_j b}{D_j^{\,v}}
                +O(x_j r L_j |b|\Lambda_\ell)\right)\mathbf u ,       \tag{8}
$$
其中 $\Lambda_\ell\le C E(1+\ell)^8$ 是[递推误差](stability.md#变量和局部界)。共轭对称使键与虚标签方向导数消失，各站实标量导数相同，因总站点和平移协变且标量标签没有块内限制。只须算常实标量变化。

对[相互作用和递推 (2)](counterterm.md#由局部相互作用限制二次系数)使用两份反项，取背景 $F_c$ 在 $c=x_0$ 的导数。最细层项是 $2V b x_0$。第 $l\le j$ 步的密度差逐站有界于 $C\lambda_l L_{l-1}|b|$，由[一步微分与轨道差](stability.md#一步对相互作用的微分)。它是 $c$ 的偶函数，因为全局规范可把标量反号。在 $|c|\le c_0/L_l$ 的盘上用 Cauchy，真空处导数至多为上界乘 $C x_0 L_l^2$。于是对该步的 $V/L_l^3$ 个站点求和，误差至多 $C V x_0 |b| \lambda_l$。取 $\delta_0$ 足够小保证真空在较小盘内。最后将 $c$ 的导数乘 $r/(L_j D_j^{\,v})$ 得对常实标签的导数，再除以 $m_j$，即 (8)。

## 求和

$\log\mathcal Z_j(U)$ 对输入 $U$ 的二阶方向导数正是 $\operatorname{Var}(\mathcal B_j)$。把两端各沿一条直线插到中心，用带积分余项的一阶 Taylor 式。两边的一阶和只读 $\Delta_a^2 W_j$，由 (4) 以及[轨道二差 (2)](stability.md#变量和局部界)，绝对值至多
$$
           C m_j (L_j a/L)^2 r^3 P^3 ,
$$
其中 $j=0$ 时该差为零，末层也可用 $\lambda_N\le C E(1+\ell)^8$，在末层把上式的 $P^3$ 放大为 $C(1+\ell)^{24}$。

对二阶项，用 (4)–(5) 和 $\|B\|_j\le C L_j |b|$ 得
$$
    \operatorname{Var}(\mathcal B_j-\nabla\mathcal B_j(0)\cdot y)
                    \le C m_j r^4 (L_j a/L)^2 .
$$
结合 (7)–(8) 与协方差的 Cauchy–Schwarz，在整个插值段上，二阶导数为
$$
  m_j \left(\frac{2 x_j r L_j a}{L D_j^{\,v}}\right)^2 \Lambda_j^{-1}
        +O\left(m_j(L_j a/L)^2
                    \big(r^4+x_j r^3+x_j^2r^2\ell^{-4}\big)\right).
$$
两端的积分余项权重各为 $1/2$。以 $q=L_j/L$ 表示级比，$m_j/M^3=q^{-3}$，$r=E\sqrt q,\ x_j=\delta_0 q$。由 $\sum_j q^\alpha(1+|\log q|)^d\le C_{\alpha,d}$（$\alpha>0$），以上所有误差除以 $M^3$ 再求和至多 $C E^2 a^2\ell^{-4}$。而主项除以 $M^3$ 后恰为
$$
    \frac{E^2a^2}{2\kappa}
       \begin{cases}
         (D_j^{\,v})^{-1}-(D_{j+1}^{\,v})^{-1}, & j<N,\\
         (D_N^{\,v})^{-1},&j=N .
       \end{cases}
$$
中间项全部相消，$D_0^{\,v}=1$。合并 (2) 即得 (1)。若只保留最粗格实径向模式，会缺少所有中间步的差值。
