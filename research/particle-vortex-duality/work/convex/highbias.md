# 大正质量下恒源压强的首项修正

**研究定理，推导待复核。** 使用原 GG 的[物理恒磁源和固定密度压强](constant.md#结论)。$t$ 是物理质量平方增量，$H\in\mathbb R^3$ 乘单位磁通 $J=*F/(2\pi)$，$B$ 是相应平均密度，$c_e=e/(2\pi)$。每组实参数先取热力学极限及连续极限。令
$$
         \alpha=\frac{e^2}{\sqrt t},\qquad
                 \sigma_*(t)=c_e^2\left(1-\frac{\alpha}{24\pi}\right).
$$

## 结论

当 $t\to+\infty$，对所有 $0<|H|=o(t)$ 同时有
$$
    \boxed{\begin{aligned}
       G(t,H)&=\tfrac12 \sigma_*(t)|H|^2+o(\alpha |H|^2),\\
       B\in\partial_H G(t,H)&\quad\Longrightarrow\quad
                     B=\sigma_*(t)H+o(\alpha |H|).
    \end{aligned}}                                                  \tag{1}
$$
等价地，对 $0<|B|=o(t)$，
$$
    \boxed{\begin{aligned}
       A(t,B)&=\tfrac12 \sigma_*(t)^{-1}|B|^2+o(\alpha |B|^2),\\
       \nabla_B A(t,B)&=\sigma_*(t)^{-1} B+o(\alpha |B|).
    \end{aligned}}                                                  \tag{2}
$$
这里的统一次序是任意趋大的 $t$ 和任意满足所列比值趋零的向量列。可含全部固定源与趋零源，零点为精确等式。没有为 $|H|$ 与 $t$ 同阶的一般强场规定此二次首项。

## 小开盒上界

置 $r=1/\sqrt t$。本节临时用 $A_0$ 指[开盒有向面积 (1)](openarea.md#结论)中的边长因子，使用该处的 $D,D',n=H/|H|,X,\eta$。在固定 $r,A_0,\eta$ 的原格环面把 $D$ 反复铺开，相邻立方隔开一个站点。取合适公倍数，或舍去最外一层未满的铺分。$D$ 中的标量只保留在 $D'$。对每个保留盒，在其所有面放置恒源
$$
         v_p=c_e|H|\,\epsilon^{3/2}(*^{-1}n)_p ,
$$
这里按物理面方向取号。原满环面上 $(v,\mathfrak f)$ 为实际恒源 $R H\cdot K$，$R$ 为物理周期，$K$ 为整数谐和周期表。只在各 $D$ 内留面时，所漏格面比例在先送体积、再送格距下趋零，对每物理体积的对数矩误差是 $o_N(1)|H|^2$。确实任一格上对数磁矩非负、凸且至多为二阶范数平方的一半，故其在半径 $b$ 的源球上的 Lipschitz 常数至多 $C b$。只需用两表二阶差乘以 $C |H|\sqrt{R^3}$。这里只在盒间缝隙删面，不删 $D\setminus D'$ 的面。

按[松开两种变量 (2)](../guard/open.md#开盒)，上述磁源在原周期上的矩母函数不超过各开盒真空的乘积。标量额外删到 $D'$ 由同一个质量序给出。先按 $D'$ 外压低标量，再取各 $D$ 外的 Maxwell 精度到零，故各开盒确为独立。

在单个开盒用未截尾联络 $b(x)=n\times x/(2r^2)$，角位移系数取
$$
                        \xi=e c_e |H|r^2 .
$$
每根键位移为 $\xi$ 乘 $b$ 的线积分。Stokes 公式给实际面位移除以 $g_N=e\sqrt\epsilon$ 正是 $v$。于是
$$
             E_1 e^{(v,\mathfrak f)}
                   = e^{\|v\|^2/2}\,E_1\cos(\xi X).
                                                                    \tag{3}
$$
这是[整数物质流的配方](../diagonal/matter.md#有限格与极限)。在开盒也可直接平移全部键角，跨主支时平移整数余边界，完整三胞的闭性保持。右端的物质流仅在 $D'$ 内有键，故可在该步之后改用面积结论中的截尾 $\beta_{A_0}$。这一次序使切口的回返磁场既不进入确定 Maxwell 代价，又允许在面积比较中使用盒内部的角位移。

把 (3) 放回整张铺分，使用 $\log x\le x-1$ 和 $\cos u\le1-u^2/2+u^4/24$。令 $\Delta=c_e^2|H|^2/2-G(t,H)$，则
$$
       \frac{2\Delta}{\alpha c_e^2 |H|^2}
             \ge A_0^{-3}\liminf_{N\to\infty}
                       \left[E_1 X^2-\frac{\xi^2}{12}E_1 X^4\right].
                                                                    \tag{4}
$$
确实每盒体积趋于 $(A_0r)^3$，$\xi^2/(A_0 r)^3=\alpha c_e^2 |H|^2/A_0^3$，每体积的确定项趋于 $c_e^2|H|^2/2$。

沿 (1) 所述参数列，$\xi\to0$。固定 $A_0$ 时由[开盒面积的四阶矩 (2)](openarea.md#结论)，(4) 右边最后一项趋零。再送 $A_0\to\infty$，同页 (1) 给左侧下极限至少为 $(1-2\eta)^3/(24\pi)$。任取 $\eta\downarrow0$ 即得 $G$ 的所需上界。

## 反向和梯度

按[零点最佳强凸性 (1)–(2)](../guard/equality.md#结论)，
$$
           G(t,H)=\tfrac12\sigma(t)|H|^2+R_t(H),
           \qquad \sigma(t)=c_e^2w_{t+},
$$
其中 $R_t$ 非负且凸。由[正质量留数 (1)](residue.md#结论)，$\sigma(t)=\sigma_*(t)+o(\alpha)$。因此 $G$ 也有所需下界，且 $R_t(H)=o(\alpha|H|^2)$。取任意单位向量 $n'$，在 $H\pm|H| n'$ 两处估计剩余凸函数，便得 $\partial R_t(H)$ 的每个元素模均为 $o(\alpha|H|)$。这也处理了小偏置处可能的不可微性。

若 $B\in\partial_H G(t,H)$，强凸性给 $|H|\le |B|/\sigma(t)$。大正质量时 $\sigma(t)$ 有固定正下界，故对偶压强 $A$ 有唯一梯度。代入 (1) 第二行即得 (2) 第二行，再由 $A=H\cdot B-G$ 得第一行。
