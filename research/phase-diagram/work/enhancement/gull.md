# 四分量时可在任意一处消掉边缘

研究推导，待复核。沿用[终点校正](pivot.md)的 $N=4$、锚点 $s_a=e_X$ 及活动圆周。取 $X$ 坐标的任意非负系数多项式 $A=A((X_j)_j)$，期望为 $G$，允许重复位置。校正处 $u\ne a$ 任意，不要求在 $A$ 的支撑中。

## 单点校正

记 $r=r_u$，$r$ 的密度为 $m$，置
$$
         P(x)=E[A\mid r=x],\qquad D(x)=E[Y_u^2\mid r=x].
$$
则 $P$ 不减。事实上按第一块圆周的余弦幂展开后，角均值是各个半径的不减函数，条件 FKG 给出 $P$ 的单调性。由该文的[横向旋转式](pivot.md#留住-x-方向的转动)，
$$
      2D(x)m(x)=\int_0^x m(y)\,dy .
$$
取
$$
       w(x)=G-\frac{\int_0^x P(y)m(y)\,dy}{\int_0^x m(y)\,dy},
                          \qquad \lambda(x)=-2w'(x).
$$
则 $w,\lambda$ 都非负，光滑至端点且 $w(1)=0$。光滑性可在固定角图的幂展开中看出，乘 $A$ 后先对每点的两个方向积分，幸存的该点总次数必为偶数。写
$$
                     H=A+w(r)-\lambda(r)Y_u^2 .
$$
对任意真实铁磁图均有 $E[H\mid(X_j)_j]=A$，因旋转保留全体 $X$ 坐标。在当前图上还有
$$
                E[H\mid r_u]=G .
$$
因此任意 $i\ne u$ 和任意有界不减函数 $f$，都有
$$
           0\le\operatorname{Cov}(H,f(r_i))
                         \le\operatorname{Cov}(A,f(r_i)).
$$
下界因为给定 $r_u$，读完条件角后的 $H$ 对其余半径不减。上界先对光滑 $f$ 用分部，有
$$
 \operatorname{Cov}(A-H,f(r_i))=
   2E\!\left[\frac{w(r_u)}{1-r_u}\,
        Y_u Y_i(V_u\cdot V_i)f'(r_i)\right]\ge0.
$$
给定表后两个坐标矩和余块的点积均值都非负。再用单调函数逼近即可。

## 一般活动测试

若 $F$ 是活动点积 $T_{ij}=X_iX_j+Y_iY_j$ 和 $X_j$ 的非负系数多项式，仍有
$$
  \operatorname{Cov}(A,F)\ge
    \nu[\operatorname{Cov}(H,F\mid(r_i)_i)]
        +E\!\left[\frac{w(r_u)}{1-r_u}\sum_i
                 Y_u(V_u\cdot V_i)\partial_{Y_i}F\right]\ge0 .
$$
这里 $\nu$ 为表律，求和略去锚点。证明同[活动多项式的余量](yarn.md#任意活动点积多项式)。若将 $F$ 乘任意 $r_u$ 的有界非负函数，则仍有 $\operatorname{Cov}(H,F)\ge0$，角均值给出的单调性只用在其余点。涉及 $Y$ 的导数时不能自动把该乘子略去。

这一步固定一处抹去原来的单点边缘，并向下压了所有其它单点响应。校正后的 $H$ 含 $Y_u^2$，下一步若要在另一处重复，须保留旋转落在已有校正项上的交叉导数。
