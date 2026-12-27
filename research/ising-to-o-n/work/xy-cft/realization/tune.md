# 一份微观真实正权和对外源线性的调节

**研究推导，待复核。** 取[起始正权](input.md)和[目标源](source.md)，以下各估计按[层范数](step.md#零点导数)。$t$ 是驻定弧参数，$z f$ 是待测外源，$\|f\|_\infty\le1$，$r_j=s_j^{3-h(t)}$。令 $\rho=\lambda^{-\sigma}$，$\sigma>0$ 来自[双端线性式](solve.md#结论)，可预先减小。$t,z$ 在共同小圆盘，不随层数 $m$ 改变。

## 结论

有逐胞的反号偶系数 $b^0$ 及奇系数 $b^1(f)$，后者对全体待测源 $f$ 线性，满足
$$
                   \|b^0\|\le C_\lambda |t|,\qquad
                   \|b^1(f)\|\le C_\lambda |r_0|.
$$
在[微观正权](input.md#真实观测)中取
$$
     V_0(z)=U(t,b^0+z b^1(f)),\qquad
                      V_{j+1}(z)=T_j(V_j(z)).
$$
再记 $B_j=V_j(0)$，$v_j=V_j'(0)$，$Y_j,y_j$ 为同一 $t,f$ 的目标。则可使
$$
 \boxed{\begin{aligned}
            \|B_j\|&\le C_\lambda |t|\rho^j,\\
            \|v_j-y_j\|&\le C_\lambda |r_j|\,\rho^j,\\
       \|V_j(z)-B_j-Y_j(z)-z(v_j-y_j)\|
                         &\le C_\lambda |z r_j|^2\rho^j.
 \end{aligned}}                                                      \tag{1}
$$
当 $t,f$ 实时取实系数。$b^0$ 不依赖 $f$。各格的一次系数可依赖所有格的源，无须由本地源单独确定。

## 无源

先用[偶线性方程](solve.md#结论)，$A_j=D_j$。在其右侧取
$$
         a_{-1}=U(t,b)-J b,\qquad
            a_j=T_j(B_j)-D_j B_j .
$$
这里 $J$ 作[共同坐标的调整](solve.md)，$J-J_*=O_\lambda(|t|)$，$J_*$ 是起始输入在原点的导数。令
$$
                    M=|b|+\sup_j \rho^{-j}\|B_j\|.
$$
由[层变换 (1)](step.md#结论)和[初始全纯性](input.md#真实观测)，给定 $M\le u$ 时，非齐次项的[带权右端范数](solve.md#结论)至多 $C_\lambda(|t|+u^2)$，在该球 Lipschitz 常数至多 $C_\lambda(|t|+u)$。层间使用的是 $\rho^{-j-1}\rho^{2j}\le\rho^{-1}$。先取 $u$ 小，再取 $|t|$ 小，代回解算子即得共同收缩。所得 $b=b^0,B_j$ 为偶的实结构相容解且满足首行，此外 $Q_m B_m=0$。

## 一次源

写 $v_j=y_j+r_j W_j$，令 $b^1=r_0 b$，使用[奇线性方程](solve.md#结论)，$A_j=\lambda^{-3+h(t)}D_j$。为使
$$
            v_0=D_b U(t,b^0)b^1,\qquad
                v_{j+1}=D T_j(B_j)v_j ,
$$
只须在 $W_j$ 的方程取
$$
       \begin{aligned}
          a_{-1}&=(D_b U(t,b^0)-J)b-y_0/r_0,\\
          a_j&=\lambda^{-3+h(t)}
                      (D T_j(B_j)-D_j)(y_j/r_j+W_j).
       \end{aligned}
$$
由[目标线性上盖 (2)](source.md#任意层的一次项)及 $\|B_j\|\le C_\lambda |t|\rho^j$，常数项在右端范数中至多 $C_\lambda$，线性部分至多 $C_\lambda |t|$。缩小参数可直接求逆，得 $|b|+\sup_j\rho^{-j}\|W_j\|\le C_\lambda$。所有非齐次项对 $f$ 线性。这次的 $b$ 及 $v_j$ 属于反号奇部分。

## 二次以上

记 $u_j=Y_j-z y_j$，$e_j=v_j-y_j$，$H_j=V_j-B_j-Y_j-z e_j$。由[目标二次界 (4)](source.md#小源的一整段)及起始全纯性有
$$
          \|u_j\|\le C_\lambda |z r_j|^2,\qquad
          \|H_0\|\le C_\lambda |z r_0|^2 .
$$
在 $T=T_j$ 的共同小球中设
$$
                 N(B,Y)=T(B+Y)-T(B)-DT(B)Y .
$$
整个余项递推准确为
$$
  H_{j+1}=D T(B_j)H_j+(D T(B_j)-D_j)u_j
          +N(B_j,Y_j+z e_j+H_j)-N(0,Y_j).
$$
$D_BN$ 由 $C_\lambda\|Y\|^2$ 上盖，$D_YN$ 由 $C_\lambda\|Y\|$ 上盖。由[零点粗算子上盖](step.md#零点导数)，先取 $t$ 足够小，在 $\|H_j\|\le |zr_j|$ 且 $|z|$ 小时得
$$
          \|H_{j+1}\|\le (C\lambda^3+1)\|H_j\|
                                   + C_\lambda |z r_j|^2\rho^j .
$$
使 $\sigma<1/4$ 并预先取 $\lambda$ 充分大，因 $|r_{j+1}/r_j|^2\rho\ge\lambda^{4.4-\sigma}$，归一后的首项系数低于一半。取固定充分大 $C_\lambda'$，再缩 $z$ 使 $C_\lambda'|z|\le1$，即得 $\|H_j\|\le C_\lambda'|z r_j|^2\rho^j$ 的归纳。所有中间态均在 (1) 所需界内，故共同小球条件也成立。

此处只校准无源和一次项。在一次项之外，如果允许微观系数任意依赖外源，正权比的极限没有理由成为一份真实随机变量的生成函数。
