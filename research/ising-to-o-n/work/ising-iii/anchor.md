# 从格点构造共形的单应力 Ward 插入

这是一个条件结果。输入是共形的磁场矩极限。输出是**非局域**的单应力插入，含任意阶、可重叠磁窗的 Ward 等式，有分离点共形律与标准的应力磁磁三点系数。格点代表对磁阶、磁窗和外腿颜色均通用。没有得到两枚这样的格点代表的乘积极限、联合反射正性或固定支撑的应力。文末给出一种检验，说明这一区别有实质内容。

## 假设和结论

令 $s_u\in S^{N-1}$，$u\in\mathbb Z^3$，取有限 $\beta$ 的最近邻铁磁零场自由耗尽态，允许 $N=1$。设 $a\downarrow0$ 沿所讨论的格距族，$q=a^3 z(a)>0$，

$$
\Phi_a(f)=q\sum_u f(au)\cdot s_u,\qquad f\in C_c^\infty(\mathbb R^3,\mathbb R^N).
$$

假设如下。

* 各阶磁矩在乘积测试上收敛。记极限为 $S_m$，在文字或公式中按各腿的自旋指标收缩。
* $b_a=a^{-3}q^2=a^3z(a)^2\to0$。
* 证明 Ward 时，假定 $S_m$ 具有共同维数 $\Delta$ 的无穷小全局共形律，作为含重合点的分布成立。证明分离点的初级场定律时再要求互离点上光滑和 Möbius 协变，含反演。

第一条蕴含每个固定颜色序列的磁矩测度在紧集上局部弱收敛。事实上每项格点矩非负，将铁磁指数逐边按坐标展开，均匀球面测度下奇幂积分为零，偶幂积分非负。先在有限自由盒成立，再取极限。以紧支非负光滑函数控制各紧集的总质量，乘积测试稠密即得断言。相同论证给出一条以后反复使用的界，所有支于固定紧集且上确界至多一的格点向量函数 $f$ 满足

$$
\sup_a\|\Phi_a(f)\|_p\le C_{p,K},\qquad p<\infty,
\tag{1}
$$

只须展开更高偶次幂，以逐分量正的同一光滑测试控制。

若磁二点测度无对角原子质量，即对角集合质量为零，则第二条也随之成立。逐点 $\mathbb E(s_u^1)^2=1/N$，在固定正体积盒内的同址贡献为 $\asymp b_a$，用连续上界压到对角邻域即可。若所有磁矩无对角质量，则分离点的有限共形律经局部换元即给完整分布律，进而给第三条的无穷小版本。这些蕴涵都不要求纯幂渐近振幅。

令

$$
Ev=\tfrac12(\nabla v+\nabla v^t)-\tfrac13(\operatorname{div}v)I,
\qquad
W_v f=-\operatorname{div}(vf)+\tfrac{\Delta}{3}(\operatorname{div}v)f .
$$

存在一个只用原格点自旋、单点条件律、有限体积重采样及显式核的线性泛函 $\mathcal T_a(H)$，$H$ 为任意紧支光滑矩阵测试。它逐样本只依赖 $H$ 的对称无迹部分，且 $\mathbb E\mathcal T_a(H)=0$。设

$$
\mathcal B_m(H;\mathbf f)=\lim_{a\downarrow0}
\mathbb E\left[\mathcal T_a(H)\prod_{j=1}^m\Phi_a(f_j)\right].
$$

该极限用前两条即存在。加上第三条的分布律后有

$$
\mathcal B_m(Ev;\mathbf f)=\sum_{j=1}^m S_m(f_1,\ldots,W_v f_j,\ldots,f_m)
\tag{2}
$$

对所有 $v\in C_c^\infty$ 成立。由于迹测试为零，左边可改写为完整对称应变。加上分离点的假设后，分离核光滑、在应力点守恒，且该点为维数三的对称无迹初级场。若 $S_2^{bc}(x,y)=c\delta_{bc}|x-y|^{-2\Delta}$，记

$$
V=\frac{x-z}{|x-z|^2}-\frac{y-z}{|y-z|^2},
$$

则

$$
\mathcal B_{2,ij}^{bc}(z;x,y)=
-\frac{3\Delta c\,\delta_{bc}}{8\pi}\,
\frac{|x-y|^{3-2\Delta}}{|z-x|^3|z-y|^3}
\left(\frac{V_i V_j}{|V|^2}-\frac{\delta_{ij}}{3}\right).
\tag{3}
$$

## 在磁点固定规范

以下将 $H$ 替换成其对称无迹部分。先把无穷远固定，取

$$
P_\infty=(E^* E)^{-1} E^*,\qquad
(E^*E)v=-\tfrac12\nabla^2 v-\tfrac16\nabla\operatorname{div} v.
$$

这里 $\nabla^2$ 是逐分量 Laplace 算子。一个明确公式为

$$
(P_\infty H)_k(y)=-\int \partial_i G_{kj}(y-z) H_{ij}(z)\,d^3z,\quad
G_{kj}(r)=\frac1{16\pi}\left(\frac{7\delta_{kj}}{|r|}+\frac{r_k r_j}{|r|^3}\right).
\tag{4}
$$

逆符号是 $2|\xi|^{-2}(I-\xi\xi^t/(4|\xi|^2))$，这也检验了系数。对紧支光滑 $v$ 有 $P_\infty Ev=v$。对在无穷远按 $O(|y|^{-1})$ 衰减、各阶导数逐级多衰减一幂的 $v$ 同样成立，截断至半径 $R$ 后，固定有界区的截断误差由 $\int_R^\infty O(r^{-2})\,dr$ 控制。

设 $g$ 是共形换元，$Dg=\Omega R$，其中 $R$ 正交。速度按 $g_*v(g y)=Dg(y)v(y)$ 推前，矩阵按 $g_* H(g y)=R(y)H(y)R(y)^t$ 推前。无迹应变满足 $E(g_*v)=g_*(Ev)$，由 $g^*\delta=\Omega^2\delta$ 的 Lie 导数取无迹部分立即得到。式 (4) 在相似变换下等变，但未固定其他点时无需声称它对反演等变。

现在固定磁点 $x$，令 $I_x(y)=(y-x)/|y-x|^2$。选紧支光滑 $u_x$，在 $r=y-x$ 小时令

$$
u_{x,i}(x+r)= H_{ij}(x)r_j+
\tfrac12(\partial_j H_{ik}+\partial_k H_{ij}-\partial_i H_{jk})(x)r_j r_k.
$$

一个固定径向截断即可。其对称梯度匹配 $H$ 的一阶 Taylor 多项式，故 $F_x=H-Eu_x$ 在 $x$ 二阶消失。定义

$$
v_x=P_x H=u_x+(I_x^{-1})_* P_\infty (I_x)_* F_x.
\tag{5}
$$

在反演图中，$\widetilde F_x=(I_x)_*F_x$ 是光滑的，零点附近为零，且 $\partial^k\widetilde F_x(w)=O((1+|w|)^{-2-k})$。式 (4) 绝对收敛并给出 $\partial^k P_\infty\widetilde F_x(w)=O((1+|w|)^{-1-k})$。例如在 $|z-w|<|w|/2$ 的光滑截断内将导数移到源和截断，在外部对核求导，用 $\int_{|z|<R}(1+|z|)^{-2}\,dz=O(R)$。这些估计对紧集内的 $x$ 统一。推回后，$v_x-u_x$ 及其前两阶空间导数分别为 $O(|r|^3),O(|r|^2),O(|r|)$。于是在紧集上 $v_x(y)$ 与前两阶 $y$ 导数都联合连续，且

$$
v_x(x)=0,\qquad D_y v_x(x)=H(x),\qquad \operatorname{div}_y v_x(x)=0.
\tag{6}
$$

任何换用的紧支 $u'_x$ 只需满足 $H-Eu'_x=O(|r|^2)$。这时式 (5) 的变化是共形 Killing 场。事实上 $w=u'_x-u_x$ 的二阶 Taylor 多项式 $K$ 满足 $EK=0$，且 $w-K$ 在反演图的无穷远衰减如 $|y|^{-1}$。反演将平移、转动、伸缩、特殊共形向量场的线性空间保持到自身，所以 $(I_x)_*(w-K)$ 在反演图的零点也光滑。由 (4) 的左逆性得到变化恰等于 $K$。特别地，对于紧支速度 $v$，

$$
P_x Ev=v-K_x(v)
\tag{7}
$$

其中 $K_x(v)$ 是一个共形 Killing 场，参数为 $v$ 在 $x$ 的光滑 jet。若 $H$ 的支撑避开 $x$，可直接取 $u_x=0$。此时对使相关点有限、极点避开测试支撑的 Möbius 换元有

$$
P_{g x}(g_*H)=g_*(P_x H).
\tag{8}
$$

理由是 $I_{g x}\circ g\circ I_x^{-1}$ 固定无穷远，因而为相似变换。这里无需在极点上解释 $g$。

## 连续公式与 Ward 证明

对 $m>0$ 定义

$$
\mathcal B_m(H;\mathbf f)=
\frac1m\sum_{i=1}^m\sum_{j\ne i}
\int S_m(d\mathbf x)\, f_i(x_i)
\,(W_{v_{x_i}} f_j)(x_j)\prod_{k\ne i,j}f_k(x_k).
\tag{9}
$$

指标均按对应磁腿收缩。$m=0$ 定义为零。测试为紧支连续函数，由 (1) 后的测度论证可积。对 $j\ne i$，$W$ 在 $x_j$ 求导，固定 $x_i$。分布等价写法为

$$
\frac1m\sum_i\sum_j\left[
v_{x_i}(x_j)\cdot\partial_{x_j} S_m+
\tfrac\Delta3 (\operatorname{div}_y v_{x_i})(x_j)S_m\right].
\tag{10}
$$

在第一项系数乘在分布导数之外。$j=i$ 时该系数作为 $x_i$ 的函数恒为零，第二项也由 (6) 为零。这一步避免了把对锚点的全导数误换为对速度变量的偏导数。

令 $H=Ev$。由 (7)，式 (10) 每个 $i$ 中多出的 $K_{x_i}(v)$ 项为零。将它展开为十个固定共形 Killing 场的线性组合，系数是 $x_i$ 的光滑函数，乘在全局共形分布等式之外，故在重合点也成立。剩下的就是 (2)。特别地 $\nabla_z\cdot\mathcal B_m=0$ 于 $z$ 与所有磁点分离的开集。

若所有点互离，在测试支撑避开磁点的局部区域，(4)、(5) 用的是光滑核，仅在 $z=x_i,x_j$ 可能奇异。对 (10) 的每项用 (8) 及

$$
\operatorname{div}(g_*v)(g y)=\operatorname{div}v(y)+3 v(y)\cdot\nabla\log\Omega(y)
$$

变换，右端最后一项抵消磁因子 $\Omega^{-\Delta}$ 的导数。应力变量 $z$ 换元的体积因子给出 $\Omega(z)^{-3}$，两个矩阵指标按 $R(z)$ 变换。故分离核有完整初级场定律。

对两点磁核，移一磁点至无穷远，沿剩余两点连线的旋转及无迹性给出唯一张量形状，缩放固定幂次，推回即 (3) 右侧的形式。取 $v(y')=(y'-x)\chi(|y'-x|/\epsilon)$，$\chi$ 近零为一，在半径二外为零。磁点先以互离小窗逼近，(2) 右边为 $\Delta S_2(x,y)$。左边仅在环带，令 $\epsilon\downarrow0$，径向积分 $\int\chi'(r)\,dr=-1$，角向收缩 $4\pi(1-1/3)=8\pi/3$。于是系数为 $-3\Delta c/(8\pi)$，符号与 Ising III 相同。

## 格点代表

记 $m_u=\mathbb E[s_u\mid s_{w\ne u}]$。单点条件律相对于均匀球面概率的密度为 $p_u(s)=\exp(\beta s\cdot\sum_{w\sim u}s_w)/Z_u$，有与 $u$ 无关的正下界。定义

$$
L_u(d)=N\,p_u(s_u)^{-1}s_u\cdot d,\qquad
A_u=L_u(m_u)
$$

其中 $d$ 不依赖 $s_u$。于是 $\mathbb E_u L_u=0$，$\mathbb E_u L_u s_u=d$，$\mathbb E_u L_u s_u^i s_u^j=0$。这对 $N=1$ 也成立。与[条件位移](../ward/contact.md)使用同一单点机制。

令 $D_k^a s_w=(s_{w+e_k}-s_{w-e_k})/(2a)$，$\omega_x(y)=(\Delta/3)\operatorname{div}_y v_x(y)$，

$$
B_w^u=L_w\left(\sum_k v_{au}^k(aw)D^a_k s_w+\omega_{au}(aw)m_w\right).
$$

取有限格点盒 $\Lambda_a$，其物理内半径趋于无穷。令 $R_t$ 为作用于函数的核，独立地对盒内每个点以概率 $t$ 保留原自旋，否则换成独立均匀球面自旋。$R_t^*$ 是原 Gibbs 律下的伴随。具体地，固定盒外自旋，令 $p_\Lambda$ 为盒内相对乘积均匀律的条件密度，则 $R_t^* U=p_\Lambda^{-1}R_t(p_\Lambda U)$，因为该核对乘积均匀律自伴。定义

$$
\mathcal T_a(H)=\int_0^1 R_t^*\left[
\sum_{u,w\in\Lambda_a:\ |u-w|_1>1} A_u B_w^u\right]\frac{dt}{t}.
\tag{11}
$$

这是原格自旋的单个函数，定义不含磁阶、测试族或有限阶截断。对每个非邻点对，给定其余自旋后二点条件独立。与任何函数配对，若 $u,w$ 中任一点被重采样，另一边在该点与原自旋无关，条件均值给零。所以伴随后的项含因子 $t^2$，式 (11) 在每个固定格距有界可积，且均值为零。界可以随盒增长，后面只证明磁混合矩收敛。

## 磁矩极限的证明

用有限维交换代数 $\mathcal A=\mathbb R[\epsilon_1,\ldots,\epsilon_m]/(\epsilon_1^2,\ldots,\epsilon_m^2)$ 保留所有标签。令 $F=\sum_j\epsilon_j f_j$，$l_w=F(aw)\cdot s_w$。所有 $O$ 界逐系数成立，取系数绝对值之和也成立。写

$$
h_w=t e^{q l_w}+(1-t)\int e^{q F(aw)\cdot s}\,d\rho(s),\qquad
Z=\prod_w h_w=R_t e^{\Phi_a(F)}
$$

其中 $\rho$ 为球面概率，格距充分小时盒已覆盖测试支撑。每个 $h_w$ 有常数项一。式 (1) 与 $\log h_w=tq l_w+O(q^2)$ 给

$$
Z=e^{t\Phi_a(F)}+O_{L^p}(b_a),\qquad \|Z\|_p\le C_{p,K},
\tag{12}
$$

对 $t\in[0,1]$ 一致。

条件化 $u,w$ 后，$\mathbb E_u[A_u e^{q l_u}]=q F(au)\cdot m_u+O(q^3)$。可将右边换成 $q l_u+O(q^3)$ 放回全期望，因为其余乘子 $\prod_{r\ne u,w} h_r$ 和另一点的条件结果都不依赖 $s_u$。同理，$B_w^u$ 的一阶项中的 $m_w$ 可换回 $s_w$。余项由条件积分的原多项式给出，是其他自旋的函数。分别除以 $h_u,h_w$ 并乘回 $Z$，得到精确配对

$$
\mathbb E\big[(R_t^*\textstyle\sum_{u,w}' A_u B_w^u)e^{\Phi_a(F)}\big]
=t^2\mathbb E\big[ Z\textstyle\sum_{u,w}' a_u b_w^u\big],
$$

其中撇号表示非邻点对。两因子有展开

$$
\begin{aligned}
a_u&=q l_u+O(q^2),\\
b_w^u&=\sum_k v_{au}^k(aw)\left[
q F(aw)\cdot D_k^a s_w-tq^2 l_w F(aw)\cdot D_k^a s_w+O(q^3/a)\right]\\
&\quad+\omega_{au}(aw)\left[q l_w+O(q^2)\right].
\end{aligned}
\tag{13}
$$

每个方括号的余项与 $u$ 无关，因 $L_w$ 对向量线性。只在固定紧集内求和。以下说明正是一次条件分数已足够处理二次碰撞。

1. 用右侧局部公式补齐 $|u-w|_1\le1$ 的项，成本 $O(a^{-3}q^2)=O(b_a)$。这里用 (6) 给 $v_{au}(aw)=O(a)$，所以有 $a^{-1}$ 的差分也不损失幂。
2. 对固定 $u$，$\sum_w b_w^u$ 在所有固定 $L^p$ 一致有界。一阶项离散分部求和后用 (1)。二阶项利用按无向边配对的恒等式
    $$
    \sum_w C_w^{ij} s_w^i D_k^a s_w^j
    =\sum_w \frac{C_w^{ij}-C_{w+e_k}^{ij}}{2a}s_w^i s_{w+e_k}^j
    $$
    对称矩阵 $C_w=C_w^t$ 即可，取 $C_w=v_{au}^k(aw) F(aw) F(aw)^t$。故成本 $O(b_a)$。三次余项总成本 $O(a^{-4}q^3)=O(a^{1/2}b_a^{3/2})$。于是 $a_u$ 的 $O(q^2)$ 余项对整个双和只贡献 $O_{L^p}(b_a)$。
3. 留下 $q l_u$ 后，先对 $u$ 求和。位置系数 $v_{au}^k(aw),\omega_{au}(aw)$ 及其对 $w$ 的一阶空间差商均有界，故它们与 $q l_u$ 的和按 (1) 在每个 $L^p$ 一致有界。重复第 2 步的边恒等式，矩阵系数允许随机，因为恒等式逐样本成立。二阶和余项的总误差仍为 $O_{L^p}(b_a+a^{-4}q^3)$。
4. 对剩余的 $w$ 差分分部求和，得到双线性式
    $$
    U_a=q^2\sum_{u,w}l_u\,
    \left[-\sum_k D_k^a(v_{au}^k F)(aw)+\omega_{au}(aw)F(aw)\right]\cdot s_w .
    $$
    其每个系数在所有固定 $L^p$ 有界。展开更高偶次幂，用磁矩逐颜色非负和有界系数，以固定光滑正窗控制即可。由 (5)、(6) 的联合连续性，方括号在紧集上一致趋于 $W_{v_{au}} F(aw)$。结合磁矩测度的局部弱收敛即可取极限。

最后 (12) 允许用 $e^{t\Phi_a(F)}$ 代替 $Z$。取 $\epsilon_1\cdots\epsilon_m$ 系数时，$U_a$ 提供两条不同标签的腿，另 $m-2$ 条腿给 $t^{m-2}$。原来的 $t^2$ 与 (11) 中的积分恰给 $\int_0^1 t^{m-1}dt=1/m$。$m=0,1$ 时系数为零。由此逐阶得到 (9)。

## 为什么这尚未构成局域应力

式 (11) 可读出正确的混合响应，然而格点支撑并不跟随 $H$。共形性本身也不会补足这一点。一个检验来自磁场成对融合。假设全磁场恰好为高斯场，协方差 $G(x,y)=|x-y|^{-2\Delta}$，$\Delta>0$。即使输入完全共形，(9) 一般也不满足局域应力应有的真空通道因子化。

固定 $x,y$，测试 $H$ 避开它们。在 $b$ 附近放两磁点 $b,b+r n$，也避开 $x,y$ 和 $H$。在 (10) 中，先对 $n$ 作球面平均，再乘 $r^{2\Delta}$ 取极限。在 Wick 项 $G(x,y)G(b,b+rn)$ 中，任一固定平滑速度在近对上的首阶反应为

$$
-2\Delta n^t Dv(b)n+\tfrac{2\Delta}3\operatorname{div}v(b),
$$

角平均为零。速度锚在近对时，两者均趋于同一 $v_b$，同样成立。其余 Wick 项光滑，乘 $r^{2\Delta}$ 后消失。因此极限为

$$
\tfrac12\mathcal B_2(H;x,y)+\tfrac12\mathcal D_{v_b}G(x,y),
\qquad
\mathcal D_v G=\sum_{p=x,y}(v(p)\cdot\partial_p+\tfrac\Delta3\operatorname{div}v(p))G.
\tag{14}
$$

后项通常依赖 $b$。这可直接在将 $b$ 送到无穷远的坐标图中检验。式 (4) 给出的应力点核在 $|z|\to\infty$ 一般有 $|z|^{-3}$ 项，(3) 仅有 $O(|z|^{-6})$。具体取 $x=0,y=e_1,z=R e_1$，极化 $A=\operatorname{diag}(1,-1,0)$。由 (4)，$K_A(r)=-\partial_iG_{kj}(r)A_{ij}$ 的向量形式为

$$
K_A(r)=\frac1{16\pi}\left(6\frac{Ar}{|r|^3}+3\frac{r(r^tAr)}{|r|^5}\right).
$$

于是 $\partial_1 K_A^1(-R e_1)=-18/(16\pi R^3)$，$\operatorname{div}K_A(-R e_1)=-18/(16\pi R^3)$。式 (14) 后项的核为 $24\Delta/(16\pi R^3)+O(R^{-4})$，与 (3) 不同。以支撑很小的平滑窗代替点极化仍有差异。故即使在三维自由标量 $\Delta=1/2$，此构造也没有自动选出 Wick 应力。这个反例明确指出，要从 (2) 前进到局部应力，必须控制横向无迹部分在高阶磁背景中的选择。
