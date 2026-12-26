# 锐角端标下全部边的相位 Hessian

**研究推导，待复核。** 有限铁磁 XY 图，允许平行边和任意多个钉扎端点。每条边任选方向，$I$ 为无偏移时的整数净流，守恒只要求在内部点。写
$$
       Z(z)=\mathbb E e^{z\cdot I},\qquad
       H(z)=\nabla_z^2\log Z(z),\qquad V=H(0).
$$
若 $z=\mathrm i A$，则 $Z$ 是真实相位配分比，$H(\mathrm i A)$ 是其实相位负对数的 Hessian。设 $A$ 是角表 $a$ 的梯度，$d$ 为各钉扎端角的振幅，即最大值减最小值。内点的 $a$ 不影响 $A\cdot I$。特别可以只给外场边赋相位。

## 全方向比较

若 $0\le d\le\pi/2$，则
$$
             \boxed{\quad
             \cos(d) V\preceq H(\mathrm i A)\preceq V .
             \quad}                                                   \tag{1}
$$
两个矩阵比较都对**全部普通边和外场边的任意有号速度**同时成立。探测方向无需是梯度，与背景端角也无需同序。限制到各端角的 Hessian 还是非负权的图 Laplace 矩阵。单一直接端边给出 (1) 下界的等号。

对任意实流偏移 $t$，仍有
$$
   \boxed{\begin{aligned}
     \Re H(t+\mathrm i A)
         &\succeq \frac{1-\tan(d/2)}{1+\tan(d/2)} H(t)
                           &&(0\le d<\pi/2),\\
     e^{-d}H(t)&\preceq H(t+A)\preceq e^d H(t)
                           &&(d\ge0).
   \end{aligned}}                                                     \tag{2}
$$
后一行中 $A$ 是**实流偏移**，它加到 $t$ 上。与[稳定源表的比较](hessian.md)不同，(2) 允许探测任意内边流，不限于外场净源。

## 共轭双流

用[两套平衡方向](../../continuity/cumulant.md#共同无向图)。合并两份独立流，保留编号后的无向图 $M$。给定它，和与差方向独立同律，记其中一个方向的边净量为 $S$，$U_z(M)=\mathbb E[e^{z\cdot S}\mid M]$。则
$$
              |Z(t+\mathrm i A)|^2
                         =\mathbb E[U_t(M) U_{\mathrm i A}(M)].
                                                                        \tag{3}
$$
在 $S$ 上对各内点均匀配对入出箭头，外端不配对。给定无向配对后，各条闭迹和开迹的方向独立公平，因配对分母只依赖内点半度。在梯度 $A$ 上闭迹给零，每条开迹只读两端差。因此
$$
         U_{\mathrm i A}(M)=
            \mathbb E\left[\prod_{\gamma\text{ 开迹}}
              \cos(a_{\gamma^+}-a_{\gamma^-})\,\middle|\,M\right]
                         \ge0\qquad(d\le\pi/2).
$$
于是 (3) 作为 $t$ 的函数是正测度的矩母函数，空图项严格为正。对实表 $t$ 取对数 Hessian，得到
$$
                     2\Re H(t+\mathrm i A)\succeq0 .                 \tag{4}
$$
在 $t=0$ 时，给定 $M$ 的和方向均值为零，故 $2H(\mathrm i A)$ 是 $\mathbb E[SS^{\mathsf T}\mid M]$ 在上述新权下的平均。限制到端点净量并在和方向也配对，每条开迹贡献一个端点差平方，说明端角矩阵的断言。

## 条带

设 $d>0$，令 $A_*=A/d$，任给实边表 $b$，置
$$
                F(w)= b^{\mathsf T}H(t+wA_*)b .
$$
由 (3)、(4)，在 $|\Im w|<\pi/2$ 内 $F$ 全纯且实部非负。若 $F(0)=0$ 则恒为零。否则用[条带到圆盘](sector.md#复源扇形)的 Schwarz 引理，
$$
           \left|\frac{F(w)-F(0)}{F(w)+F(0)}\right|
                                            \le |\tanh(w/2)|.
$$
代入 $w=\mathrm i d$ 及 $w=d$ 即为 (2)。若 $t=0$，流整体对称使 $F$ 为偶函数，右端可平方。于是 $F(\mathrm i d)\ge\cos(d)F(0)$，端点用连续性。上界用[实角 Hessian 上界 (3)](../../continuity/cumulant.md#四阶张量)。当 $d=0$，$A\cdot I=0$，各式直接成立。

## 有号扰动与四阶量

在 (2) 第二行把 $A$ 换成 $sA$，取 $s=0$ 处导数并极化。对实表 $b,c$ 有
$$
 |\kappa_t(A\cdot I,b\cdot I,c\cdot I)|
        \le d\sqrt{(b^{\mathsf T}H(t)b)(c^{\mathsf T}H(t)c)} .
$$
在 (1) 中同样取二阶项，并用[整数流四阶正性](../../continuity/cumulant.md#四阶张量)，有
$$
 0\le\kappa_0(A\cdot I,A\cdot I,b\cdot I,b\cdot I)
                     \le d^2 b^{\mathsf T}Vb .
$$
还可在任意两个背景 $a_1,a_2$ 的全部凸组合均满足振幅上界 $d\le\pi/2$ 时，对沿线的角 Hessian 积分。若 $B$ 是两角表差的梯度，则负对数配分减去在 $a_1$ 的切线后，其余量在 $\tfrac12\cos(d) B^{\mathsf T}VB$ 与 $\tfrac12 B^{\mathsf T}VB$ 之间。这是在一个固定锐角弧内使用真实非对齐背景的相对二次比较。
