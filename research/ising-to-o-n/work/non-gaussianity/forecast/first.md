# 用一枚磁窗首根控制另一窗的同号亏损

**研究推导，待复核。** 本文在有限图上使用[纵向两窗的行列式](../largefield/gauss.md#两个正方向之间的矩阵)，先用**实场**下真实方差非负，再用**虚场**下两种荷源的实稳定性。第二步把纵向估计推到横纵差，因而[只用一窗的四阶界](../continuation/decay/one.md)右侧可以直接换成首根参数。所有分量共用数值常数，不要求振幅正关联。

## 结论

零场铁磁球面图，固定有限 $N\ge2$，可有确定的不同半径。令 $X,Y$ 为两个正交的实际实分量，$z=(X+\mathrm iY)/\sqrt2$，$G(f,g)=\langle X_f X_g\rangle$。对实窗 $f\ge0$ 定义
$$
 \begin{gathered}
       \left\langle e^{t X_f}\right\rangle
                   =\prod_j(1+\gamma_j t^2/2),\qquad
         \lambda=\lambda_f=\max_j\gamma_j,\quad
         V_f=G(f,f)=\sum_j\gamma_j,\\
    D_f=V_f^2-\langle X_f^4\rangle/3=\sum_j\gamma_j^2,\qquad
     B_f(g)=G(f,g)^2-\tfrac12\langle z_g^2\bar z_f^2\rangle .
 \end{gathered}
$$
这里 $B_f(g)$ 即[两对四阶型](../summable/average.md#两对变量的正性)的 $S(f,f;g,g)$，按本页两个实轴的单位读。根表取自[零场单窗乘积](../onset/chemical.md#结论)，空表时取 $\lambda=0$，这时 $X_f=0$ 几乎处处。令 $C_t,T_t$ 分别为加 $tX_f$ 后纵向 $X$ 的协方差与横向 $Y$ 的二点，复 $t$ 时用配分比值及双线性定义。

对任意实窗 $g$，
$$
   \boxed{\qquad
       0\le B_f(g)\le C\,\lambda\,G(|g|,|g|).
      \qquad}                                                       \tag{1}
$$
对 $|t|\sqrt{\lambda/2}\le r<1$ 的整个复盘，有
$$
 \boxed{\begin{aligned}
    |C_t(g,g)-G(g,g)|+|T_t(g,g)-G(g,g)|
              &\le C_r |t|^2\lambda\,G(|g|,|g|),\\
     \frac{B_f(g)}{(1+t^2\lambda/2)^2}
           \le \frac{T_t(g,g)-C_t(g,g)}{t^2}
              &\le B_f(g) \qquad (t\text{ 实}).
 \end{aligned}}                                                     \tag{2}
$$
第二行实际上不限制实 $t$，在零处按极限读。$C,C_r$ 不随图、场窗或分量数变化。

特别在磁方差标准化 $V_f=1$ 下，
$$
     \lambda_f\ge c\sup_{g\ge0,\ G(g,g)>0}
                        \frac{B_f(g)}{G(g,g)} .                    \tag{3}
$$
因此若右端能达到 $c_0\sqrt{D_f}$，就有[可见首根](spectrum.md#结论)。这里并未证明这个下界必能达到。每个固定支撑窗口可先取热力学极限，适用于三维最近邻偶周期磁化率端点的原温度周期态。此时有限支撑自旋有界，紧集收敛保证实窗乘积和最近根参数按原式传递。

## 只在纵向用真实方差

先取 $g\ge0$，令 $V=G(g,g)$，$d=\sqrt{\lambda/2}$，可设 $d,V>0$。用[两个正方向](../largefield/gauss.md#两个正方向之间的矩阵)的实稳定逼近，
$$
    \left\langle e^{-\mathrm i(x X_f+y X_g)}\right\rangle
     =\lim\frac{\det(H+xP+yQ)}{\det H},\qquad
        H=H^\top,\qquad P,Q\succeq0.
$$
矩阵随逼近变化。置
$$
    D=P^{1/2}H^{-1}P^{1/2},\quad
    E=Q^{1/2}H^{-1}Q^{1/2},\quad J=Q^{1/2}H^{-1}P^{1/2}.
$$
有 $\|D\|_{\rm op}\to d$，直接用单变量最近根的收敛。又 $\|E\|_{\rm HS}^2\to V$。在 $x=\mathrm i t$ 取 Schur 补，
$$
       C_t(g,g)=\lim\operatorname{tr} E_t^2,\qquad
                   E_t=E-\mathrm i t J(I+\mathrm i t D)^{-1}J^\top .
                                                                    \tag{4}
$$

取 $s=1/(2d)>0$，$R=(I+s^2D^2)^{-1}$，则
$$
       \Re E_s=E-s^2 J D R J^\top,\qquad \Im E_s=-s J R J^\top .
$$
由 $-\|D\|R\preceq D R\preceq\|D\| R$ 得
$\|\Re E_s-E\|_{\rm HS}\le s\|D\|\,\|\Im E_s\|_{\rm HS}$。所用事实是 $-B\preceq A\preceq B$ 时对 $B+A,B-A$ 取迹乘积非负。又
$$
      \lim\big(\|\Re E_s\|_{\rm HS}^2-\|\Im E_s\|_{\rm HS}^2\big)
                    = C_s(g,g)\ge0 .
$$
故 $\limsup\|\Im E_s\|_{\rm HS}\le2\sqrt V$。由于 $R\succeq(4/5-o(1))I$，
$$
                    \limsup\|J\|_{\mathfrak S_4}^2
                          \le5d\sqrt V .                            \tag{5}
$$
这一步与所引证明的区别只在选取场强时保留 $\|D\|_{\rm op}$。在 $|t|d\le r<1$，将 (5) 代回 (4)，用 Schatten 的 Hölder 不等式得
$$
                    |C_t(g,g)|\le(1+5r/(1-r))^2 V .                \tag{6}
$$
$C_t$ 偶且全盘解析，用略大的盘和 Cauchy 估计得到 (2) 首行中纵向的部分。

## 虚场下改看两种荷

令 $F(p,q)=\log\langle e^{z_p+\bar z_q}\rangle$，定义
$$
              J_g(a)=-F_{p_g p_g}(a f,f).
$$
只在相应配分非零处用对数导数。总荷配平及横色反射给
$$
 \begin{aligned}
       J_g(0)&=B_f(g),\\
       T_t(g,g)-C_t(g,g)&=t^2 J_g(t^2/2),\\
       (T_t(g,g)+C_t(g,g))/2&=F_{p_g q_g}(tf/\sqrt2,tf/\sqrt2).
 \end{aligned}                                                      \tag{7}
$$
第二式可先在 $p=q=tf/\sqrt2$ 取两枚正源导数，得 $(C_t-T_t)(g,g)/2$，再以 $F(p,q)=F(c p,q/c)$ 变换。

对任意实 $g$，有
$$
 \begin{aligned}
    |J_g(a)|&\le(1-|a|\lambda)^{-2} B_f(g)
                                               &&(|a|\lambda<1),\\
       J_g(-x)&\ge B_f(g)                     &&(0\le x\lambda<1),\\
       (1+x\lambda)^{-2} B_f(g)&\le J_g(x)\le B_f(g)
                                               &&(x\ge0).
 \end{aligned}                                                      \tag{8}
$$
事实上用[固定第二荷源的稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)。第一荷源的多项式是实稳定的且系数非负。在两个非负方向 $f,u$ 上有[定号行列式](../axispair/spike.md#由同轴恢复两轴)。若 $g$ 有号，可先给 $f$ 各处加小正常数，使 $f\pm c g\ge0$ 于足够小的 $c>0$，以这两个方向作该表示。于是沿 $a f+b g$ 读
$$
             \det(I+a L+b R),\qquad L\succeq0,\quad R=R^\top
$$
差一个常数因子。$L$ 最大本征值趋于 $\lambda$，因第一荷源 $a f$、第二荷源 $f$ 恰给 $\prod(1+a\gamma_j)$。在 $L$ 的本征基中，$J_g(a)$ 为以下各和的极限，
$$
                 \sum_{i,j}\frac{R_{ij}^2}
                         {(1+a L_i)(1+a L_j)} .
$$
逐项即得 (8)，最后以连续性撤去加在 $f$ 上的小量。

现在仍取 $g\ge0$。令 $t=\mathrm i s$，$s=1/(2d)$ 如前。此时 (7) 末式非负。确实 $p=q=\mathrm i s f/\sqrt2$ 在 $Z(-\mathrm i p',-\mathrm i q')$ 的实变量中是**实点**，两种非负方向的对数混合二阶导数非正，换回去正好变号。此处的实稳定 Rayleigh 不等式适用于任意非零配分的实点，见[两荷的实轴检验](../../infrared/sharpness/charge-overlap.md)。因此
$$
                2 C_{\mathrm i s}(g,g)\ge
                 C_{\mathrm i s}(g,g)-T_{\mathrm i s}(g,g)
                     =s^2 J_g(-s^2/2)\ge s^2 B_f(g).
$$
用 (6) 就得到 (1)，例如 $C=144$ 足够。再由 (7)、(8) 即得 (2)。对任意实 $g$，非负窗的二次估计用 $g_+,g_-,|g|$ 极化，只需放大数值常数。$B_f(g)$ 的非负性及其在 (1) 的上界也可用 (8) 及 $S(f,f;\cdot,\cdot)$ 的逐项非负性直接得到。
