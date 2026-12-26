# 联立单频刚度与一臂，改进柱曲率幂界

**研究推导，待复核。** 三维最近邻自由 XY 取 $\beta_\chi$。若临界磁二点满足
$$
       G(x)\le C(1+|x|)^{-1-\eta},\qquad 0<\eta<1/2,
$$
则标准柱端角曲率和实化学势增压满足
$$
 \boxed{\begin{aligned}
        \mathcal T_R&\le C R^{1-\delta},\qquad
        g_{\beta_\chi}(\mu)\le C |\mu|^{2+\delta}\quad(|\mu|\le1),\\
        \delta&=\eta^2+\sqrt{4-\eta^2+\eta^4}-2 .
 \end{aligned}}                                                     \tag{1}
$$
[磁二点严格幂](../../large-charge/magneticpower.md)已给某个这样的 $\eta$，无需全格距极限。小 $\eta$ 时 $\delta=3\eta^2/4+O(\eta^4)$。这是[带场轴和](stiffness.md)配合一臂的直接推论，强于[总谱差法的一次传递](../intersect/stiff.md)。只用普通二点时，[正场行和](../arm/stiffness.md#由行和返回柱体)的 $3\eta^2/(4-\eta)$ 更强。以下保留一臂中可单独改进的指数。$\delta$ 仍小于一，尚未给柱曲率的有界性。

## 统一参数

置 $D=(1+\eta)/2$，$p=2-1/D=\eta/D$。假设一臂磁化 $W$ 有
$$
           W_{5r}\le C r^{-D}(1+\mathcal T_r)^\theta ,
                      \qquad 0\le\theta\le1/2 .                      \tag{2}
$$
$\theta=1/2$ 由[一臂与柱曲率](../../os/vector/twist.md#同样的柱体给出完整体积的一臂估计)直接成立，因为 $X_r\le C r^{3-2D}$。若有[非零全格距极限](../normalization.md)，可取任意 $1/2<D<\Delta$ 和[非高斯严格折扣](soft.md#一臂与软场)的 $\theta<1/2$。此时以下结论中的 $\delta$ 严格大于 (1) 对同一 $\eta=2D-1$ 的数值。

定义
$$
       w(x)=D-\theta(1-x),\qquad
       b(x)=\frac{w(x)}{3-2D+w(x)},\qquad
       \delta=\frac{3p\,b(\delta)}{2-p\,b(\delta)} .                 \tag{3}
$$
在 $[0,1]$ 有唯一解。右端关于自变量递增或恒定，亦为凹函数，在零处严格正，在一处至多 $3/8$。减小 $\theta$ 会严格增大解。取 $\theta=1/2$ 时约化为 $\delta^2+(4-2\eta^2)\delta-3\eta^2=0$，正根正是 (1)。

## 在带幂次的纪录处闭合

固定上述解，写 $b=b(\delta)$、$w=w(\delta)$、$d=3-2D+w$。选满足
$$
   B=\max\left(1,\max_{1\le r\le R}\mathcal T_r/r^{1-\delta}\right)
       =\mathcal T_R/R^{1-\delta}
$$
的整数 $R$。若没有任意大的这种半径，(1) 已得。这个 $R$ 同时是普通曲率纪录，置 $T=\mathcal T_R$ 和 $h=\sqrt T/R^2$。由[单一场值下界 (2)](../../large-charge/frequency.md#单点估计)及[正场刚度 (2)](stiffness.md#结论)，
$$
                  T\le C R \rho(h)\le C R M(h)^p .                  \tag{4}
$$
对任何 $1\le r\le R$，将齐次场在五倍盒外换为全正边界，再按[正场次可加性](../../lee/response.md#正场与分离源)处理内部，得到
$$
        M(h)\le W_{5r}+Ch X_{5r}
               \le C(B^\theta r^{-w}+h r^{3-2D}).
$$
取 $r\asymp(B^\theta/h)^{1/d}$。此数至少为一，因裸界 $T\le C R$ 使 $h\to0$。又 $h=B^{1/2}R^{-(3+\delta)/2}$ 且 $\theta\le1/2$，故此数至多 $R^{(3+\delta)/(2d)}$。由 $D<3/4$ 得 $2d>3+\delta$，所取半径合法。于是
$$
 M(h)\le C B^{\theta(1-b)}h^b,\qquad
 T^{1-pb/2}\le C B^{p\theta(1-b)}R^{1-2pb}.
$$
将 $T=B R^{1-\delta}$ 代回，由 (3) 两边的 $R$ 幂次相同。因此
$$
                  B^{1-pb/2-p\theta(1-b)}\le C .
$$
指数至少为 $1-p/2>0$，完成柱曲率估计。增压界用[纯虚场切层 (5)](../../lee/potential.md#切成接线层)取长度与 $|\mu|^{-1}$ 同阶即可。现在去掉 $r\le R$ 的限制重做上面的择距，亦得到
$$
                 M(h)\le C h^b,\qquad
                 \rho(h)\le C h^{pb}\qquad (0<h\le1).
$$

## 同时保留相邻二荷

若另有 $U_h=\langle\cos(\theta_0+\theta_{e_0})\rangle_h\le C M(h)^\kappa$，取 $2\le\kappa<(1+\eta)/\eta$，可将 (3) 替为
$$
 p'=\frac{\kappa\eta}{1+\eta},\qquad
 d_*(x)=\min\left(p'b(x),\frac{\eta(1+b(x))}{2+\eta}\right),\qquad
     \delta=\frac{3d_*(\delta)}{2-d_*(\delta)}.                       \tag{5}
$$
采用[放开镜面约束 (6)](../arm/orientation.md#在临界谱中的改进)的
$\rho\le C(M^{p'}+(hM)^{\eta/(2+\eta)})$ 即可。确实按上节的择距，
$$
     M(h)\le C B^{\theta(1-b)+b/2} R^{-(3+\delta)b/2},
             \qquad h=B^{1/2}R^{-(3+\delta)/2}.
$$
在 $\rho$ 的两项中，$B$ 的幂分别至多 $p'/2$ 及 $\eta/(2+\eta)$。$R$ 的幂都至多 $-(3+\delta)d_*(\delta)/2=-\delta$，故 (4) 的第一步仍给 $B\le C$。方程右端是两个递增凹函数的最小值且在一处小于一，故解唯一。若只要求最强幂上界，可将该值与[只取行和的二荷界](../arm/orientation.md#在临界谱中的改进)取大。两种递推可在同一 $\eta,\kappa$ 下比较，前者允许随一臂折扣变强。
