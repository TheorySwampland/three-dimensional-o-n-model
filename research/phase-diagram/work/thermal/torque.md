# 横向两点局部读数的倾斜修正

用[真实单波倾斜](rotate.md)的三维最近邻单位球面模型、有序紧区间、$h=R^{-2}$、$L\asymp R^{1+\delta}$ 和 $\mu_t$。$T$ 为实际场轴，取一根横轴 $Y$ 和一个格步 $d_0$。置
$$
     b_h=\mu_0(T_0T_{d_0}-Y_0Y_{d_0}),\qquad c_h=b_h/M,
               \qquad P_x=Y_x T_{x+d_0}-c_h Y_x .
$$
本页均先用有限图量。以下为研究推导，待复核。

## 结论

实倾斜为 $th S$，$S=\sum f_x Z_x$，$Z$ 为纵向或任一横轴，$f$ 为频率 $k$ 的实余弦或正弦。取 $d\asymp R^{5/6}$ 的二次幂块 $B_x$，$\bar\xi_{B_x}$ 为逐点减去实际均值后的块平均。存在只读横向坐标的实二次型 $K_x$，及横向实向量 $\ell_x(t)$，使
$$
           P_x(t)=P_x-t K_x(\bar\xi_{B_x})-\ell_x(t)\cdot z_x ,
        \qquad \ell_x(0)=0 ,
$$
满足以下性质。

* 对 $|t|\le R^{-1/60}$、任意 $|g_x|\le1$ 及固定 $p\ge2$，
$$
      \boxed{\quad
           \left\|\left[\sum_x g_x P_x(t)\right]_t\right\|_p
                      \le C_{p,\epsilon}\sqrt V R^{1/2-3/60+\epsilon}.
          \quad}                                                     \tag{1}
$$
  $t=0$ 时可用 $C_{p,\epsilon}\sqrt V R^\epsilon$。
* $K_x$ 系数一致有界，仅含 $\pm k$ 两个频率。纵向倾斜时 $K_x=0$。两类倾斜都有$|\ell_x'(0)|\le C_\epsilon R^{-1+\epsilon}$。$P_x''(0)$ 只含常数和 $z_x,\bar z_{B_x}$ 的线性项。$\ell_x$ 在固定小实区间内的任意固定阶导数至多 $C_{j,\epsilon}R^\epsilon$。其零点一阶导数只含 $\pm k$，二阶导数只含 $0,\pm2k$。对多个倾斜参数作极化时，输出频率相加。

## 为何需要二次型

在齐次正场下，给所有自旋同时作一内部正交变换 $O$，写 $v=O e_T$，则
$$
             \mu_0 P_x(O s)=b_h v_Y(v_T-1)=:p(v).
$$
故在北极一、二阶转动均值全部为零，得到 (1) 的零点界，见[两阶旋转估计](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md)。但真实倾斜会使二阶转动均值出现 $t$ 阶变化。用较大的块平方修正，是为了在随后用能量与角流求导时，再把这一份修正改写成两条低频波。

设横向倾斜 $Z=z_a$，$v_x=hQ(k) f_x/M$，$\theta_x=t v_x$，$n_x=\cos\theta_x e_T+\sin\theta_x e_Z$。在北极坐标 $y\in\mathbb R^{N-1}$ 中，用 $v=(\sqrt{1-|y|^2},y)$ 写
$$
                 p(v)=p_3(y)+O(|y|^5),
                 \qquad p_3(y)=-\tfrac12 b_h y_Y |y|^2 .
$$
余项按 Taylor 式可逐阶求导。取
$$
               K_x(y)=\frac{v_x}{2M^2}
                                  y^{\mathsf T}(\nabla^2p_3)(e_Z)y ,
                                                                  \tag{2}
$$
这里 $e_Z$ 在横向坐标内。纵向倾斜时令 $v_x=0$、$K_x=0$、$n_x=e_T$。

以 $O$ 为共同转动，只转实际自旋，保持中心化中扣去的均值不变。令 $\Pi$ 为横投影。由[局部两阶展开 (1)](rotate.md#每点的一阶和二阶系数)，
$$
             \mu_t P_x(O s)
                =p(O n_x)+
                  O_\epsilon\left(R^\epsilon
                    (|t|R^{-1/2}+t^2 R^{-1/7}+|t|^3)\right).        \tag{3}
$$
对 $O$ 的零、一次、二次转动导数同样成立，因为 $P$ 为固定次数多项式。另由[大块一阶展开 (4)](rotate.md#一个较大块的一阶展开)，在同一意义下
$$
  \mu_t K_x\big(O\overline s_{B_x}-\mu_t\overline s_{B_x}\big)
       =M^2 K_x(\Pi(O n_x-n_x))
           +O_\epsilon\big(R^\epsilon(d^{-1}+|t|R^{-1/7}+t^2)\big).
                                                                  \tag{4}
$$
确实在 $t=0$，块二阶矩与 $M^2 e_T e_T^{\mathsf T}$ 只差 $O(d^{-1})$。在一次系数上用该文 (4)，块一阶矩直接用 $hQ(k)\bar f$，可由 $d/R$ 的误差换成 $M v_x$。固定高阶导数用块读数有界及点源实轴插值。这里 $K_x$ 对输入只读横向投影。

## 在隐去符号的轴上消去一阶

令 $\mathcal D_i$ 仍为隐轴向各可见轴的生成转动。矩阵 $(\mu_t\mathcal D_i z_x^j)_{ij}$ 一致可逆于固定小实区间。确实在 $t=0$ 它是 $M$ 乘两个近邻正交标架的横向投影矩阵，隐轴与实际场轴夹角固定充分小，$M$ 一致离开零。再由[保留正轴的均值比较 (3)](tilt.md#保留一根正场轴)，均值随 $t$ 的变化至多 $C|t|$。故可用
$$
                        \mu_t\mathcal D_i P_x(t)=0
                                                            \quad(\forall i)
$$
唯一确定 $\ell_x(t)$。此法只在固定实区间作求逆。矩阵元素和右端在该区间内的各固定阶导数均可用上面的实轴插值给出任意小幂界，故对 $\ell_x$ 也成立。$\ell_x(0)=0$。频率的陈述由在零点逐阶微分此线性方程得到，零点系数矩阵与 $x$ 无关。

说明一阶导数的大小。若 $Z=T$，第一次变化由[纵向版 (1)](rotate.md#每点的一阶和二阶系数)直接给出所需界。若 $Z$ 横向，$\mathcal D_i$ 可能含绕实际纵轴的转动，故 $\mu'_0\mathcal D_i P_x$ 不因奇偶性逐项消失。精确地，混合 $T$ 与横轴的生成元作用后给横向反射的偶部，对 $t$ 的一阶导数为零。其余绕纵轴的生成元给 $Z_x' T_{x+d_0}-c_h Z_x'$ 的线性组合，$Z'$ 为横向分量。这些读数的前两阶转动均值仍全为零。由[两阶旋转的任意权块界](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md)和 $h\sqrt{P(k)}\le1/R$，对其一阶倾斜导数在 $\pm k$ 上的系数得到 $C_\epsilon R^{-1+\epsilon}$。$K_x$ 本身在齐次律下的一阶转动均值为零。因此横向倾斜时实际也只需且得到
$$
                           |\ell_x'(0)|\le C_\epsilon R^{-1+\epsilon}.
                                                                  \tag{5}
$$
二次显式导数的形式由 $K_x$ 中只微分一次中心化均值得到。

最后给出二阶残余。置
$$
      E_t=R^\epsilon(|t|R^{-1/2}+t^2R^{-1/7}+|t|^3).
$$
在 (3) 中减去 $t$ 倍 (4)，再减去
$\ell_x(t)\cdot\mu_t\Pi O s_x$。后者可按 (1) 的局部展开用 $M\ell_x(t)\cdot\Pi O n_x$ 代替，误差仍至多 $C_\epsilon E_t$。因此在 $O=I$ 处看二阶以内转动导数，只需考虑
$$
          p(O n_x)-t M^2 K_x(\Pi(O n_x-n_x))
                               - M\ell_x(t)\cdot\Pi O n_x .
$$
作为 $y=\Pi O n_x$ 的函数，在 $y_0=\Pi n_x$ 处的一阶导数为 $O_\epsilon(E_t)$，因为实际的隐轴转动导数已消去且此处的坐标变换一致可逆。二阶欧氏导数为 $O(|t|^3)$，由 $y_0=t v_x e_Z+O(|t|^3)$ 和 (2) 对三次项 Hessian 的精确相消。故回到全部二阶转动，
$$
                   |\mu_t\mathcal D_j\mathcal D_i P_x(t)|
                                               \le C_\epsilon E_t .
$$
这一论证也包括两个不同生成元的交换子。在 $|t|\le R^{-1/60}$，$E_t\le C R^{-3/60+\epsilon}$。代入[局部与大块的求和 (2)](rotate.md#同时读局部多项式与大块平方)，因 $\sqrt d\le C R^{5/12}$，得 (1)。
