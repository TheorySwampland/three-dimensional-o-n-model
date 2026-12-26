# 正荷长波在真实二次场上的有限窗下界

研究推导，待复核。沿[混合二次场](rotation.md)和[正荷扇区的长波谱](../../../ising-to-o-n/work/continuity/charge-wave.md)。三维最近邻零场，$N\ge3$，正方偶周期截面面积 $D=L^2$，$\beta$ 在固定正紧区间，任意整数 $q\ge1$。记
$$
       x=q/D,\qquad d=\langle X_i^2-U_i^2\rangle_q,\qquad
       g=1-e^{-(E_{q+2}-E_q)} .
$$
令 $G^-,K^-$ 为[先降荷的两个核](rotation.md)，$G^+,K^+$ 将两端的 $\bar z$ 都换成 $z$。写 $K^\pm(f,n)$ 为关于实层窗 $f$ 的二次型，$\mathcal E(f)=\sum_{i\sim j}(f_i-f_j)^2$ 只计横边。以下直接在自旋层上试验，未把纵边中间的向量当作自旋首态。

## 结论

对任意 $H\ge1$ 整数和实窗 $\eta,f$，
$$
 \boxed{\quad
    \frac1H\sum_{n=0}^{H-1}\big[K^-(f,n)+K^+(f,n)\big]
       \ge \frac{c\,d^2 (\sum_i f_i\eta_i)^2}
                    {x\|\eta\|^2+\beta(H+1/g)\mathcal E(\eta)} .
    \quad}                                                         \tag{1}
$$
分母为零时右侧取零。特别任一横动量 $p$，$\omega(p)=4\sum_{i=1}^2\sin^2(p_i/2)$，有
$$
      \widehat K^-(p,0)\ge
          \frac{c\, d^2}{x+\beta\omega(p)/g} .
$$
这里 Fourier 乘子用归一化平面波取二次型，$K^-(0)=K^+(0)$ 指相同时间。又对 $1\le R\le L/4$，
$$
 \boxed{\quad
    \frac{d^2}{x+\beta(H+1/g)/R^2}
      \le \frac{C}{H}\sum_{n=0}^{H-1}
        \sum_{|y|_\infty\le 2R}
                 \left[G^-_{0y}(n)^2+G^+_{0y}(n)^2\right] .
    \quad}                                                         \tag{2}
$$
取 $H=\lceil1/g\rceil$ 时，时间段内的降荷增长因子一致有界，只需 $u_q=(E_{q+1}-E_{q-1})/2$ 有界。事实上 $g\ge1-e^{-2u_q}$，且 $E_q-E_{q-1}\le u_q$。若横宽允许取 $R\asymp1/\sqrt{xg}\gg1$，(2) 只测这个宽度的窗口就能从下控制 $d^2/x$。相比只留[零动量 (3)](rotation.md#结论)，这里不要求窗口覆盖完整截面。

## 在自旋层作局部转动

取[升降转动](rotation.md#共同旋转的一份投影)在每点的微分，各乘 $\eta_i$ 后相加，记为 $L_\pm(\eta)$，置 $v_\pm=L_\pm(\eta)\psi_q$。写 $P=T/\lambda_q$。两向量分别在 $U$ 反号奇的 $q\pm1$ 荷空间，$P$ 在其上分别至多为 $1-g,1$。这用[奇扇区的首值](../../../ising-to-o-n/work/continuity/charge-face.md#奇扇区的首值)。有
$$
 \begin{aligned}
       \|v_-\|^2-\|v_+\|^2&=2x\|\eta\|^2,\\
       \sum_\pm\langle v_\pm,(1-P)v_\pm\rangle
                &\le 2\beta\mathcal E(\eta).
 \end{aligned}                                                      \tag{3}
$$
第一式仍用[两个和式 (2)](../../../ising-to-o-n/work/continuity/charge-wave.md#二两个精确的和式)的逐点交换子与水平平移。第二式说明从纵边中点版换到自旋层时新项的符号。写 $T=e^{W/2}C e^{W/2}$，$W$ 为横边作用。对组成 $L_\pm(\eta)$ 的任一实转动微分 $B$，有 $[B,C]=0$。故
$$
  2\langle B\psi_q,(1-P)B\psi_q\rangle
        =-\langle B^2 W\rangle_q
         -\tfrac12\langle(BW)^2\rangle_q
         -\tfrac12\langle (BW)\psi_q,P(BW)\psi_q\rangle.
$$
这来自 $-\langle\psi_q,[B,[B,P]]\psi_q\rangle$，后两项皆非正，因为原转移非负。把 $XU,YU$ 两个微分相加，首项在边 $ij$ 给
$\beta(\eta_i-\eta_j)^2\langle X_iX_j+Y_iY_j+2U_iU_j\rangle_q$，得到 (3)。

## 两个方向的投影一起保留

写 $b_-=\sum_i f_i U_i\bar z_i\psi_q,\ b_+=\sum_i f_i U_i z_i\psi_q$。用 $L_+(\eta)$ 分部，局部转动时升荷向量不再消失，得到
$$
   2d\,\sum_i f_i\eta_i
           =-\langle v_-,b_-\rangle-\langle b_+,v_+\rangle .
$$
在两个奇扇区取 $A=I+H(1-P)$。由 (3)，$\|v_+\|^2\le 2\beta\mathcal E(\eta)/g$，故
$$
       \sum_\pm\langle v_\pm,A v_\pm\rangle
          \le 2x\|\eta\|^2+ 4\beta(H+1/g)\mathcal E(\eta).
$$
在分部式两项上一起用 Cauchy，再用 $0\le p\le1$ 时
$H^{-1}\sum_{n=0}^{H-1}p^n\ge 1/(1+H(1-p))$，即得 (1)。取 $H=1$、$f=\eta$ 为平面波的实部或虚部，即得同层结论。最后令 $f=\eta=(1-|y|_\infty/R)_+$，平方和为 $R^2$ 阶，$\mathcal E(\eta)\le C$。对两个方向都用[改一条路的颜色 (2)](rotation.md#只改一条路的颜色)，按点对位移分组得到 (2)。这里只对非负窗作四腿的逐点上估，未用有符号 Fourier 窗上的四腿矩阵序。
