# 整锥模群给出全部物理开区的伸缩

**研究推导，待复核。** 在[射线等式和圆盘四角](ceiling.md)成立的同一物理网，令 $V(r)=\Delta_{\mathcal F(V_+)}^{-ir/(2\pi)}$。由[盘上反演](inverse.md)、[整锥标准](../armmotion/future.md)及[两锥互逆](opposite.md)，以下证明每个时空开区 $O$ 都有
$$
      \boxed{\qquad
          V(r)\mathcal F(O)V(-r)=\mathcal F(e^r O)
                                  \qquad (r\in\mathbb R).
                  \qquad}                                          \tag{1}
$$
这给同一物理网、及其磁不动部分的内部伸缩作用。尚需另辨认单点磁场在此作用下的变换律。全文不预设 W。

## 时间热隙中的导数

沿用[两锥互逆](opposite.md)的记号，$D$ 为 $V(r)$ 的生成元。设 $(\xi,\xi^\sharp)$ 为 $D_\rho$ 的双向光滑真空图向量，$B=\|\xi\|+\|\xi^\sharp\|$。对 $|z|\le\rho,\ u=\operatorname{Im}z>0$ 及 $m\ge0$，有绝对常数 $C,C_0$ 使
$$
     \|U(z)(iD)^m\xi\|
                \le C B\,m!\,(C_0\rho/u)^m .                        \tag{2}
$$
相同结论适用于 $\xi^\sharp$。这里热平移在求导之后，不能直接使用热探针的解析带。

实 $r$ 时由[整锥平移 (5)](../armmotion/future.md#伸缩与限制)有
$$
                 U(z)V(r)\xi=V(r)U(e^{-r}z)\xi .
$$
对 $|r|\le c u/\rho$ 的复数 $r$，取足够小的绝对常数 $c>0$，则 $w=e^{-r}z$ 满足 $|w|\le2\rho,\ \operatorname{Im}w\ge u/2$，且 $|\operatorname{Im}r|\le c_*\operatorname{Im}w/(2\rho)$。故由[线性解析带 (2)](opposite.md#结论)，右边全纯且范数至多 $C B$。严格地先在 $D$ 的有界谱段内算 $e^{irD}U(w)\xi$，由多留的一半带宽，谱截断在此闭圆盘上一致收敛。沿实 $r$ 求导并用 Cauchy 界即得 (2)。

## 两个时间半圆

固定 $Y\in\mathcal F(D_{3\rho})'$，内积取第二槽线性。在 $|z|<\rho$ 的上下半圆分别取
$$
   f_m(z)=
      \begin{cases}
       \langle Y\Omega,U(z)(iD)^m\xi\rangle,&\operatorname{Im}z>0,\\
       \langle U(\bar z)(iD)^m\xi^\sharp,Y^*\Omega\rangle,
                                                &\operatorname{Im}z<0 .
      \end{cases}
$$
对 $|t|\le\rho$，两边有相同的连续边值。事实上[重复局部求导 (5)](opposite.md#局部图内重复求导)将
$((iD)^m\xi,(iD)^m\xi^\sharp)$ 放入 $D_{3\rho/2}$ 的真空图，平移 $t$ 后还在 $D_{3\rho}$ 的图内。由 $Y$ 的对易性和图逼近即得边值相同。故 $f_m$ 在整个开盘全纯，连续到边界。

在 $|z|=\rho$，$|1-z^2/\rho^2|=2|\operatorname{Im}z|/\rho$。用 (2) 对
$(1-z^2/\rho^2)^m f_m(z)$ 作最大模估计，再在 $|z|\le\rho/2$ 去掉因子，得
$$
             |f_m(z)|\le C B\|Y\|\,m!\,C_1^m .
$$
故 $\sum_{m\ge0} r^m f_m(z)/m!$ 在 $|r|<r_0$、$|z|<\rho/2$ 全纯，$r_0>0$ 为绝对常数。对固定实 $|r|<r_0$，上半盘上的和为
$\langle Y\Omega,U(z)V(r)\xi\rangle$。确实先在 $\operatorname{Im}z>\rho/4$ 用 (2) 证明中的全纯圆盘，必要时统一缩小 $r_0$，再对 $z$ 作解析延拓。下半盘同理，实 $r$ 时为
$\langle U(\bar z)V(r)\xi^\sharp,Y^*\Omega\rangle$。两边在 $z=0$ 相合。因 $Y$ 可任取，而对易代数的 Tomita 算子是原 Tomita 算子的反线性伴随，得到
$$
        (V(r)\xi,V(r)\xi^\sharp)
                  \text{ 属于 }D_{3\rho}\text{ 的真空图}
                              \qquad (|r|<r_0).                     \tag{3}
$$
这一步只用真实对易代数，未要求它为某个指定几何补集的代数。也没有要求 $V(r)\xi$ 沿实 $r$ 本身解析。

对任意 $X\in\mathcal F(D_\rho)$，先取紧支光滑时间平均，在 $D_{4\rho/3}$ 中实现双向光滑图向量。向恒等收缩平均并用 (3) 的闭图性，即有
$$
    (V(r)X\Omega,V(r)X^*\Omega)
                        \text{ 属于 }D_{4\rho}\text{ 的真空图}.       \tag{4}
$$

## 图归属与代数归属

设 $A\subset M$ 是两个冯诺依曼代数，$\Omega$ 在 $M$ 上分离。若 $Z\in M$ 且 $(Z\Omega,Z^*\Omega)$ 在 $A$ 的真空图闭包内，则 $Z\in A$。事实上取 $Z_j\in A$ 使两槽向量收敛。对 $Y\in A'$ 以及 $C,E\in M'$，
$$
 \begin{aligned}
    \langle C\Omega,ZYE\Omega\rangle
        &=\langle C Z^*\Omega,YE\Omega\rangle\\
        &=\lim_j\langle C\Omega,Z_j Y E\Omega\rangle\\
        &=\lim_j\langle C\Omega,Y E Z_j\Omega\rangle
          =\langle C\Omega,YZE\Omega\rangle .
 \end{aligned}
$$
$M'\Omega$ 稠密，故 $Z$ 同 $A'$ 对易。这里未给 $Z_j$ 加算子范数上界。

在 (4) 取 $Z=V(r)X V(-r)$。缩小 $r_0$ 使 $e^{r_0}<2$。由[平移整锥的协变性](../armmotion/future.md#伸缩与限制)，$X$ 在下尖 $(-\rho,0)$ 的未来锥代数内，$Z$ 在下尖 $(-e^r\rho,0)$ 的未来锥代数内。因此 $Z$ 和 $A=\mathcal F(D_{4\rho})$ 都在下尖 $(-5\rho,0)$ 的同一个标准未来锥代数中。由 (4) 和上述归属引理有
$$
          V(r)\mathcal F(D_\rho)V(-r)\subset
                            \mathcal F(D_{4\rho})\quad(|r|<r_0).    \tag{5}
$$
这里只用了有限放大率。

## 缩小源盘

对任意 $x\in O$，用平移协变将 (5) 的源盘移到 $x$，右侧中心随之移至 $e^r x$。可取 $\rho_x>0$ 小到 $x+D_{\rho_x}\subset O$，$e^rx+D_{4\rho_x}\subset e^r O$。由[物理开覆盖生成](../armmotion/boost.md#水平投影与物理网)，这些源盘的代数生成 $\mathcal F(O)$。于是 (1) 的左边包含于右边。对 $-r$ 和 $e^r O$ 再用一次给反向。有限次复合即给任意 $r$。

整锥模群与[物理紧群](../armmotion/boost.md#群与楔)对易，故 (1) 在不动部分也成立。按[连通开区的磁压缩 (4)](lift.md#连通开区的单次压缩)，在磁空间上的限制 $V_{\rm m}(r)$ 使
$$
           V_{\rm m}(r)\mathcal N(O)V_{\rm m}(-r)
                                      =\mathcal N(e^r O)
$$
对每一开区成立，先取连通小双锥，再用生成。这里 $\mathcal N$ 为磁外网。若要从这份网的伸缩推出真实磁场各阶伸缩，还要识别点场在 $V_{\rm m}$ 下的像。
