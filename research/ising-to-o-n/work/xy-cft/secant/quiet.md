# 同一平静窗内的全部物理半径

**条件定理，研究推导待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$，采用[每个时间窗的输运 (2)](local.md#结论)以及[三档半径与可逆时间窗 (3)](../fixed/kernel.md#三档半径)。本页在同一列真实格距上恢复单半径的径向变分，并比较同号、反号两种弧。用到的是平静性和移动割线的局部取等。它们不自动给出固定角的端点比较。

## 窗口

取 $s_i\to\infty,\ 0<\epsilon_i\le v_i^{16},\ v_i\to0$。用[双标签试验](../selection/transport.md#读数)的 $G_v(t)=[\Sigma(F_v-X)]_t$，另记
$$
             \mathcal G_b(t)=G_b(e^t)
$$
为[单半径的径向项](../modular/fillet.md#公式)。令 $m_i=M(s_i,\epsilon_i)$。假定对任意固定紧区间 $I$，
$$
 \boxed{\quad
    \sup_{t\in I}|M(s_i+t,\epsilon_i)-m_i|
                +\int_{s_i+I}|G_{v_i}(t)|\,dt\longrightarrow0 .
 \quad}                                                             \tag{1}
$$
在[全格距选择 (1)–(4)](../selection/endpoint.md#三项条件与选择)中，取 $\epsilon_i=\eta v_i^{16}$，由[固定开角的输运](local.md#固定一列开角)知该处每一段平静窗的中心都给 (1)。这里只要求 $L_i\to\infty$，未用下界误差可和。

记 $I_i=s_i+I$。下列结论共同成立。

* 对每个固定 $0<c<C<\infty$，有
  $$
    \sup_{c\epsilon_i\le b\le C\epsilon_i}
       \sup_{u,v\in I_i}
            \left|\int_u^v\mathcal G_b(t)\,dt\right|
                    \longrightarrow0 .                             \tag{2}
  $$
* 若再有 $C<1/2$，则
  $$
    \sup_{\substack{c\epsilon_i\le b\le C\epsilon_i\\x,y\in I_i}}
     \big(|M_b(e^x,e^y)-m_i|+|U_b(x,y)-m_i|\big)\longrightarrow0 .   \tag{3}
  $$
  $U_b(x,y)$ 是实角的双肩势。因此给定的窗口内可同时比较 $R,r,R+2r$，没有要求这几只半径本身都在取样支撑内。
* 对每个固定 $0<c<C<1$，有
  $$
     \int_{c\epsilon_i}^{C\epsilon_i}\frac{db}{\epsilon_i}
        \int_{I_i}\sup_{y\in I_i} W_b(e^t,e^y)\,dt
                     \longrightarrow0 .                             \tag{4}
  $$
  对同号作功 $W^+_{b,b}$，内层积分本身一致趋零，$C$ 可以大于一。

## 一只角的径向项

由 (1) 在[输运 (2)](local.md#结论)中积分，得
$$
              \int_{I_i}(A+W+Z)(t,\epsilon_i)\,dt\longrightarrow0 .
                                                                    \tag{5}
$$
对任意非负单半径量，已知标签平均在所有固定窗口的积分趋零，就可把原量也在这些窗上积分，因标签和时间核支撑在固定紧集。由[固定核的单半径恢复 (2)](../fixed/kernel.md#读数与结论)及 $X\lesssim1$，
$$
         f_i(t)=F_{v_i}(t)-X(t),\qquad
         f_i(s_i+t)\,dt\rightharpoonup0,\qquad f_i\ge-C_0 .
                                                                    \tag{6}
$$
于是 (2) 换为 $f_i$ 已有结论。确实加 $C_0$ 后测度非负，极限为常数密度，分布函数在紧窗上一致收敛。

[单肩误差](../modular/solo.md#误差)用 $\mathcal U_\lambda$ 表示，区别于实角双肩势。对 $\lambda/\epsilon_i$ 留在正紧区间，有
$$
                  \int_{I_i}\mathcal U_\lambda(t)\,dt=o(1) .         \tag{7}
$$
用[单肩原始函数 (1)](../modular/variation.md#单个开角)，取固定平滑非负截断函数在 $I_i$ 上等于一。导数项分部积分，按[单位臂的上界 (7)](local.md#在一张固定表内吸收双臂误差)只付 $O(\lambda^{2/3})$。局部幂权项只付 $O(\lambda^{1/12-p})$，而 $V_*$ 一致有界。剩余远处读数的角权是 $\lambda\mathbf1_{\theta\ge\lambda/128}/\theta$，逐角不超过常数乘 $c_{\epsilon_i}(\theta)$，故由 (5) 的 $Z$ 项趋零。以上估计在所述角比上均一致。

由[单半径下界 (3)](../modular/angle.md#半径方向)，
$$
   \mathcal G_b(t)\ge
      \int_{b/2}^{\pi/2}J_\infty(e^t,\theta)\,d\theta
                            -(1+b)X(t)-4\mathcal U_{2b}(t) .
$$
第一项下界取 $F_{v_i}$ 减去硬截角损失。由[实际删角 (8)](local.md#真实割线少掉的小角)，只要 $b\le C\epsilon_i$ 其局部积分损失趋零。该处证明允许固定倍数，因为只用 $v_i\ge c' b^{1/16}$。结合 (7) 得
$$
       \sup_{c\epsilon_i\le b\le C\epsilon_i}
            \int_{I_i}(\mathcal G_b-f_i)_-\,dt\longrightarrow0 .     \tag{8}
$$

## 取回每一个角

先取幂平均
$$
          \overline{\mathcal G}_i(t)=\int_0^1 p z^{p-1}
                                           \mathcal G_{\epsilon_i z}(t)\,dz .
$$
这里横线只表示角平均。按[半径方向 (4)](../modular/angle.md#半径方向)，
$$
       \partial_t M(t,\epsilon_i)=\frac\pi2[\Sigma\overline{\mathcal G}_i]_t
                                                  +\pi W(t,\epsilon_i).
$$
与 (1)、(5) 相减，$\int_{I_i}[\Sigma(\overline{\mathcal G}_i-f_i)]_t\,dt\to0$。由[径向次序 (5)](slide.md#半径方向的次序)，平均项逐角均有 $\mathcal G_{\epsilon_i}$ 作下界。故按 (8) 其负部在任意紧窗的积分趋零。用非负量的标签平均取回单个半径，有
$$
                    \int_{I_i}|\overline{\mathcal G}_i-f_i|\,dt
                                                    \longrightarrow0 .
$$
上述次序在幂积分中只需按 Fubini 使用。对 $b\ge c\epsilon_i$ 且 $0<c<1$，角度不超过 $c\epsilon_i$ 的质量为 $c^p$，所以
$$
      c^p(\mathcal G_b-f_i)_+
           \le |\overline{\mathcal G}_i-f_i|
                                     +(\mathcal G_{\epsilon_i}-f_i)_- .
$$
结合 (8)、(6) 即得 (2)。还得到了 $\mathcal G_b-f_i$ 的局部绝对积分趋零，一致于正紧区间内的角比。

## 两半径和作功

$W_b(R,r)$ 随第二半径不增。标签中的较大半径作为第一半径时，至少读到它自身的等半径作功。由 (5) 及角密度在 $[c,C]\subset(0,1)$ 上有正下界，得到 (4) 中用 $\int_{I_i}W_b(e^t,e^t)\,dt$ 代替内层积分的结论。由[双肩作功比较 (1)](../selection/near.md#一阶矩与作功)的证明，在任意区间 $J$ 内有
$$
        \int_J W_b(e^t,e^{\inf J})\,dt
                            \le2\int_J W_b(e^t,e^t)\,dt .
$$
具体地，从 $M_b/\pi$ 扣去两份 $\mathcal G_b/2$ 的原始函数，所得两偏导均为对应的 $W_b$，水平走一步的增量至多为整条对角的增量。故有 (4)。同号作功直接用 (2) 与[分角平均 (8)、(9)](slide.md#从分角平均换成单一开角)，不需角度积分。

取足够大的固定窗口覆盖标签和时间核的支撑。沿两条坐标线对 $M_b$ 用[单半径变分 (1)](../modular/fillet.md#公式)，由 (2)、(4) 知它在该窗的振幅按 $db/\epsilon_i$ 的平均趋零。另一方面，对任意固定 $[c,C]\subset(0,1)$，
$$
   \int_{c\epsilon_i}^{C\epsilon_i}
            |[M_b(e^x,e^y)]_{s_i}-m_i|\,\frac{db}{\epsilon_i}
                                       \longrightarrow0.            \tag{9}
$$
为说明这一点，先用 (5) 的 $A$ 得到 $t$ 平均版本。设 $V_t(b)=[M_b(e^x,e^y)]_t$，随 $b$ 不减，则
$$
       \int_0^1p z^{p-1}|V_t(\epsilon_i z)-M(t,\epsilon_i)|\,dz
           \le 2[V_t(\epsilon_i)-M(t,\epsilon_i)]=2A(t,\epsilon_i)/p .
$$
再用 (1) 移到 $m_i$，并在 $t\in s_i+[-1,1]$ 上平均。由刚证的振幅估计，在已增大以包括全部位移的窗口内，每只标签都可移回 $s_i$，从而有 (9)。同样可把 (9) 的绝对值改为对 $x,y\in I_i$ 取上确界的绝对差。开角单调再在给定正紧区间两侧各留一小段，故此差在角比的任意正紧子区间上一致趋零，只要其上端小于一。最后 $M_b\le U_b\le 2M_{2b}-M_b$，即得 (3)。

## 平静窗内的同号力

若 $\log r,\log X$ 都在 $I_i$ 内，$r<X$，则由[滑动接点 (1)、(6)](slide.md#从分角平均换成单一开角)，
$$
       (X-r)F^+_{b,b}(r,X)
           =\frac{D_*(X)-D_*(r)}{2\pi}+o(1) .                       \tag{10}
$$
这里 $b/\epsilon_i$ 可在任意固定正紧区间内，同时对所述两个半径一致。只须 (2) 消去各固定倍数的径向项，(9) 式的[相邻角差上盖](slide.md#每个固定窗的统一上盖)控制几何尾。对相等半径另有
$$
   \sup_{u,v\in I_i}
      \left|\int_u^v [e^t F^+_{b,b}(e^t,e^t)-g(t)/2]\,dt\right|
                                              \longrightarrow0 .    \tag{11}
$$
确实[单一开角的比较 (6)](slide.md#从分角平均换成单一开角)先在力的角变量上作比较，未用到半径。将其不含 $X-r$ 的证明直接用于对角，再乘 $e^t$ 积分，用[径向次序 (5)](slide.md#半径方向的次序)把相邻角的 $\Phi$ 差换成 $\mathcal G$ 差即可。以上各步都没有假设 $g$ 的窗积分趋零。
