# 未假定质量隙的磁通谱和红外判据

**研究推导，待复核。** 取[质量轴的共同族](comparison.md#连续磁通)中满足完整旋转和反射正性的成员。使用 $Y=J/c_e$，$c_e=e/(2\pi)$，协方差上界为横向投影 $P_T$。本页在固定 $e$ 取连续律，随后改变观测长度。谱表示本身适用于任意同样满足这些二阶假设的实守恒轴向量场。

## 从法向读数取零横动量

记 $r=|p|^2$。有唯一的正测度 $\rho$ 于 $[0,\infty)$，总质量至多一，使
$$
 \boxed{\quad
  \Sigma_Y(p)=\Pi_T(p)f(r),\qquad
          f(r)=\int_{[0,\infty)}\frac{r}{r+M^2}\,d\rho(M).
 \quad}                                                        \tag{1}
$$
这里 $\Pi_T(p)=I-pp^{\mathsf T}/r$。等式先按几乎处处理解，右端给 $p\ne0$ 的连续代表。质量零的原子允许存在。

**证明。** 平移和全正交对称给第一式的形式，$0\le f\le1$。可先将任一有界乘子代表按同时旋转平均，再用每个 $p\ne0$ 的稳定子及横向性。取法向空间窗 $\psi$，横动量 $q\in\mathbb R^2$，时间动量 $\omega$。由[法向切片](slice.md#切片的构造)，
$$
    C_\psi(u)=\int e^{-a|u|}\,d\eta_\psi(a),\qquad
    2\int a\,d\eta_\psi(a)\le\|\nabla\psi\|_2^2 .
$$
这里直接用无隙的闭正半群，支持为 $a\ge0$。$\eta_\psi$ 在零处没有原子，因为时间 Fourier 分布由有界乘子配对给出，没有 Dirac 质量。因而对 $\|\nabla\psi\|_2=1$ 的窗有
$$
 \int |q|^2|\widehat\psi(q)|^2
           \frac{f(\omega^2+|q|^2)}{\omega^2+|q|^2}\frac{d^2q}{(2\pi)^2}
        =\int\frac{2a\,d\eta_\psi(a)}{\omega^2+a^2}.                \tag{2}
$$
法向插入自动给所需的 $|q|^2$。令上述横动量概率密度支于趋零的环带。左端在任意 $0<\delta<|\omega|<R$ 上按 $L^1$ 收敛到 $f(\omega^2)/\omega^2$，因为局部可积函数对平移连续，此处变量换元 $\omega^2$ 的 Jacobian 有界。右端对质量至多一的测度取弱星子列，在 $C_0([0,\infty))$ 上收敛。这给 (1)。右端测度可在趋零时聚出零原子。

唯一性可将 $z=(1+M^2)^{-1}$，对 $f(r)/r$ 在 $r=1$ 取全部导数，得到 $z\,d\rho$ 推前到 $[0,1]$ 的所有矩。多项式稠密及 $z>0$ 证明唯一性。证明没有把可测乘子直接限制到一条零测直线。

[轴点反演与单流反射谱](../diagonal/spectrum.md#谱测度)的公式将 $d\nu$ 换成 $d\rho$ 后继续成立，容许 $M=0$。例如任一紧支非零法向空间窗 $\psi\in H^1$ 的正时间协方差为
$$
 \int\!d\rho(M)\int
  \frac{|q|^2 |\widehat\psi(q)|^2}{2\sqrt{|q|^2+M^2}}
       \exp[-u\sqrt{|q|^2+M^2}]\frac{d^2q}{(2\pi)^2},\qquad u>0 .
$$
在零质量处被积核最多为 $|q|/2$ 乘窗平方。非零谱时单流谱底、任一此类法向窗的指数率均为 $\inf\operatorname{supp}\rho$。当右侧为零，法向窗的谱底已经给出单流谱底为零。

## 受控参考质量以上的归一化

取[固定电荷的中心 GG 真空](../diagonal/maxwell.md#结论)为 $t=0$。层质量、反项与格距沿同一列比较。对全部 $t\ge0$，有
$$
       \|\rho_t\|=1,\qquad
          \rho_t([R,\infty))\le C R^{-\sigma'}\quad(R\ge1)
\tag{3}
$$
对某些 $C,\sigma'>0$ 可在该半轴共用。确实由[逐站质量序](order.md#有限环面)，$f_0(r)\le f_t(r)\le1$。所以 $\|\rho_t\|=\lim_{r\to\infty}f_t(r)=1$。取 $\sigma'<2$ 使参考谱有 $\sigma'$ 阶矩，则
$$
 \rho_t([R,\infty))\le2(1-f_t(R^2))
              \le2(1-f_0(R^2))\le 2 R^{-\sigma'}\int M^{\sigma'}\,d\rho_0(M).
$$
由[物质流的互补式](../diagonal/matter.md#横向场)，这还给[短距 Maxwell 场和与原场的渐近独立性](../diagonal/maxwell.md#从二点到全律)。短距结论只用比较下界和横向次高斯界，因而不需要排除[形状比较](comparison.md)的例外点。

## 两个随质量单调的量

在共同族中，$t$ 增大时 $f_t(r)$ 逐个 $r$ 不减。因此以下两量也不减，
$$
 \begin{aligned}
  w_t&=\lim_{r\downarrow0}f_t(r)=\rho_t(\{0\})\in[0,1],\\
  \chi_t&=c_e^2\lim_{r\downarrow0}\frac{f_t(r)}{r}
           =c_e^2\int M^{-2}\,d\rho_t(M)\in(0,\infty] .
 \end{aligned}                                                     \tag{4}
$$
第二式在零原子处按 $+\infty$ 计。$\chi_t$ 是单位磁通的系数。设 $D^Y_{ii}$ 为 $Y$ 的分离二点，沿时间单位向量 $e_i$，则
$$
    2\pi R^3D^Y_{ii}(R e_i)
          =\int(1+RM)e^{-RM}\,d\rho_t(M)\ \downarrow\ w_t .
\tag{5}
$$
这给无接触的零原子判据。由[物质流公式](../diagonal/matter.md#物质流谱与接触项)，整数物质流的低动量二次系数为 $(1-w_t)/e^2$。$w_t>0$ 恰给物质流在该量上的严格亏损。没有把 $\chi_t=\infty$ 与 $w_t>0$ 等同，也未排除 $\chi_t<\infty$ 而无单流隙。

记 $h_L(x)=h(x/L)$。应用 (1) 及支配收敛，任意 $h\in L^2$ 满足
$$
     \mathbb E\!\left[(L^{-3/2}Y(h_L))^2\right]
                    \ \longrightarrow\ w_t\|P_T h\|_2^2 .
\tag{6}
$$
若 $w_t=0$，则左侧的变量连同全部矩都趋零。若 $w_t>0$，[全阶分类](maxwell.md)给任意聚点的具体形式。当 $\chi_t<\infty$ 时，改用 $L^{-1/2}J(h_L)$，对 $\operatorname{curl}h\in L^2$ 的测试二阶矩趋于 $\chi_t\|\operatorname{curl}h\|_2^2$。此最后一步由 $c_e^2 f_t(r)\le\chi_t r$ 和逐点收敛即可，若要求全阶长波收敛则另见[有隙区的结论](infrared.md)。

## 与临界流的二阶比较

若单位流 $L^{-1}J(h_L)$ 在 $L\to\infty$ 有有限非零的二阶标度极限，则 $w_t=0$ 且 $\chi_t=\infty$。更精确地，若目标乘子为 $C|p|\Pi_T(p)$、$C>0$，全部长度上的二阶收敛等价于
$$
     f_t(r)\sim (C/c_e^2)\sqrt r\quad(r\downarrow0),\qquad
     \rho_t([0,M])\sim\frac{2C}{\pi c_e^2}M\quad(M\downarrow0).
\tag{7}
$$
这里要求对所有实 Schwartz 窗的协方差收敛。式中两个渐近也彼此等价。

**证明。** 重标乘子为 $c_e^2 L f_t(|p|^2/L^2)\Pi_T(p)$。若协方差收敛，在半径略小于一和略大于一的两个开环带分别取横向窗，归一化为单位 $L^2$ 范数。用 $f_t$ 的单调性夹住 $L f_t(1/L^2)$，再令环带收缩，得到第一式。反向由 $f_t(r)\le C'\sqrt r$ 全局成立作支配收敛。

若第一式成立，令 $d\sigma_L$ 为 $L\,d\rho_t$ 经 $M\mapsto LM$ 的推前。则 $\sigma_L([0,R])\le 2 L f_t(R^2/L^2)\le C'R$，故可取局部弱收敛子列，积分核 $(s^2+M^2)^{-1}$ 的尾按二进分段至多 $C''/R$。极限测度 $\sigma$ 因而满足
$$
         \int\frac{d\sigma(M)}{s^2+M^2}=\frac{C}{c_e^2s},
                        \qquad s>0 .
$$
同样在 $s^2=1$ 取全部导数，$(1+M^2)^{-1}d\sigma$ 为有限测度，故解唯一。它是 $(2C/(\pi c_e^2))\,dM$，于是 $\sigma_L([0,1])$ 的全极限给 (7) 的第二式。反过来，第二式也给 $\sigma_L([0,R])\le C'R$ 及局部弱收敛到该定值密度，故第一式成立。

在[有隙窗口](../diagonal/crossover.md#结论)有 $w_t=0,\ \chi_t<\infty$。若沿同一个全旋转质量族存在 $w_t>0$ 的值，按 (4) 一切有限非零的临界二阶匹配都只能在 $\chi_t$ 已经发散而 $w_t$ 仍为零的范围内。[任意长波估计的推论](../current/coulomb.md)进一步给出了固定有限质量的一条半轴上有正零原子。尚未证明 (7) 中指定的临界谱密度会出现。
