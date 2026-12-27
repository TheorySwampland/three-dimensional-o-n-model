# 将整条正实场轴放入一个复盘

**研究推导，待复核。** 接[一窗首根](first.md#结论)的零场有限铁磁球面图和记号。这里在实轴的任意远处使用同一族级数。若二点的两根探针由场窗逐点支配，先取得多项式级的系数增长，同时保留原窗的四阶亏损。无需三维或临界条件。

## 结论

固定有限 $N\ge2$。场为 $z X_f$，$f\ge0$，取 $G(f,f)=1$，
$$
       \langle e^{z X_f}\rangle=\prod_l(1+\gamma_l z^2/2),
       \qquad \lambda=\max_l\gamma_l,\qquad D=\sum_l\gamma_l^2 .
$$
令 $C(z),T(z)$ 是纵向协方差及一根空轴的二点。取
$$
       a>0,\qquad a\sqrt{\lambda}\le1,\qquad
              z=\frac{a w}{1-w^2},\qquad \xi=1-|w|>0 .
$$
在 $|w|<1$，这两张表全纯。任一张记作 $K(z)$，则有数值常数使
$$
  \boxed{\begin{aligned}
   |K(z)(g,g)|&\lesssim \xi^{-6}G(g,g) &&(g\ge0),\\
   |(K(z)-G)(g,h)|&\lesssim \xi^{-6} a^2 D
                           &&(|g|,|h|\le f).
  \end{aligned}}                                                   \tag{1}
$$
特别在第二行取第 $l$ 次 Taylor 系数，上界为 $C(1+l)^6 a^2D$。实参数段 $|z|\le La$ 在 $|w|\le 1-c/(1+L)$ 内给出，$L>0$ 任意。

## 两类逆矩阵

当 $|b|\le2$，$1-w^2+\mathrm i b w$ 的两根都在单位圆上，故模不小于 $\xi^2$。于是
$$
   |z|\le a/\xi,\quad
   |(1+\mathrm i z d)^{-1}|\le 2\xi^{-2},\quad
   |(1+z^2 d^2)^{-1}|\le 4\xi^{-4}
                      \qquad(d\in\mathbb R,\ |a d|\le2).           \tag{2}
$$
首根给出配分非零。在[实方差控制过渡块 (4)–(5)](first.md#只在纵向用真实方差)的纵向行列式里，主块的算子范数趋于 $\sqrt{\lambda/2}$，故充分靠后的逼近中可对所有本征值使用 (2)。由该处 (5)，探针的 Schur 补平方和开根至多为
$$
          \sqrt{G(g,g)}\big(1+C |z|\sqrt\lambda\,\xi^{-2}\big)
$$
按上极限计算。故得纵向的首行。

横纵差满足
$$
     |(T(z)-C(z))(g,g)|\le16 |z|^2\xi^{-8} B_f(g)
$$
由[两种荷源 (7)–(8)](first.md#虚场下改看两种荷)中 $J_g(z^2/2)$ 的谱表示。为保留 (1) 中的指数，注意到其中的两份分母还可用更强的
$$
        \left|\frac1{1+z^2d^2}\right|
             \le \frac{2}{\xi^2}.
$$
这由 $(1+\mathrm i z d)^{-1}$ 和 $(1-\mathrm i z d)^{-1}$ 的平均直接得到。因此
$$
            |(T(z)-C(z))(g,g)|\le 4 a^2\xi^{-6}B_f(g).             \tag{3}
$$
$B_f(g)\lesssim\lambda G(g,g)$ 对非负窗成立，而 $0\le g\le f$ 时 $B_f(g)\le B_f(f)=D$，用同对逐项非负。故只剩 (1) 第二行的纵向界。

## 受支配的探针

取 $0\le g\le f$，在[两方向的实稳定行列式](../largefield/gauss.md#两个正方向之间的矩阵)中使用 $g,f-g$。因两系数阵之和为单位阵，回到 $f,g$ 方向后有
$$
      \left\langle e^{-\mathrm i(x X_f+y X_g)}\right\rangle
        =\lim_n \frac{\det(H+x I+y P)}{\det H},\qquad
          H=H^\top,\quad 0\preceq P\preceq I .
$$
$H,P$ 随 $n$ 变化，$H$ 可逆，记 $B=H^{-1}$。由首根及四次对数系数，
$\|B\|\to\sqrt{\lambda/2}$，$\operatorname{tr} B^4\to D/2$。于是
$$
       C(z)(g,g)=\lim_n\operatorname{tr}(B_z P B_z P),
                         \qquad B_z=B(I+\mathrm i z B)^{-1}.
$$
把 $z,-z$ 两式平均，左侧不变。右边扣除常数项后，两个因子都取增量的项用
$$
       B_z-B=-\mathrm i z B^2(I+\mathrm i z B)^{-1}.
$$
只取一次增量的项用
$$
        (B_z+B_{-z})/2-B=-z^2 B^3(I+z^2 B^2)^{-1}.
$$
按 (2) 及迹的 Schatten Hölder，绝对值合计至多为
$C |z|^2\xi^{-4}\operatorname{tr} B^4$。令 $n\to\infty$ 即得二次界。拆正负、实虚再极化，允许 $|g|,|h|\le f$。取 $|w|=1-1/(l+2)$ 应用 Cauchy 即得系数估计。

下面再给相同背景中固定次数体窗的上界。任意复色列 $g_1,\ldots,g_j$ 满足 $|g_l|\le f$，用 $\kappa_z$ 表所读颜色的累积量。则
$$
       \boxed{\quad
         |\kappa_z(g_1,\ldots,g_j)|
                     \le j!\,C^j\,\xi^{-2j}
                         \lambda^{(j-2)/2}\qquad (j\ge2).
         \quad}                                                      \tag{4}
$$
事实上取第一轴为时间，$W=X_g+\mathrm i V_u$ 的实锥系数满足
$0\le g,\ |u|\le g,\ g+|u|\le C_0 f$，$V$ 表其它实轴。则 $W/C_0$ 与 $X_f-W/C_0$ 仍是两实锥方向，即以 $-\mathrm i$ 乘两读数后应用[实锥逼近](../../continuity/cone-source.md#实铁磁图)。由同一行列式，
$$
      |\kappa_z(W^{[j]})|
             \le C_0^j(j-1)!\limsup_n
                            \|B_z\|^{j-2}\|B_z\|_{\rm HS}^2 .
$$
用 (2) 和 $\|B\|_{\rm HS}^2\to1$ 即可。对各类颜色用[实极化](allroot.md#实极化)恢复一般测试，至多多付常数的 $j$ 次幂。固定支撑下本页各式在热力学极限保留。
