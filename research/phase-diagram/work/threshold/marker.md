# 单点绕数标记的实根与未标记回段

研究推导，待复核。沿用[真实变温与绕圈](winding.md)的有限周期盒、$P,U,\mu,\alpha=N/2$，任意固定 $N\ge3$。在该文每次只拆一点的图上，记 $k=k_i$、$t=t_i$，$\pi_j=\Pr_\mu(t=j)$。选取区域的同质性使这些量不依赖根。用 $x=\log\beta$。以下同样适用于任意固定反对称的边偏移表，只需在回段的双曲余弦中用沿该段的偏移和，并把逐点度数界改为实际值。

## 标记数的乘积

取根 $i$，改用长度平方 $S$，在 $P$ 内的长度平方取 $y$。对其余自旋积分所得配分记 $F(S,y)$。根指向可取
$$
             s_i=(\sqrt y,0,\sqrt{S-y},0,\ldots,0)
$$
前三个位置分别是 $P$ 中两轴及 $U$。两种整体正交对称说明方向无关。实际图 $S=1$，还需按先验 $\mathrm{Beta}(1,\alpha-1)$ 积分 $y$。写 $b_j(S)=[y^j]F(S,y)$。对每个实 $S>0$，
$$
 \boxed{\quad
    F(S,y)=b_0(S)\prod_\ell(1+\lambda_\ell(S)y),\qquad
      \lambda_\ell(S)>0,\quad \sum_\ell\lambda_\ell(S)<\infty .
     \quad}                                                        \tag{1}
$$
允许空乘积。用 $S=1$ 的 $\lambda_\ell$ 定义 $L_*=\sum_\ell\lambda_\ell$、$e_j$ 为初等对称函数。则
$$
       \pi_j=\pi_0\frac{j!}{(\alpha)_j} e_j,\qquad
            L_*=\alpha\,\pi_1/\pi_0 ,
                                                                    \tag{2}
$$
其中 $(\alpha)_j$ 为上升阶乘。去掉 $j!/(\alpha)_j$ 再归一化时，计数就是独立 Bernoulli 变量之和，各成功率 $\lambda_\ell/(1+\lambda_\ell)$。

**证明。** 每条回段的两项现在是 $S$ 与 $(\cosh(\mu w_\gamma)-1)y$。故 $F$ 是两个变量的整函数，系数非负。亦可直接用整体转动、反号后取两个根号的偶次项。固定 $S$ 时增长至多为 $C\exp(C'\sqrt{|y|})$，常数此处允许依赖全图。$F(S,0)>0$，因全部边副本数为零的一项即为一。

用[固定根的经线](../anisotropy/hinge.md#固定根的经线)及[定向作用的锥管 (2)、(3)](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)。若 $y\notin(-\infty,0]$，取 $z=\sqrt y$ 满足 $\Re z>0$，则
$$
                 |\Im\sqrt{S-z^2}|<\Re z
$$
由 $|S-z^2|<S+|z|^2$。固定根在每个邻点产生的两个荷源为 $\frac12 J e^{\pm a}z$，$a$ 为对应有向偏移，正交源为 $J\sqrt{S-z^2}\,U$。故两荷源实部乘积的四倍严格大于正交源虚部模平方。余图边强保持锥管条件。无源点先加趋零的正荷源对，再按 Hurwitz 取极限。极限在 $0<y<S$ 非零，故在所给区域无零点。用阶小于一的整函数分解即得 (1)。最后每个有标记段占一次 $y$，对先验积分得 (2)。

## 第一标记以后的误差

令
$$
          \delta=\frac1N-\langle U_i^2\rangle_\mu
                         =\frac1N\,\mathbb E_\mu\frac{t}{\alpha+t}.
$$
只要 $\delta$ 充分小，有
$$
 \boxed{\quad
       L_*\lesssim_N\delta,\qquad
       \mathbb E_\mu (t)_{\underline r}\le L_*^r\quad(r\ge1),
       \qquad
       \mathbb E_\mu t=N(\alpha+1)\delta+O_N(\delta^2).
       \quad}                                                       \tag{3}
$$
这里用[单点损失 (3)](winding.md#每次只拆一个点)。确实 $1-\pi_0\le N(\alpha+1)\delta$，故由 (2) 得第一项。又 $(j+1)e_{j+1}\le e_j L_*$，所以 $(j+1)\pi_{j+1}\le L_*\pi_j$，迭代即可。第三项两边只在 $t\ge2$ 时有差，取二阶下降矩。即使 $\delta$ 不小，第二项仍成立。

## 未标记回段

当 $b_j(1)>0$，令 $B_j=b'_j(1)/b_j(1)$。有
$$
  \boxed{\qquad
       B_j=\mathbb E_\mu[k-t\mid t=j],\qquad
                         0\le B_j\le 3\beta .
       \qquad}                                                      \tag{4}
$$
第一式由 $S$ 的次数。说明第二式中不出现 $j$ 的理由。固定 $j$ 条有标记回段的步列，除根外所有已用点的配对数记 $v_l$。抽取指定边副本抵消边阶乘，分解球面偶矩的分母
$$
      2^{v_l+d_l}(\alpha)_{v_l+d_l}
         =2^{v_l}(\alpha)_{v_l}\,2^{d_l}(\alpha+v_l)_{d_l}.
$$
剩下的配对把各点先验换成 $N+2v_l$ 维单位球面的前 $N$ 个坐标，见[实际开路的逐点升维](../rootwave/termination.md#自由时间柱的实际开路)。根已拆开，在根处不计访问分母。回段的方向和排列可先全部标号再按 $2^j j!$ 除去，因为边副本有编号且图无自环。每条其余回段用 $S$ 项，等于把根固定在 $\sqrt S\,U$。于是 $b_j(S)$ 是这类升维图配分的非负线性组合，组合系数均与 $S$ 无关。在每张图上，根只给邻点实场 $J\sqrt S\,U$。展开活动平面角之后，余轴是正概率，故在 $S=1$ 的对数导数至多为 $\frac12\sum_{l\sim i}J_{il}=3\beta$。各项可在正 $S$ 逐项微分，因为原级数绝对收敛。非负性也由 $S$ 的非负幂展开得到。

特别对 $j=0$ 不用升维。写 $B_\circ=3\beta\langle s_i\cdot s_{i+e_1}\rangle_0$ 于立方盒，在一般周期长方盒上改为 $\frac\beta2\sum_{l\sim i}\langle s_i\cdot s_l\rangle_0$。则
$$
  B_0=\frac\beta2\sum_{l\sim i}\langle U_l\mid s_i=U\rangle_\mu,
  \qquad
  \boxed{\quad
     \partial_x g_V=\sum_{j\ge1}\pi_j(j+B_j-B_0)-(B_\circ-B_0) .
     \quad}                                                       \tag{5}
$$
这里给定 $s_i=U$ 表示固定该根后在余图加入上述同向邻场。对 $x$ 微分得每点总副本数差，即 $\mathbb E_\mu k-B_\circ$，所以 (4) 给出 (5)。这和[正交钉点公式](../neutrality/coefficient.md#根处系数)的实场情形分别作用在两种不同的图上。

由[全圈与单点标记 (2)](winding.md#每次只拆一个点)及 (4)，有
$$
       \tanh(\mu H/2)\,g'_V
            \le\mathbb E_\mu t\le\Omega
            \le\left(1+\frac{3\beta}{\alpha+1}\right)\mathbb E_\mu t .
                                                                    \tag{6}
$$
当 $\delta$ 小且 $\beta$ 在正紧区间时，无须任何计数尾部假设就有
$$
 \begin{aligned}
      \Omega
         &= N(\alpha+1+B_1)\delta+O(\delta^2),\\
      \partial_x g_V
         &= N(\alpha+1)(1+B_1-B_0)\delta-(B_\circ-B_0)+O(\delta^2).
 \end{aligned}                                                       \tag{7}
$$
若 $\delta=0$，乘它的系数任取有界值。由 (3)、(4) 在 $j\ge2$ 处的和至多为 $C\delta^2$。因此只需控制一次标记系数和一份正交钉点读数。这一精度尚未给出 (5) 的符号。

## 零磁化下的小参数

固定 $m_*(\beta)=0$。在先时间周期再横宽的极限上，
$$
             \limsup_{L\to\infty}\limsup_{H\to\infty}
                      \delta \le C [g_x(2\mu)-4g_x(\mu)]^\kappa
                             \le C'\mu^{2\kappa},
                                                                    \tag{8}
$$
可取 $\kappa=2\alpha_0/(1+\alpha_0)$，其中 $\alpha_0$ 是[实场增压幂](../sampling/sparse.md)，与 $\alpha=N/2$ 不同。在 $N\ge4$ 时也可取任意 $\kappa<4\cdot31/642$ 的正值。

具体地，$P^\perp$ 记录的相对熵被[记录熵 (3)](../rootwave/equator.md#一张真实的记录表)控制在 $V[g_V(x,2\mu)-4g_V(x,\mu)]/3$。把记录按零偏移时的条件律补全自旋，相对熵不变。补全后活动平面内任一轴的平方均值比 $1/N$ 大 $(N-2)\delta/2$。以该单点平方和为熵测试，用[易轴压强 (4)](../anisotropy/pressure.md#两个接触方向)可取中心化每点增压上界 $C s^{1/(1-\kappa)}$。$N\ge4$ 时改用整个活动平面的平方和及[易平面压强 (1)](../centerstep/join.md)。这两份实增压的周期极限在任意长宽比下相同，由有界穿边作用即可。对 $0<s\le1$ 优化，再用 $g_x(2\mu)\le C\mu^2$ 即得 (8)。因而 (7) 可逐个零磁化点用于小化学势；在不同温度间尚未对其误差常数取统一值。
