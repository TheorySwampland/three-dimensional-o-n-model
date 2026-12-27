# 在正驻定点直接解两向有限阶方程

**研究推导，待复核。** $p=p_t$ 在[实驻定球](pivot.md)内，$\mathcal E_c(t)$ 是三次磁簇，$B_t=b^{3-D}|_{\mathcal E_c(t)}$，不假定等于一。用[低层提升](weak.md)的 $U_c,J_c$，和[检测矩阵](transit.md#反向的一步和固定检测柱) $J_t^x z=\mathscr D_{t,z}\mathbf F$。各空间均按 $p$ 读取。只取固定有限阶 $N$，用方括号表示截断或取齐次部分。

## 在势投影坐标求解

先定 $N$，指定任意有限组势的矩 $s>1$ 和层权 $m$，概率泛函的测试矩 $u>1$。缩小实球后有
$$
  \begin{aligned}
     W(z)&=U_c z+\cdots,& p W(z)&=0,& J_cW(z)&=z,\\
     T(z)&=B_t z+\cdots,\\
     Q(z)&=p+\mathscr D_{t,z}+\cdots,& Q(z)1&=1
  \end{aligned}
$$
使以 $z\in\mathcal E_c(t)$ 为变量至 $N$ 次有
$$
 \boxed{\quad
       W(T(z))=C_p\mathcal T(W(z)),\qquad
       Q(z)X=Q(T(z))\mathscr L(W(z))X .
       \quad}                                                       \tag{1}
$$
$C_p$ 减去本律均值。前式是选定代表的相等。各系数共同有界，势在指定的 $|\cdot|_{s,m}$，泛函在 $|\cdot|_{u,M}$ 的对偶，$M$ 可取足够大。势还可在指定矩上取共同指数层尾。对这些解，放宽有限阶目标、重新缩球所得的低阶在共同范围一致。没有断言对 $t$ 的全纯性或各次可相加。

在 $m\ge2$ 次把前式的旧项移到右侧，得
$$
       W_m(B_t z)-\mathcal P W_m(z)+U_c T_m(z)=R_m(z),
                \qquad p R_m=0 .
$$
先取 $T_m=J_cR_m$。严格低于三次簇的非真空带用下标 $<$，其整胞矩阵为 $D_<$，$Q_>=1-UJ$。取
$$
 \begin{aligned}
       J_< W_m(z)&=-\sum_{\ell\ge0}D_<^{-\ell-1}
                                        J_<R_m(B_t^\ell z),\\
       Q_> W_m(z)&=\sum_{\ell\ge0}\mathcal P^\ell Q_>R_m(B_t^{-\ell-1}z).
 \end{aligned}                                                       \tag{2}
$$
前式用有限带上的严格不等式 $\|D_<^{-1}\|<1$，后式用[谱尾 (1)](tempered.md#两个方向的谱尾)。两者均只须 $\|B_t^{\pm1}\|^N$ 小于相应衰减率的倒数，取正交坐标即可。为得指数层尾，在 $\ell=\delta r$ 处分段，长段用该谱尾，短段将输入截到 $r/C$，用[一次终端预测 (4)](weak.md#一次给出整个终端)给 $C b^{3\ell}e^{-cr}$，再取 $\delta$ 小。旧项用[多线性估计 (2)](tempered.md#多线性乘积的预算)。

得到 $W,T$ 后，第二式在 $m\ge1$ 次为
$$
          Q_m(z)-Q_m(B_t z)\mathcal L=S_m(z),\qquad S_m(z)1=0 .
$$
右式因 $\mathscr L(H)1=1$。于是唯一归一解为
$$
          Q_m(z)X=\sum_{\ell\ge0}
                       S_m(B_t^\ell z)\mathcal L^\ell(X-pX).         \tag{3}
$$
这里先取 $1<u_0<u$，把 $S_m$ 控制在某个 $|\cdot|_{u_0,M_0}$ 的对偶。为此，每份旧泛函可预先要求作用在矩略低于 $u_0$ 的测试上，所有势槽取足够高但有限的矩。然后用[反向谱尾 (1)](tempered.md#两个方向的谱尾)和同一窄带条件。一次的 $S_1=\mathcal B_p(\cdot,U_c z)$，故[驻定响应 (5)](transit.md#反向的一步和固定检测柱)给所列的一次项。各旧项的输入矩、权及所用谱尾只有有限组，可从最后要求倒推，最后再缩小实球。反向、低带及高带对同次齐次零源方程的迭代均使末项消失，给归一解的唯一性。这里比较的系数取上述构造所需的充分多有限范数，严格余量可另预留一次。

## 归一到固定柱

用 $y\in\mathbb R^r$，$r=\dim\mathcal E_c(t)$，通过
$$
     \Phi(z)=(Q(z)-p)\mathbf F,\qquad D\Phi(0)=J_t^x
$$
作有限阶逆。仍按同一截断次数定义
$$
 \boxed{\begin{aligned}
     w_t&=W\circ\Phi^{-1},& \mathcal Q_t&=Q\circ\Phi^{-1},\\
     R_t&=\Phi\circ T\circ\Phi^{-1}=\mathrm{id}+\mathcal F_t,&
     A_t&=D R_t(0)=J_t^x B_t(J_t^x)^{-1}.
 \end{aligned}}                                                     \tag{4}
$$
因而 $\mathcal Q_t(y)\mathbf F=p\mathbf F+y$，$D w_t(0)=U_c(J_t^x)^{-1}$，$D\mathcal Q_t(0)y=\mathscr D_{t,(J_t^x)^{-1}y}$。用 $w_t,R_t,\mathcal Q_t$ 代替 (1) 中三份多项式，同一形式方程成立。基点 $t=0$ 时按唯一性即为[原中心图](../taylor/center.md#用真实柱作坐标)。空簇时 (4) 只留常数项。

特别每个 $\mathcal Q_{t,m}$ 在半宽 $n$ 柱上的相对 $p$ 密度 $Z_{m,n}(y)$ 满足
$$
          \|Z_{m,n}(y)\|_{v,p}\le C_v(1+n)^{C_{m,v}}|y|^m
                  \qquad(1<v<\infty).                            \tag{5}
$$
对偶测试取 $u=v'$，局部层权至多多付 $(1+n)^{M+1}$。一次由[体积开根](circle.md)可将半宽次数取 $3/2$。
