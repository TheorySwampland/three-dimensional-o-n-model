# 逐格变化的应变与角流在增长参数上的条件二次压强

**条件定理，研究推导待复核。** 取 $\beta_\chi$ 处三维自由 XY，只假设[标准柱曲率](../../os/vector/twist.md)一致有界。固定范围 $r\ge1$。在每个格点 $x$ 取一个确定的实读数
$$
      D_x=\tau_x F_x+\sum_{j=1}^3 v_{x,j}\, j_j(x),\qquad
               F_x\in\mathcal C_r,\quad |v_{x,j}|\le1 .
$$
这里 $\mathcal C_r$ 是[内部不变的无迹二阶模板](strict.md)，$j_j(x)=\beta_\chi\sin(\theta_{x+e_j}-\theta_x)$ 为真实角流。不同点可以使用完全不同的 Borel 模板和系数，允许直接取零。置
$$
  V_n=|Q_n|,\quad
  S_n=V_n^{-1/2}\sum_{x\in Q_n} D_x,\quad
           v_n=E S_n^2,\qquad \mathcal E_n=\sigma(s_{Q_n^c}).
$$
$E$ 及 $v_n$ 均按全格计算。取给定外部后的 Gibbs 版本
$$
                  L_n(t)=\log E[e^{t S_n}\mid\mathcal E_n].
$$
这是一张宽度至多 $r+1$ 的盒壁上的函数。

存在 $\kappa>0$ 及 $C_r<\infty$ 使
$$
    \boxed{\quad
       \big\| L_n(t)-\tfrac12 t^2 v_n\big\|_{\psi_1}
                      \le C_r |t|\,n^{-2\kappa},
                   \qquad |t|\le n^\kappa .
           \quad}                                                    \tag{1}
$$
这里 $\|Z\|_{\psi_p}=\inf\{b>0:E\exp(|Z/b|^p)\le2\}$，(1) 的范数可在全格或同心 $Q_{1024(n+r+1)}$ 的自由图中取，后者仍使用**全格**的 $v_n$。有限多个小 $n$ 只须加大常数。

因此即使沿任意确定模板表以 $|t|\le n^\kappa$ 倾斜，完整外部边缘的对数密度比在 $\psi_1$ 中仍至多为 $C_r |t| n^{-2\kappa}$，密度比减一在各固定 $L^p$ 中也有同阶上界。直接在 (1) 中先取指数再归一即可。所倾斜的原格系数可以大于体积平方根倒数一个固定正幂。若只保留外部的任意随机报告，密度比的 $L^p$ 界由条件 Jensen 保持。

## 任意模板表的盒壁一次项

有一致界
$$
   E D_x=0,\qquad |E D_x D_y|\le C_r(1+|x-y|_\infty)^{-4},
                  \qquad
      \Big\|\sum_x h_x D_x\Big\|_{\psi_2}\le C_r\|h\|_2 .            \tag{2}
$$
前两式来自[无迹张量五次幂](../../ward/parity.md#三类块)、[角流四次幂](../smoothing/volume.md#分离窗与真实键)以及内部反射消去交叉项。第三式由[任意权平方和](../smoothing/weight.md#结论)得到，也适用于支撑留有该文所需余量的自由盒。

写 $B_n=E[S_n\mid\mathcal E_n]$。存在 $\sigma\in(0,1/100)$ 使
$$
                           \|B_n\|_{\psi_1}\le C_r n^{-\sigma}      \tag{3}
$$
在全格和同心半径 $256l_n$ 的自由参考下皆成立，$l_n=2n+2r+4$。先取 $d=\lfloor n^{1-\rho}\rfloor$，$\rho>0$ 足够小。距壁至少 $2d$ 的中心，先投到 $x+Q_d$ 外，再投到 $\mathcal E_n$。用[无迹模板的严格幂 (2)](strict.md)及[真实角流 (2)](derivative.md)，每项全格二阶范数至多 $C_r d^{-3/2-\epsilon}$，其中 $\epsilon>0$ 固定。故全格中
$$
              \|B_n\|_2\le C_r(n^{3/2}d^{-3/2-\epsilon}
                                                  +\sqrt{d/n}).
$$
第二项来自近壁的点用 (2) 一起求和。先选 $\rho$，再选 $\sigma$ 足够小，使右端至多 $C_r n^{-\sigma}$。

为从二阶升至 (3)，使用[自归一的单盒递推](self.md#有限分块的指数提升)。具体对 $X_n=n^\sigma B_n$，由刚证的二阶界及[反向一致可积性](../smoothing/box.md#定理)，全格及自由参考下同时紧。取大奇数 $K$ 和 $m=\lfloor n/K\rfloor-2r-4$，按步长 $l_m$ 居中放入 $K^3$ 个子盒，位置指标为 $i$。各子盒只取原表在本盒的限制，读数的空间形式不必一致。两图中均有
$$
            X_n=E\left[
                  q\sum_i X_{m,i}+H\ \middle|\ \mathcal E_n\right],
   \quad q=(V_m/V_n)^{1/2}(n/m)^\sigma\le C K^{-3/2+\sigma},
   \quad \|H\|_{\psi_2}\le C_r n^\sigma\sqrt{K/n}.
$$
这里 $H$ 对应遗漏的 $O_r(Kn^2)$ 个中心。按固定模数分色、给同色子盒用自由参考乘积上界，再用条件 Jensen 和 Hölder，正如所引单盒递推，取 $K$ 大使系数 $q$ 在乘以全部固定因子后仍小于一。对小指标统一有 $E e^{t|X|}\le2$ 时，母盒有 $E e^{2t|X_n|}\le C_K$，$0<t\le1$。利用统一紧性在固定大值处截断即闭合归纳。这里完全不需 $X_n$ 自身有空间奇偶性。

## 一次分块

现在另选 $K$ 为最接近 $n^{\sigma/10}$ 的奇数，以下只论充分大的 $n$。按同一几何填入 $K^3$ 个子盒，仍用 $m=\lfloor n/K\rfloor-2r-4$。记 $b=(V_m/V_n)^{1/2}$，$S'=b\sum_i S_{m,i}$。则
$$
            \|S_n-S'\|_{\psi_2}\le C_r m^{-1/2}.
$$
令 $L'_n$ 用 $S'$ 代替 $S_n$。由[条件积分估计 (4)](logarithm.md#三个条件积分估计)，
$$
            \|L_n(t)-L'_n(t)\|_{\psi_1}
                    \le C_r (|t|+t^2)m^{-1/2}.                     \tag{4}
$$
全格及母盒的自由参考均有此界。后者可取半径 $1024(n+r+1)$。

给定子盒的共同外部，各小盒内部独立。因子盒之间的空隙超过 $2r$，各 $S_{m,i}$ 还可读本盒外 $r$ 层而不改变此结论。写 $u=tb$，则
$$
  L'_n(t)=\log E\left[
          \exp\left(\sum_i L_{m,i}(u)\right)\ \middle|\ \mathcal E_n
                                                         \right] .
$$
定义
$$
       H_i=L_{m,i}(u)-u B_{m,i}-E L_{m,i}(u).
$$
末项仍是全格中心。由[条件积分估计 (4)](logarithm.md#三个条件积分估计)取第一变量零及 $d=1$，有 $\|H_i\|_{\psi_1}\le C_r u^2$，在全格和各自单盒自由参考皆成立。于是对
$$
                  W=u\sum_i B_{m,i}+\sum_i H_i
$$
在两种母图上，按 (3) 逐项求和、对 $H_i$ 用[一般阵列估计 (2)](tail.md#结论)，得到
$$
          \|W\|_{\psi_1}
              \le C_r\left(|t| K^{3/2}m^{-\sigma}
                                        +t^2 K^{-1/2}\right).        \tag{5}
$$
各 $H_i$ 已在全格中心化，允许逐项不同。母盒自由参考大于阵列所需的 $256 K l_m$。只要 (5) 至多 $1/4$，由条件 Jensen 或[条件积分估计 (3)](logarithm.md#三个条件积分估计)，
$$
     \left\|L'_n(t)-\sum_i E L_{m,i}(u)\right\|_{\psi_1}
                                             \le C\|W\|_{\psi_1}.
                                                                    \tag{6}
$$

## 确定性二阶项

$|u|\le1$ 时有
$$
  E L_{m,i}(u)
       =\tfrac12 u^2(E S_{m,i}^2-E B_{m,i}^2)+O_r(|u|^3).
$$
确实一阶项均值零，二阶项是条件方差的均值。三阶导数是倾斜条件律的三阶累积量，其模至多为倾斜后的三阶绝对矩乘固定常数。分母用条件 Jensen 下界 $e^{u B_{m,i}}$，分子用 $E[|S_{m,i}|^3 e^{|S_{m,i}|}\mid\mathcal E_{m,i}]$，两者由 Cauchy 和 (2) 可积且一致有界。对全部子盒求和，(3) 给 $B_{m,i}^2$ 项至多 $C_r t^2 m^{-2\sigma}$。

对任一子盒中距本盒边界 $d$ 的中心，另一切子盒中读数的协方差绝对行和由 (2) 至多 $C_r/(1+d)$。故
$$
        \left|E (S')^2-b^2\sum_i E S_{m,i}^2\right|
                          \le C_r m^{-1}\log(2m).
$$
另有 $|E(S')^2-v_n|\le C_r m^{-1/2}$。综上
$$
    \left|\sum_i E L_{m,i}(u)-\tfrac12 t^2 v_n\right|
           \le C_r\big[t^2(m^{-2\sigma}+m^{-1/2})
                                      + |t|^3 K^{-3/2}\big].         \tag{7}
$$
将 (4)–(7) 合并，取 $\kappa=\sigma/200$ 即得 (1)。并未在每个已给定的盒壁下一致展开整个母盒的条件配分。
