# 同向场下双盖、反射缝与全柱谱隙

**研究推导，待复核。** 在[单分量反射和双盖](../../../ising-to-o-n/work/embedding/association/reflection.md#与双盖热迹的定量比较)中保留任意非负纵场。这里 $X=\cos\theta,\ Y=\sin\theta$，反射为 $C:(X,Y)\mapsto(X,-Y)$。先取有限铁磁 XY 图，逐点场为 $h_i X_i$，$h_i\ge0$，任取一组缝边。记
$$
      R(h)=Z_C(h)/Z(h),\qquad
      A(h)=Z_{\rm cov}(h)/Z(h)^2 .
$$
$Z_C$ 在每条缝边的一端作 $C$。双盖有两张相同的图，沿缝换张，两张的同名点加同一实场。则
$$
 \boxed{\quad R(h)^2\le A(h)\le R(h)\le1,\qquad
                  h\le h'\ \Longrightarrow\ R(h)\le R(h').\quad}    \tag{1}
$$
不需要三维、临界点、非零磁极限或柱曲率界。同向严格正齐次场的完整第二能级已由[一单位增荷子式](../../../ising-to-o-n/work/large-charge/visible.md)识别，那里还允许实化学势。本页用反射缝再证零化学势的情形，得到逐个时间的奇偶迹及重数比较。

## 给横色簇加条件

给定全体 $X$，$Y$ 符号为零场铁磁 Ising。取它的 FK 表，令 $\mathcal E$ 为每条横色开边闭路都过缝偶数次。沿用[缝边约束的计数](../../../ising-to-o-n/work/embedding/association/reflection.md#fk-表示)，任一有界的 $X$ 函数 $F$ 都有
$$
       R(h) E_{C,h} F(X)=E_h[\mathbf1_{\mathcal E}F(X)] .             \tag{2}
$$
事实上给出开边表，反射后沿缝开边的号约束变成反号，约束可解恰为 $\mathcal E$，此时赋号数不变。横色每点振幅降为零也可按极限处理。

条件在 $r_i=|Y_i|$ 时，横色表与纵色符号独立，$\mathcal E$ 的条件概率随 $r$ 各项递减。增大非负纵场，纵色 Ising 配分的增量比沿每个 $|X_i|$ 不降，由 Griffiths 比较。于是该比值也沿 $r$ 递减。未改场的振幅律满足[格条件](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#路径对平方泡图的影响)，两个递减量正关联。用 (2) 取 $F=1$ 得 $R$ 的单调性。

## 同一份场在两张图上

换角为 $\alpha+\delta,\alpha-\delta$，底测度仍可用独立 Haar。两张普通边合并后为 $2J_{ij}\cos(\alpha_i-\alpha_j)\cos(\delta_i-\delta_j)$，两张场合并为 $2h_i\cos\alpha_i\cos\delta_i$。换张缝只将对应的 $\delta$ 差改成和，两图都取反射缝则将两种角的差都改成和。

按边及场的公共重数展开，给定这些重数 $m$，无缝的两套角有独立同分布的实色配对。场端腿全朝第一轴。经过反射缝的每一段，矩阵为 $\operatorname{diag}(1,-1)$。所以开路收缩始终为一，闭圈收缩在过缝偶次时为二，过缝奇次时为零。设 $f(m)$ 为其中一套角给定重数后所有闭圈均偶过缝的概率。用无缝两图下的重数概率求期望，
$$
                       A(h)=E f(m),\qquad R(h)^2=E f(m)^2 .
$$
由 $0\le f\le1$ 得 (1)。证明保留任一指定场重数，后面还会用此点。

## 任意有限截面的时间谱

取有限截面，最近邻时间键，耦合和非负场按层平移不变。时间长 $n\ge4$ 的周期图仅在一张时间缝作上述操作，记 $R_n(h),A_n(h)$。正自伴转移除以首值记作 $P_h$。只考虑通常的有限实耦合，首态严格正且单重，$P_h$ 与 $C$ 对易。令
$$
      B_n=\operatorname{Tr}P_h^n,\quad O_n=\operatorname{Tr}(P_h^n|_{\rm odd}),
      \qquad E_n=B_n-1-O_n .
$$
这里 $\rm odd$ 指整层同时作 $C$ 的奇空间，$E_n$ 已除去首态。则
$$
   R_n(h)=1-\frac{2 O_n}{B_n},\qquad
   A_n(h)=\frac{B_{2n}}{B_n^2},\qquad
   \frac12\log B_n\le-\log R_n(h)\le2\log B_n .                      \tag{3}
$$
前两式为迹公式，末式由 (1) 及 $1\le B_{2n}\le B_n$。于是逐个 $n$ 有
$$
       \operatorname{Tr}P_h^n\le R_n(0)^{-2}
                           \le (\operatorname{Tr}P_0^n)^4.            \tag{4}
$$
这给[任意场的归一热迹](ribbon.md#任意正场下的归一热迹)另一种证明。此处只需所用时间长度、同一截面的一份零场迹界。

写 $p$ 为 $P_h$ 在首态正交补上的范数。由 (1)
$$
       (1+E_n-O_n)^2\le B_{2n}\le 1+p^n(E_n+O_n).
$$
舍去左边展开后的平方项就有
$$
    \boxed{\quad E_n\le\frac{2+p^n}{2-p^n}\,O_n\le3 O_n,\qquad
         p=\|P_h|_{\rm odd}\| .\quad}                                \tag{5}
$$
取 $n$ 次根送 $n\to\infty$ 得后一式。若 $p>0$，再除以 $p^n$ 取极限，第一激发层的偶重数不大于奇重数。由[整层正弦识别奇谱](../thermal/gate.md#横向二点确实控制整个反号奇谱)，**全谱隙恰等于横向质量**。固定格距时 (5) 对任意截面纵场同时成立，正弦识别的符号展开只须各点场有限。增场令 $R_n$ 增大，故全谱隙也不降，这可直接由 (3)、(5) 取指数率。

令 $d=-L\log p$，$L$ 是一个任意正长度单位。为在一个时间长度上给出数值比较，取 $l=\lfloor n/2\rfloor\ge4$，$R_l(0)\ge b>0$。则
$$
       b^2 e^{-nd/L}\le 1-R_n(h)
             \le 2 b^{-2}e^{-(n-l)d/L},\qquad
       1-R_n(h)\le1-A_n(h)\le 2(1-R_n(h)).                            \tag{6}
$$
下界甚至可以在 $b^2$ 前乘二，因 $O_n\ge p^n$ 且 $B_n\le b^{-2}$。上界用 $O_n\le p^{n-l} B_l$。若完全没有较短时间的下界，仍有
$$
                e^{-nd/L}\le B_n-1
                     \le A_n(h)^{-1}-1\le R_n(h)^{-2}-1 .            \tag{7}
$$
因而一个时间长度上足够接近一的比值本身就给全谱隙下界。
