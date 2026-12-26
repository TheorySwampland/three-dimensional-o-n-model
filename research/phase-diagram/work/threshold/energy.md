# 一层观测上的真空梯度预算与局部能量

研究推导，待复核。沿用[高斯层](phase.md)的 $B,A,J,T,\Psi,q,E$。$\Omega$ 为正的单位真空向量。把积分中充当参照的模长换成真空振幅，就可以使用同一张**真实零场柱图**的条件预测。以下在固定有限截面取无限时间柱，固定 $N\ge2$。

## 精确预算

令 $\mathbf P$ 是无限柱平稳 Markov 链的律，单层边缘 $\Omega^2\,d\sigma$，转移
$$
       P(x,dy)=T(x,y)\Omega(y)d\sigma(y)/(\lambda_0\Omega(x)).
$$
各整数步内独立插入[布朗桥](../../../ising-to-o-n/work/center-kernel/heat.md#一连续切口)，在一步的 $v\in(0,1)$ 处读到
$$
      C_v=(1-v)y+v x+\sqrt{v(1-v)/\beta}\,G
$$
其中 $y,x$ 是该步左、右两层。记
$$
     f=\Psi/\Omega,\qquad A_v(C_v)=\mathbf E[f(x)\mid C_v],\qquad
     Z_v=\mathbf E |A_v|^2,\quad d\nu_v=Z_v^{-1}|A_v|^2\,d\mathbf P .
$$
$\nu_v$ 保留所有层和桥。则有
$$
 \boxed{\quad
       e^{-2E}=Z_0\le Z_v\le Z_1=1,\qquad
       \frac1\beta\int_0^1 \frac{\mathbf E|\nabla A_v|^2}{Z_v}\,dv=2E .
       \quad}                                                      \tag{1}
$$
在中点 $Z_{1/2}=e^{-E}$，故两段各占一半能量。对 $0<v<1$，有
$$
        A_v(C)=\frac{F(\beta C/(1-v))}{F_\Omega(\beta C/(1-v))},
       \qquad F_\Omega(a)=\int e^{a\cdot x}M(x)\Omega(x)\,d\sigma(x),
$$
分子见[正积分](phase.md#正积分)。梯度在原桥坐标 $C$ 上取。由总荷，每个 $v$ 上恒有
$$
              \sum_i (J C_i)\cdot\nabla_i A_v=\mathrm i q A_v.
$$
这次 (1) 还控制模长的导数，在波函数的零点也无需除以模长。

**证明。** $Pf=e^{-E}f$ 给两个端点值。由[预测耗散 (2)](../../../ising-to-o-n/work/center-kernel/heat.md#一连续切口)对复函数的实部与虚部取平方，得到 $Z_v'=\beta^{-1}\mathbf E|\nabla A_v|^2$。除以 $Z_v$ 积分即为 (1)。同一步左右端条件于中点独立且同律，故 $Z_{1/2}=\mathbf E \bar f(y)f(x)=e^{-E}$。预测公式由带到右端的热核与球面长度固定得到。旋转协变性再给总荷恒等式。

## 对任意局部观察的限制

令 $\mathscr F_v$ 生成至该切口为止的过去，包括切口本身。下标按本步从零到一计。若整数 $m\ge1$，
$$
    \boxed{\qquad
      \nu_v|_{\mathscr F_v}
            \ \le\ e^{2m E}\big[\,|f(X_m)|^2\,\mathbf P\big]
                                        \big|_{\mathscr F_v}.
        \qquad}                                                      \tag{2}
$$
右边是只按第 $m$ 层改权后再取边缘。因为
$\mathbf E[f(X_m)\mid\mathscr F_v]=e^{-(m-1)E}A_v$，用条件 Jensen 及 $Z_v\ge e^{-2E}$ 即得。于是任意固定远端约束下的过去概率上界，在真空改成 (1) 的有荷读数时只付 $2mE$ 的对数误差。

若 $V$ 是由 $-m+1,\ldots,0$ 各层和它们之间的桥及到 $v$ 的桥决定的有界实函数，则
$$
       \nu_v V \le 2m E+
       \sup_{a,b}\log\mathbf E\big[e^V\mid X_{-m}=a,\ X_m=b\big] .
                                                                    \tag{3}
$$
只须对 (2) 两侧的概率使用相对熵变分，再在后一份概率下给定两端即可。特别地，$V$ 可只读桥上坐标 $C_v$。对一般依赖未来层的测试量 $H$，只能先取 $V=\mathbf E[H\mid\mathscr F_v]$。此时 $\nu_vH=\nu_v V$，但在给定两端后的指数矩里不能直接改回 $H$。

## 有荷读数与任意反对称修正

在开步中记 $\rho_v(C)$ 为切口在 $\mathbf P$ 下的光滑正密度。任取光滑紧支反对称实矩阵场 $B(C)$，令
$$
              b_i=(J C)_i-\rho_v^{-1}\sum_j\partial_j(\rho_v B_{ij}).
$$
这里 $i,j$ 为包括空间及内坐标的单指标。则
$$
   |q| \le
   \left(\nu_v|b|^2\, \frac{\mathbf E|\nabla A_v|^2}{Z_v}\right)^{1/2}
     +\|B\|_{\infty,\mathrm{op}}
                                \frac{\mathbf E|\nabla A_v|^2}{Z_v}. \tag{4}
$$
分部时二阶导数与反对称阵收缩为零，余项为
$-\int \rho_v\sum B_{ij}\partial_j\overline A_v\partial_i A_v$。
所以无须控制任何 Hessian。对下面的应用，可以取紧截断极限，只要求两个有限的范数以及截断后的余量在它们相应的范数中有界。

例如 $d=E/A$，切口在 $[1/4,3/4]$ 上均匀平均。若能在该区间使 $\nu_v|b|^2/A$ 的平均至多为 $C d^{1/3}$ 且 $\|B\|_{\infty,\mathrm{op}}\le C d^{-1/3}$，则 (1)、(4) 给 $|q|/A\lesssim d^{2/3}$，即[三次化学势判据](phase.md#一个实测量上的缺口)所需的幂次。仍缺这种修正的构造。
