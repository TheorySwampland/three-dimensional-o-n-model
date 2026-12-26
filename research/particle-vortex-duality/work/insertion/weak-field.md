# 齐次 Higgs 真空的固定剂量长波响应

**研究推导，待复核。** 在[末层真磁通估计](gas.md#结论)的同一 GG 有隙稳定段，先取每层热力学极限和连续极限。保持物理电荷 $e>0$ 固定，用 $J=*F_a/(2\pi)$，$C=e^2/(4\pi^2)$。[横向谱](../gauge/spectrum.md#从法向读数取零横动量)按动能归一，定义
$$
          \chi=C\int M^{-2}\,d\rho(M),\qquad
          \chi_2=C\int M^{-4}\,d\rho(M).
$$
由谱隙和非零性二者严格正有限。$a_4$ 为单位磁通[长波四次型系数](../gauge/quartic.md#总次数四时的局部形式)，四阶截断核在总次数四的项消失则取零。[原配平点的计算](../gauge/coefficient.md#结论)给 $a_4/C^2=3e^2/(2\kappa)+O(e^3(1+\ell_0)^k)$，故在该点电荷充分小时为正。

## 结论

对实光滑紧支向量窗 $F$，记
$$
        F_L=F(\cdot/L),\qquad
        d_\infty(F)=\inf_{\phi\in C_c^\infty}
                                  \|F+\nabla\phi\|_\infty ,
$$
逐点取 Euclidean 范数。存在 $H_0>0$，可按[共同选数](terminal.md#物理平台)取 $H_0=c_0\ell_0/d$，使在 $|s|d_\infty(F)<H_0$ 有
$$
 \boxed{\begin{aligned}
 \log E e^{sJ(F_L)}
    ={}&\tfrac12s^2\chi L\int|\operatorname{curl}F|^2\\
    &+\frac1L\left[
        -\frac{s^2\chi_2}2\int|\nabla\operatorname{curl}F|^2
        +\frac{s^4 a_4}{24}\int|\operatorname{curl}F|^4\right]
       +O_{F,s}(L^{-5/4}).
 \end{aligned}}                                                    \tag{1}
$$
对所述开区间的紧子集一致，误差常数可依赖固定模型参数。$H_0$ 是能保证的内区，未把它等同于连续全空间的最大零压强宽度。对圆环 $F=u(r,z)e_\theta$ 有 $d_\infty(F)=\|u\|_\infty$，因沿同心圆的梯度积分为零。

另外，任意真实层 $N$ 和 $L$ 足够大，令 $U=J_N(sF_L)$。只须在每层先取稳定段的热力学极限，就有
$$
          \log E e^U
             =\tfrac12\operatorname{Var} U
                        +\tfrac1{24}\kappa_4(U)+O_{F,s}(L^{-5/4}),
 \quad
       \operatorname{Var}U=O_{F,s}(L),\qquad
       \kappa_4(U)=O_{F,s}(L^{-1}).                                \tag{2}
$$
这里常数**不随最细层**改变。格点可取对偶边线平均；若逐面心采样，梯度只在下面的小误差中出现。固定 $N$ 时并没有以连续旋转公式替代该层自己的方差和四阶项。

## 由粗面逼近细面，模去一个梯度

先以 $sF+\nabla\phi$ 代替 $sF$，上确界严格小于 $H_0$。以下简写为 $F$。在格点加梯度用 $L\phi(\cdot/L)$ 的精确边差。对原面心读法，一阶中点公式给线平均差 $O_{F,\phi}(\epsilon^2/L^2)$，可以并入下面的余项。

令 $m=5^N=d/\epsilon$。选取末层表
$$
      A_i(x)=d\, F_i((d x+\delta^i)/L),\qquad
      \delta_i^i=(d-\epsilon)/2,\quad
      \delta_j^i=d-\epsilon/2\quad(j\ne i).
$$
$x$ 为正向粗面起点，$i$ 为面法向。令 $V=(A,X^0)$，则
$$
             U=V+R_L,\qquad
    \log E e^{uR_L}\le C_F u^2 L^{-1}\quad(u\in\mathbb R).
                                                                    \tag{3}
$$
关键是先去掉法向阶梯近似的一阶误差，不能仅把两张测试逐点相减。

[面平均的乘子](../diagonal/projection.md#有限环面)在两横向坐标各有两次长度 $m$ 的均匀偏移，法向只有一次。等价地，真实角的平均取所有 $m^3$ 个起点偏移，每个偏移对 $m\times m$ 面求和。把表转置回细层，除去读数自带的 $\epsilon$，每一细面得到权重和一的凸组合。对细面起点 $y$，横向坐标 $j$ 的相应粗起点满足
$$
   m x_j=y_j-t-u,\qquad
              0\le t,u<m,\qquad t+u\equiv y_j\pmod m .
$$
$t,u$ 各自均匀，故 $d x_j+\delta^i_j$ 的平均为 $\epsilon(y_j+1/2)$。法向 $x_i=\lfloor y_i/m\rfloor$。在细面心 $Y$ 展开，细表减去转置粗表等于
$$
   \frac{\epsilon}{L}\big((y_i\bmod m)-(m-1)/2\big)
                       \partial_i F_i(Y/L)+O_F(d^2/L^2).
                                                                    \tag{4}
$$
括号有一个周期零均值。取相应对偶格上的周期原函数 $b_i$，使沿对偶边的向前差等于 $\epsilon^2$ 乘这个括号，$\|b_i\|_\infty\le C d^2$。对偶站 $p$ 以物理位置计，取
$$
           \psi(p)=L^{-1}\sum_i b_i(p_i)\partial_i F_i(p/L).
$$
沿每条对偶边取向前差除以 $\epsilon$，等于 (4) 的首项加 $O_F(d^2/L^2)$，包括其它方向的交叉导数。闭性消去这份梯度。剩余表支撑体积 $O_F(L^3)$，二阶范数平方为 $O_F(L^{-1})$。由[真空 Maxwell 支配](../gauge/source.md#极限和全阶界)得 (3)。

## 只对方差以上的部分作比较

对实线性真面读数 $W$，置
$$
       D(W)=\log E e^W-\tfrac12\operatorname{Var}W,\qquad
                       B(W)=\kappa_4(W)^{1/4}.
$$
由[双副本 Hessian 下界](../current/gram.md#同一正型的三个读法)，$D$ 是非负凸泛函。由[四阶张量二对二正性](../gauge/duplicate.md#四阶张量及连续极限)，$B$ 是半范数。具体地，对称的四线性型用两次 Cauchy 得绝对值至多各槽 $B$ 的乘积，再按多线性展开即可。对 (3) 中的余项，
$$
       0\le D(uR_L)\le C_F u^4/L^2
                           \quad(|u|\le\sqrt L),\qquad
                   B(R_L)\le C_F L^{-1/2}.                        \tag{5}
$$
第一式用反号偶性和 $\cosh$ 展开，四阶以上由 (3) 的次高斯尾控制，然后用 $\log(1+x)\le x$。仅用全对数矩的二次上界会在 $L^{-1}$ 阶留下无法去掉的误差。

由末层表的定义，$v=O_F(L^3)$，$\omega=O_F(L^{-1})$。取 $H_0$ 至多为[末层幅度](gas.md#结论)的一半换回物理单位。对 $|z|\le3/2$，用该页 (1) 的 $k=6$ 及反号对称，得
$$
      D(zV)=z^4\kappa_4(V)/24+O_F(L^{-3}),\qquad
      \operatorname{Var}V=O_F(L),\quad
                         \kappa_4(V)=O_F(L^{-1}).
$$
后两项也由同页 $k=2,4$ 直接得到。取 $a=L^{-1/4}$。凸性给
$$
 \begin{aligned}
    D(U)&\le(1-a)D\big(V/(1-a)\big)+aD(R_L/a),\\
    D(U)&\ge(1+a)D\big(V/(1+a)\big)-aD(-R_L/a).
 \end{aligned}
$$
故 $D(U)=\kappa_4(V)/24+O_F(L^{-5/4})$。又 $|B(U)-B(V)|\le B(R_L)$，而 $B(V)=O_F(L^{-1/4})$，所以将 $\kappa_4(V)$ 换成 $\kappa_4(U)$ 也只需同一个误差。得到 (2)。

## 连续系数

对每个固定 $L,s$，真空的矩及实指数均可去格距，故 (2) 保留。由[正谱乘子](../gauge/spectrum.md#从法向读数取零横动量)，
$$
   \operatorname{Var}J(F_L)
       =\chi L\int|\operatorname{curl}F|^2
              -\frac{\chi_2}{L}\int|\nabla\operatorname{curl}F|^2
              +O_F(L^{-3}).
$$
这是将 $r/(r+M^2)$ 展到 $r^2$，余项至多 $r^3/M^6$，取 $r=|p|^2/L^2$。由[四阶截断核的动量展开](../gauge/quartic.md#定阶的两次不等式)及全旋转，
$$
   \kappa_4(J(F_L))
      =\frac{a_4}{L}\int|\operatorname{curl}F|^4+O_F(L^{-3}).
$$
只需此处的系数允许为零。合并即得 (1)。

若做[参考质量的长度换算](../diagonal/crossover.md#两个尺度区间)，在重标后同一套气体条件成立的有隙质量段，幅度下端改为重标长度倒数乘上述 $H_0$。若仅由逐站质量序比较到这份参考模型，则只能直接保留纯真空 $O(L)$ 上界，不能凭序传递 $L^{-1}$ 修正系数。
