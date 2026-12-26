# 一次点值的盒表面与余下的面角

**条件定理，研究推导待复核。** 取[整个三维外域](outside.md)的 W、U 和 $G_{x,R}$，令 $b=8/7$。下文用 $Q_R=Q_R(x)$ 表三维最大范数开盒，$Q_R^\parallel$ 表平面内同样的方形。记内、外磁记录为 $\mathcal I_R,\mathcal Y_R$，分别在 $Q_R$ 和 $\overline Q_R^c$ 中读取。$\mathcal C_R$ 表 $\partial Q_R$ 上的真磁场芽，$\mathcal O_R=\mathcal O_{x,R}$ 表零面孔外四份记录。各事件域均按实际律完备。$P_{\mathcal D}$ 是条件期望。

## 盒表面以外只须读取平面的部分

有
$$
           \boxed{\quad G_{x,R}\in L^b(\mathcal C_R\vee\mathcal O_R).
               \quad}                                                \tag{1}
$$
事实上对零面上**每个** $V\in L^b(X)$，$P_{\mathcal Y_R}V$ 均属于右侧。这里的 $\mathcal O_R$ 无须含盒沿上的任何额外读数。

为证此事，先令 $\mathcal A_R$ 由所有紧含于 $Q_R^\parallel$ 的闭坐标小矩形上的芽生成。则
$$
                         X=\mathcal A_R\vee\mathcal O_R .            \tag{2}
$$
说明盒沿细缝的去除。平移取 $x=0$。对 $0<w<R/2$ 在原格整面上只读
$$
                    E_w=Q_{R-w}^\parallel\ \cup\,
                                (\overline Q_{R+w}^\parallel)^c .
$$
取正半空间有正时间余量的光滑体窗磁多项式 $F$，$f=P_X F$。在任一格距列和自由超滤上的[整面等距表示](../fixed/sheet.md#整面与局部记录)为 $jf=[E(F_n\mid\Pi)]$。由[面积稀疏的漏读 (1)](../separated/aperture.md#整面预测)，
$$
                    \|jf-Q_{E_w} jf\|_2\longrightarrow0
                                \quad(w\downarrow0),                \tag{3}
$$
其中 $Q_{E_w}$ 为面角投影。确实所漏窄边在任一单位方片内的格点数除以格距倒数的平方为 $O_R(w+1/n)$，$n$ 是格距的倒数。先固定 $w$ 送格距。归一磁单位与该文一致到固定倍数。一般多项式由固定次数的极化给出，整面预测的强逼近由高矩截断。

按[多边形角投影 (1)](../fixed/footprint.md#一份坐标无关的事件域)，沿一列 $w\downarrow0$，$Q_{E_w}jf$ 等于 $j P_{\mathcal J(E_w)}f$。该事件域包含于 $\mathcal A_R\vee\mathcal O_R$。事实上在 $E_w$ 的任一紧内区域中，取片径小于 $w/4$，内片可包入 $Q_R^\parallel$ 的闭矩形，外片在孔外四个开半面之一。由 (3) 有 $f$ 在 (2) 右侧可读。这样的单侧制备在整面二阶稠密，因整面芽包含在上侧记录中，磁多项式由指数矩稠密。反向包含显然。此处没有将有公共边的两块芽的并直接换成整块上的芽。

现在 $\mathcal A_R\subset\mathcal I_R$ 且 $\mathcal O_R\subset\mathcal Y_R$。对两域内各一枚有界变量 $A,B$，由[真盒的条件独立 (1)](../aperture/germ.md)
$$
                     P_{\mathcal Y_R}(AB)=B P_{\mathcal C_R} A .
$$
以有限乘积和逼近任一 $V\in L^b(X)$ 并用投影收缩即可。取 $V=\Lambda_{x,r}$，按[外域极限 (2)](outside.md#取对偶和缩小孔径)让 $r\downarrow0$，给出 (1)。

## 一次消去的等价检验

固定一种颜色、一个中心与一个半径。在以下各项中，用 $F$ 表 $\mathcal Y_R$ 上任意有界测试。下列条件等价。

* 对所有 $F$ 有 $\Gamma_x(F)=0$。
* $G_{x,R}$ 在 $\mathcal C_R$ 上可读。
* $G_{x,R}$ 可由 $\mathcal I_R$ 的 $L^b$ 变量投到 $\mathcal Y_R$ 后得到。
* 对任意有界 $B\in\mathcal C_R$、$A\in\mathcal O_R$，
  $$
              \boxed{\quad
                  \Gamma_x\big(B(A-P_{\mathcal C_R}A)\big)=0 .
                      \quad}                                        \tag{4}
  $$

首项给其余各项。盒表面的芽恰为 $\mathcal I_R\cap\mathcal Y_R$，给定它后内外独立，故第二项与第三项等价。由 (1)，(4) 等价于
$$
                    G_{x,R}=P_{\mathcal C_R}G_{x,R},
$$
只需将右边移到左边再配以 $BA$。以下给出从第二项到首项的推论。

按相似协变取 $x=0,R=1$，记 $Z=G_{0,1}$，$D_s$ 为场的归一伸缩，将读取位置乘 $s$。若 $Z$ 在 $\mathcal C_1$ 上可读，则为 $\mathcal I_1$ 中的奇变量。对 $F$ 支在半径 $1000$ 球外且具有所有固定矩，[外域相容 (3)](outside.md#结论)给
$$
             E[ZF]=s^{-\Delta} E[(D_s Z)F],
                                      \qquad 0<s<1.                \tag{5}
$$
对 $s=256^{-n}$，由[奇磁首项 (2)](../separated/spectrum.md#直接插值行列式)得
$$
         \lim_{n\to\infty}s^{-\Delta} E[(D_s Z)F]
                        =\sum_{j=1}^2 c_j(Z)\ell_j(F) .             \tag{6}
$$
内盒可先经固定倍率压入单位球，外端仍在所需球外，固定倍率计入系数。这里 $\ell_j(F)$ 是伸缩首项的外端泛函，对磁词为 $E[\Phi^j(0)F]$。它与单差的一次系数 $\ell$ 是两种记号。

核对 (6) 允许的低阶矩。取 $1<p_0<b$，将 $Z$ 截在 $s^{-B}$ 并保持奇性，截断误差在 $L^{p_0}$ 中至多 $C_Z s^{B(b/p_0-1)}$，可令幂严格大于 $\Delta$。余下内端四阶范数至多 $s^{-B}$。用[全谱展开 (1)](../separated/spectrum.md#直接插值行列式)截到余项指数大于 $B+\Delta$，所以除以 $s^\Delta$ 后误差消失。对每个保留系数用[弱矩连续性 (1)](../hodge/band.md#两端都用弱矩)，所有次项系数一致有界，乘真实的严格模隙和有限对数幂后趋零，首项系数趋于 $Z$ 的相应系数。这证明 (6)。

在 (5) 取两色各一枚非负光滑零面远窗。由[孔外磁迹正交 (3)](puncture.md#结论)，左边均为零。两枚窗分别只在一色有严格正的外端系数，故 $c_1(Z)=c_2(Z)=0$。面窗的首项系数也可先用体窗磨平，按磁矩和所引系数连续性撤去。于是 $\Gamma_0$ 在半径 $1000$ 以外全为零。由伸缩协变，任一正距外域上的 $\Gamma_0$ 都为零，得到首项。

由此只须对每色在一个半径证明 (4)，即可消去所有[正距热端间的混合单差](crossing.md#结论)的一次系数。反过来，若在某次测试上有非零 $\Gamma$，则下列距离为严格正的常数乘该尺度的点值费用，
$$
              \|G_{x,R}-P_{\mathcal C_R}G_{x,R}\|_b
                                   =c_b R^{-\Delta},\qquad c_b>0 .
$$
在 (4) 中，$A$ 可限制为有限枚位于各自一个孔外开半面的紧片芽读数之积，每个片径可任意预定地小。由[任意小片的生成](outside.md#原格面角投影)及有限乘积和的有界逼近即可。仍然需要和 $B$ 一起检验，不只检验无条件均值。
