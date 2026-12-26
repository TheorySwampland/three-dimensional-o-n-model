# 轴上的 Poisson 方程与自旋二的一侧导数

**条件定理，待复核。** 同[旋度势的有限自旋角积分](legendre.md)的条件，特别在 $B=0$ 分支，记 $Q=2q/\pi,\ q=2\Delta\in(1,3/2)$。下面把尚未控制绝对收敛的端点缩到自旋二的一份极限。证明还给每个自旋的端点等式。

## 满足的方程

用[显式式 (1)](legendre.md#显式解)的 $d,j,D,J,A_{dj},N_{dj},L_d$ 及坐标 $a,c$。置
$$
 \begin{gathered}
  S=a^2-1,\qquad T_0=1-c^2,\qquad D_0=a^2-c^2,\qquad
   w_{dj}=A_{dj}/N_{dj},\\
   K_d=S^2 L_d'',\qquad
   F_j(a)=\sum_d w_{dj}K_d(a),\qquad
   F(a,c)=\sum_{j=2,4,\ldots} F_j(a)P_j''(c).
 \end{gathered}
$$
$P_j$ 始终为 Legendre 多项式，$P$ 为[真实旋度势](../pairball/period.md)。$F$ 是新的标量函数。则 $F_j$ 及其一阶导数均有有限的右端值，且
$$
 \boxed{\quad
    F_j'(1+)+\frac{j(j-3)}2 F_j(1)
           =\frac{2Q}{3}\mathbf1_{\{j=2\}}
                       +2(2j+1)\sum_{\substack{l>j\\ l\ {\rm even}}}F_l(1).
            \quad}                                                  \tag{1}
$$
其中
$$
     F_j(1)=4\sum_d w_{dj} C_d,\qquad
     C_d=\frac{2^{d-2}}{\mathrm{Beta}(1/2,d-1)},\qquad
     \sum_{j,d}|w_{dj}| C_d<\infty .
$$
在 $j=2$ 时，
$$
        \boxed{\quad
         F_2'(1+)=\frac{2Q}{3}+ F_2(1)+10\sum_{l\ge4}F_l(1).
         \quad}                                                     \tag{2}
$$
末和仍只按偶数。与[两份自旋的端点](legendre.md#消去全部大自旋)相比，(2) 右侧所有谱和已经绝对收敛，左侧只需先在 $a>1$ 求和、再送至端点的一份非绝对极限。

先在 $a>1$ 计算。由 $L_d$ 的方程，
$$
   K_d=S((D+2)L_d-2aL_d'),\quad
   K_d'=D S L_d',\quad
       (S\partial_a^2-2a\partial_a)K_d=D K_d .
$$
同时 $(-T_0\partial_c^2+6c\partial_c+6)P_j''=J P_j''$。在显式式中用
$(J-2)cP_j'=4c^2P_j''-cT_0P_j'''$，整理出
$$
 \begin{aligned}
  \frac{4D_0^3}{T_0^2}P
     &=-D_0\big(SF_{aa}-2a F_a+T_0 F_{cc}-6cF_c-6F\big)\\
     &\quad +4aS F_a-4cT_0 F_c+(8c^2-12a^2+4)F .
 \end{aligned}                                                       \tag{3}
$$
等价地取 $W=F/(D_0 S^2)$，$x=ac,\ r=\sqrt{S T_0}$，则
$$
                -4P=r^4(\partial_x^2+\partial_r^2+5r^{-1}\partial_r)W.
                                                                    \tag{4}
$$
这是七维、绕一条轴对称的 Poisson 方程，因椭圆坐标下该 Laplace 算子为
$D_0^{-1}(S\partial_a^2+6a\partial_a+T_0\partial_c^2-6c\partial_c)$。全部计算只在 $r>0$ 及 $a>1$ 中使用，不把 $W$ 当作已在轴上无源的全局势。

## 到轴的两个估计

令 $a=\cosh R,\ 0<R\le1$。有
$$
          |K_d(a)|+d^{-2}|K_d'(a)|\le C C_d e^{-c_0 d R},
                    \qquad K_d(1+)=4C_d.                           \tag{5}
$$
极限由[固定家族的端点](legendre.md#固定家族的端点)和上面的 $K_d$ 公式得到。为证界，在 $L_d$ 的积分中用
$$
        H(u)=\frac{1-u^2}{2(a-u)}\le e^{-R},\qquad
                        1-H(u)\ge\frac{a-1}{a-u}.
$$
对 $i=1,2$，$S^i L_d^{(i)}$ 的绝对值至多为
$$
      C C_d e^{-c_0dR} d^i
        \int_{-1}^1\frac{(a-1)^i}{(a-u)^{i+1}}\,
                     e^{-c_0 d(a-1)/(a-u)}\,du
         \le C' C_d e^{-c_0dR}.
$$
第二步取变量 $d(a-1)/(a-u)$。以 $K_d'=D S L_d'$ 即得 (5)。

令 $\mathcal R_j=(\sum_d|r_{d,j}|^2)^{1/2}$，使用[物理螺旋度与单位窗 (3)](../pairball/polar.md#结论)，其平方和有限。在单位窗 $|d-E|\le1$ 内，记 $L=1+E-j$，得到
$$
       \sum_{|d-E|\le1} C_d |w_{dj}|
         \lesssim j^{-3/2} E^{\Delta-5/2} L^{\Delta-1}
                  \left(\sum_{|d-E|\le1}|r_{d,j}|^2\right)^{1/2}.
$$
因为 $|N_{dj}|\asymp E^3 L$，$C_d\asymp 2^d\sqrt d$。对 $E$ 作 Cauchy，得
$$
 \begin{aligned}
       \sum_d C_d|w_{dj}| &\lesssim \mathcal R_j\, j^{q-9/2},\\
          |F_j'(a)| &\lesssim \mathcal R_j\, j^{-3/2} R^{1-q}.
 \end{aligned}                                                       \tag{6}
$$
第一行用 $\sum_{E\ge j} E^{q-5}L^{q-2}\lesssim j^{2q-6}$。第二行用 (5) 及
$\sum_{E\ge j} E^{q-1} L^{q-2}e^{-c_0 E R}\lesssim R^{2-2q}$。后一式可按 $E\le2j$ 及 $E>2j$ 切开，前者用 $q-2>-1$，后者用 $2q-3>-1$。

按 $L^2([-1,1],T_0^2 dc)$ 范数，$P_j''$ 相互正交且范数平方为 $2J(J-2)/(2j+1)$，由两次分部积分或球谐范数公式得到。于是 $F(a,\cdot)$ 在该空间收敛到 $F(1,\cdot)$，$\|F_a\|\lesssim R^{1-q}$。同一结论还给 (1) 右侧所需的绝对收敛。这里 $q<3/2$ 足以使第一行的角尾远小于所需上界。

## 一侧导数的存在

令 $\mathcal A=S\partial_a^2-2a\partial_a$，把 (3) 除以 $D_0$ 后解出 $\mathcal A F$。对每个多项式 $f(c)$，以 $T_0^2 f$ 积分后有极限。逐项说明如下。

* 第一项 $-4D_0^2P/T_0^2$ 的积分趋于 $-4Q\int f T_0^2$。在角端附近，按[两端的一致支配](legendre.md#消去全部大自旋)，$|P|\lesssim 1/(a-|c|)$，故本次少一份 $D_0$ 仍足够。
* 对 $4a S F_a/D_0$，测试 $fS/D_0$ 的加权二阶范数是 $O(S)$，与 (6) 相乘趋零。
* 纯角二阶部分可用正交基的自伴公式移给多项式。对 $c T_0 F_c/D_0$，将一阶导数移给 $cT_0^3 f/D_0$。所得导数为 $O_f(T_0)$，故除以一次 $T_0$ 后在通常二阶范数中收敛。对零次项同理，因为 $(8c^2-12a^2+4)/D_0$ 一致有界。

由此，按给定的测试含义，
$$
       \mathcal A F\longrightarrow
            -4Q-\partial_c(T_0\partial_c F(1,c))-2 F(1,c).          \tag{7}
$$
其中导数用分部积分解释，端点余项已由上面三项处理。取 $f=P_j''$，可知 $\mathcal A F_j$ 有限收敛。若 $(Sg''-2ag')\to b$，则 $g'\to-b/2$，因为
$$
      (g'/S)'=(Sg''-2ag')/S^2
$$
从固定内点积回去，$S\int_a^{a_0}S(v)^{-2}dv\to1/2$。所以 (7) 给出
$$
             F_a(1+,c)=2Q+F(1,c)
                             +\tfrac12\partial_c(T_0\partial_c F(1,c))
                                                                    \tag{8}
$$
在全部固定角基系数上的意义。未断言左侧按角变量一致有界。

## 三角形式

有恒等式
$$
  c P_l'''=(l-2)P_l''
            +\sum_{j=2,4,\ldots,l-2}(2j+1)P_j'' .
$$
在生成函数 $\sum_{l\ge2}P_l''(c)t^{l-2}=3(1-2ct+t^2)^{-5/2}$ 上分别微分 $c,t$ 并乘 $1-t^2$ 即可检验。因此
$$
     \left(1+\tfrac12\partial_c T_0\partial_c\right) P_l''
       =-\tfrac12 l(l-3)P_l''
                +2\sum_{j=2,4,\ldots,l-2}(2j+1)P_j'' .
$$
先对角多项式截断应用此式，固定测试后按上节的分部积分和 (6) 去掉截断。$P_2''=3$，故 (8) 恰为 (1)。

在共形的单项 $d=3,j=2,A_{3,2}=Q$ 上作归一检查，$F_2(1)=-2Q/3,\ F_2'(1)=0$，与 (2) 相符。$B=0$ 时 (2) 的左端只能来自 $d>3$。在该支，(6) 的直接绝对估计还给 $R^{1-q}$，(1) 取回的是这些**有号值**的全部端点，尚未证明它们还须满足使 (2) 不可能的额外等式。
