# 真二荷两端之间的净一对普通插入

**研究推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，假设非零磁场全格距极限，取[真二荷](harmonic.md)的 $g_r,b_r,q,D_2$ 和 $\kappa_r=b_r/g_r$。记
$$
 M_y(p,u)=C(2x+p-u-2y),\qquad
 Q_y(p,u)=C(x+p-u-y),\quad x=0.
$$
点名在 $C$ 内表示格点单位荷。用 $F(P,Q)=C(P-Q)$。下面的形状 $a,b$ 是连续位置，$0<|a|<c_0|b|$，$c_0>0$ 充分小。

## 结论

有连续非负函数 $L(a,b)$，同时旋转不变，齐次次数 $-q$，使
$$
 \boxed{\quad
    \lim_{\substack{r\to\infty\\R/r\to\infty}}
         \frac{M_{[R e]}([r a],[r b])}{b_R^2 g_r}
       = L(a,b)
       =\lim_{T\to\infty} T^{2D_2}
            \langle Y(0) Z(a)\bar Z(b)\bar Y(T e)\rangle .
     \quad}                                                         \tag{1}
$$
两极限均对单位方向 $e$ 和形状紧集一致。$Y$ 是真格点二荷极限。式 (1) 的原格极限不要求先固定远近尺度比。特别由[三荷裂一腿 (1)](../virial/split.md#单点下界)，对 $|b|=1$，$0<|a|<c_0$，
$$
   \limsup_{R\to\infty}\gamma_R^2\lesssim
   \limsup_{r\to\infty,\ R/r\to\infty}
    \frac{C(3x-[rb]-2Re_1)}{b_r b_R^2}
                 \lesssim |a|^{-\alpha} L(a,b)\lesssim 1 .
                                                                  \tag{2}
$$
这里 $\gamma_R=\sqrt{k_3(R)g_R}/b_R^2$。首个比较采用[经远端的一访 (1)](../endpoint/shell.md#经另一端的一访)，只保留经过 $Re_1$ 的背景开迹。这给出三荷比的平方，未断言可以改成一次幂，也未证明右侧在 $a\to0$ 时为小量。

## 内部两腿的相对连续性

记 $s=|p|,r=|u|,R=|y|$ 暂用最大范数。设 $s\ll r\ll R$。写
$$
                 J(p,u)=\frac{M_y(p,u)G_{xy}}
                                {Q_y(p,u)C(2x-2y)} .
$$
由[普通裂腿 (1)](lattice.md)及[三荷裂一腿](../virial/split.md)，
$Q_y(p,u)\asymp g_R b_r/\kappa_s$，$0\le J\lesssim1$。则在 $|p-p'|\le s/4$ 或 $|u-u'|\le r/4$ 时，分别有
$$
     |J(p,u)-J(p',u)|\lesssim
        \kappa_s/\kappa_{1\vee|p-p'|},\qquad
     |J(p,u)-J(p,u')|\lesssim
        \kappa_r/\kappa_{1\vee|u-u'|}.                              \tag{3}
$$
固定 $s/r$ 时只需其中相对幂降。

确实，同时用两方向的差向开迹交换，
$$
 \begin{aligned}
 |M_y(p,u)Q_y(p',u)-M_y(p',u)Q_y(p,u)|
     &\le C(x+p+p'-u-2y)F(2x,y+u),\\
 |M_y(p,u)Q_y(p,u')-M_y(p,u')Q_y(p,u)|
     &\le F(x+p,2y)C(2x+p-y-u-u').
 \end{aligned}
$$
第一行从差向的 $x$ 发出，终点为 $y$ 或 $p'$；第二行仍从 $x$ 发出，终点为 $y$ 或 $u$。以 $l$ 记各行被移动的距离与一取大。由[六点交换 (2)](interval.md#四个窄团的相对误差)，
$$
 \begin{aligned}
    G_{py} C(x+p+p'-u-2y)
       &\le F(p+p',2y) Q_y(p,u)+F(p+p',y+u)F(x+p,2y),\\
    G_{xu} C(2x+p-y-u-u')
       &\le F(2x,u+u') Q_y(p,u)+F(2x,y+u)F(x+p,u+u').
 \end{aligned}
$$
用[保留两宽度的上界 (3)](history.md#结论)，两行右边依次至多
$$
        C b_R^2 g_R b_r/(\kappa_l\kappa_s),
        \qquad C b_r^3 g_R/(\kappa_l\kappa_s).
$$
代回并除去两个 $Q_y$ 即为 (3)。$Q_y$ 本身对于固定 $s/r$，以 $g_R g_r$ 为单位也渐近等度连续。移动 $p$ 时用以 $u$ 为锚的正槽三角，误差用 $F(p+p',u+y)$ 控制。移动 $u$ 时用以 $x$ 为锚的负槽三角，误差用 $F(x+p,u+u')$ 控制。结合上面的裂腿上界及分离二点收敛即可。于是 (1) 左侧在固定形状紧集渐近等度连续。所用上界不要求 $y$ 为轴向点，因为各固定倍率二点与轴值可比。

## 一个含反号腿的中介

现在 $r,R$ 再表示 (1) 的尺度，$p=[ra], u=[rb], y=[Re]$。取 $(a,b)$ 的任意光滑紧支概率密度 $f$ 于形状域中。用[定向数内积 (1)](gram.md#有限图内积)的 $P=2x,Q=2y$，将内积除以 $b_R^2$，其端向量记为 $e_0$。记
$$
             V=g_r^{-2}\int v_{2x+p-u}\,df(a,b).
$$
这是允许在中介表中放反号腿的同一代数式。由[同壳范数 (2)](../virial/split.md#同壳的平均范数)，$\|V\|\lesssim_f1$。在紧集内作有限划分，分别取该文所需的固定比例，三角合并即可。该处真外端可取任意单位方向，证明只用固定倍率二点比较。于是
$$
            [e_0,V]=\int\frac{G_{pu}}{g_r}
                           \frac{M_y(p,u)}{b_R^2 g_r}\,df(a,b).
                                                                    \tag{4}
$$

另一类用[真中介](interval.md#两种平均向量)。取 $z=[t w]$，$w$ 按有界概率密度 $\nu$ 落在 $e_3$ 的小邻域，设
$$
      W_t=b_t^{-2}\int v_{2z}\,d\nu(w),\qquad
      h_\nu=\int |w|^{-2D_2}\,d\nu(w)>0.
$$
该邻域亦可在其他轴向。对任一列固定倍率 $t=Lr$，$L$ 足够大，$W_t$ 范数在原格极限统一有界。对有限组 $t_i=L_i r$，先送 $r\to\infty,R/r\to\infty$，再令固定倍率相邻比增大，有
$$
         [e_0,e_0]\to1,\qquad [e_0,W_{t_i}]\to h_\nu,
       \qquad [W_{t_i},W_{t_j}]\to h_\nu^2\quad(i\ne j).
$$
前两式用真二荷正规变化，末式用[四团相对误差 (1)](interval.md#四个窄团的相对误差)及同一正规变化。故任取足够远隔的 $n$ 个倍率，均值 $\overline W$ 满足 $\|\overline W-h_\nu e_0\|^2$ 的原格上极限至多 $C_\nu/n$ 加上随最小间隔消失的小量。

交叉内积中，
$$
     b_R^2[v_{2x+p-u},v_{2z}]
             = M_z(p,u) C(2y-2z+u-p).
$$
后者的第二因子与 $C(2y-2z)G_{up}$ 之差至多 $C_f b_R^2 g_t$。事实上用[六点交换](interval.md#四个窄团的相对误差)，
$$
 |G_{yz} C(2y-2z+u-p)-C(2y-2z)C(y-z+u-p)|
              \le F(2y,z+p)F(2z,y+u)\lesssim b_R^2 g_t g_R.
$$
普通四点 $C(y-z+u-p)$ 与 $G_{yz}G_{up}$ 之差至多 $C g_R g_t$，用 Wick 和 Ginibre 即可。

所以在上述次序下 $[V,W_t]$ 与
$$
    I_L=\iint |a-b|^{-q} L^{2D_2}
            \langle Y(0) Z(a)\bar Z(b)\bar Y(L w)\rangle
                                    \,df(a,b)d\nu(w)
$$
的差的上极限为 $O_f(L^{-q})$。这里 $C(2y-2z)/b_R^2\to1$，$M_z/(b_t^2 g_r)$ 一致有界，在每个固定充分大的 $L$ 由[真二荷的分离全列](harmonic.md)取极限。任取 $I_L$ 在 $L\to\infty$ 的一个聚值 $I$。可取任意多个足够大的远隔倍率，使全部 $I_{L_i}$ 任意接近 $I$。于是由均值范数界及 Cauchy，
$$
                    \lim_{r\to\infty,\ R/r\to\infty}[V,e_0]
                                      =I/h_\nu .
$$
确实上极限误差可取 $C_{f,\nu}/\sqrt n$ 加任意小量，再送 $n$ 至无穷。因而 $I$ 唯一。用 (4) 和内部等度连续性，并允许任意 $f$，即得 (1) 左侧的连续极限 $L(a,b)$，与远端方向无关。

## 回到连续分离核

对任意 $T_n\to\infty$ 及方向 $e_n$，先固定 $n$，取 $r_n$ 足够大，使 (1) 中的原格读数在 $R_n=T_n r_n$ 时与相应连续读数相差至多 $1/n$。这只用固定倍率的分离收敛及 $b_{R_n}/b_{r_n}\to T_n^{-D_2}$，可以同时覆盖任一固定的形状紧集。令 $r_n\to\infty$，已证的原格结论便给出 (1) 右侧。由刚性运动和伸缩得所述对称性。最后在 $s/r$ 固定下用 $\kappa_s/\kappa_r\to (s/r)^{-\alpha}$，将[三荷裂一腿的单点比较](../virial/split.md#单点下界)传到 (1) 即得 (2)。
