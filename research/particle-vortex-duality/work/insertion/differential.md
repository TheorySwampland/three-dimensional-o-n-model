# 空间变场下的真实横核与四阶亏损

**有限图推导，待复核。** 在[单点角响应](port.md)同一图中，横轴 $Y$ 的耦合可强于纵轴 $X$。改用每点不同的半平面变换，外场随位置改变后，横向响应可以保留任意弱端的单位。式 (3) 用一个四阶量同时控制所有位置的一阶导数平方和。

## 非线性比较

$h$ 为原有任意实纵场，$u$ 为任意实增量。$v\ge0$ 是横向测试，暂令 $\operatorname{supp}u\subseteq\{v>0\}$，外端 $x$ 是一个格点或任意非负权。写
$$
       k=K_h(x,v),\qquad
       \kappa=\langle Y_xY_v^3\rangle_h-3k K_h(v,v),\qquad
       b=-\kappa/(6k),\qquad k>0 .
$$
则 $b\ge0$，并且
$$
 \boxed{\qquad
    \sqrt{K_h(x,v)}
           \le\sqrt{K_{h+u}(x,v)}
                    +\sqrt{b\, K_{h+u}(x,u^2/v)} .
       \qquad}                                                     \tag{1}
$$
除法逐点进行，$0/0=0$。若 $u=s v$，得任意 $s\in\mathbb R$ 下的相对估计
$$
               K_{h+s v}(x,v)
                      \ge \frac{K_h(x,v)}{(1+|s|\sqrt b)^2}.
                                                                    \tag{2}
$$
允许纵场反向。外端读数取固定非负权时，用这些权计算 $k,\kappa$，无需对各点 $b$ 取上确界。

**证明。** 对 $t>0$，在 $X_h+tY_v$ 下写 $a=\langle Y_x\rangle,\ c=\langle X_x\rangle$。取 $z$ 在右半平面。对 $v_i>0$ 令
$$
        d_i=\frac{u_i}{t v_i},\qquad
        f_i^\pm(z)=t v_i \frac{z\pm\mathrm i d_i}{1\pm\mathrm i d_i z}.
$$
其余 $f_i^\pm=0$。给原作用补上
$$
     \tfrac12\sum_i\left[f_i^-(z)e^{\mathrm i\theta_i}
                          +f_i^+(z)e^{-\mathrm i\theta_i}\right].
$$
每个非零 $f_i^\pm$ 在右半平面实部严格正。令 $M(z)$ 为 $Y_x+\mathrm iX_x$ 的归一平均。按[两源稳定](port.md#单个位置的角响应)，$\Re M\ge0$，且
$$
 \begin{aligned}
  M(1)&=a+\mathrm i c,\qquad M(0)=\mathrm i m_{h+u}(x),\\
  M'(0)&=K_{h+u}(x,t v+u^2/(t v)).
 \end{aligned}
$$
把 Schwarz–Pick 用于 $1$ 和由右趋向零的点，
$$
                a^2+|c-m_{h+u}(x)|^2
                       \le a\,K_{h+u}(x,t v+u^2/(t v)).             \tag{*}
$$

另一方面 $a/t$ 是 $t^2$ 的 Stieltjes 变换，总质量 $k$，归一一阶矩为 $b$。这正是[线场的一阶矩 (2)](../../../ising-to-o-n/work/xy-cft/channel/filament.md#一枚外腿的相对误差)的稳定性步骤。为说明任意符号 $h$ 和二次项，两个荷源取 $(t v_i\mp \mathrm i h_i)/2$，强轴作用的所有二阶偏导系数非负。有限 Bessel 截断中 $a$ 关于 $t$ 是正实部的奇实有理函数，常数项的分母在充分大截断时非零。故 $a/t$ 只有非负常数及非负权的 $1/(1+t^2 y)$，$y>0$。局部一致收敛且原点邻域无极点，支撑可取统一有界。取极限后比较零处前两项即得表示。由 Jensen，
$$
       K_h(x,v)/(1+t^2 b)\le a/t
                  \le K_{h+u}(x,v)+t^{-2}K_{h+u}(x,u^2/v).
$$
对右边乘 $1+t^2 b$ 后取 $t>0$ 的下确界即得 (1)。

## 全部空间导数

记 $\partial_i$ 为对 $h_i$ 的实偏导。由 (1)，
$$
 \boxed{\qquad
       \sum_{i:\,v_i>0} v_i\,
               \frac{(\partial_i K_h(x,v))^2}{K_h(x,i)}
                  \le -\frac23\kappa .
       \qquad}                                                       \tag{3}
$$
对 $K_h(x,i)=0$ 的项取零。确实先把 $u$ 换成 $\pm\epsilon u$，取一阶有
$$
     |D_u k|^2\le 4 k b\,K_h(x,u^2/v).
$$
若某分母为零，沿该处的偏导必为零。再对任意实 $u$ 取对偶即证。还有带纵向协方差的版本，记
$$
       c_2=\tfrac12\operatorname{Cov}_h(X_x,Y_v^2),\qquad
       L_x(u)=\operatorname{Cov}_h(X_x,X_u).
$$
在 (*) 中把 $u$ 改为 $t^2 u$，则
$$
      \boxed{\quad
           (c_2-L_x(u))^2
                  \le k\big(k b+D_u k+ K_h(x,u^2/v)\big).
       \quad}                                                       \tag{4}
$$
因为 $a=t k-t^3 k b+O(t^5)$，$c=m_h(x)+t^2c_2+O(t^4)$，比较 $t^4$ 系数即得。(4) 说明在四阶亏损中，$c_2$ 并非可以不付代价的独立项。

在 $h\ge0$ 时，由[三标签直径估计](../../../ising-to-o-n/work/xy-cft/channel/filament.md#一枚外腿的相对误差)，上文的 $b\le\mathfrak b/2$，$\mathfrak b$ 按[软线响应](port.md#一条软线的对齐响应)用 $v$ 计算。三维 $\beta_\chi$ 任意有限自由子图，允许预先削弱，取非零全格距磁极限。若 $v$ 在尺度 $D$ 为总量至多一且每个半径 $l$ 盒权至多 $C(l/D)^d$ 的权，$d>\Delta$，则 $b\lesssim a_D^2$。特别任意 $|u|\le L v/a_D$ 都有
$$
             K_{h+u}(x,v)\ge (1+C L)^{-2} K_h(x,v).
$$
这只要求原场非负，增量可带符号，$C$ 与远端和 $L$ 无关。即使 $K_0(v,v)/a_D^2$ 无界，也保留这一结论。若应用在任意符号的原场下，则须使用 (1) 的实际 $b$，这里没有另给它空间一致的上盖。

## 给定实际到达的场组

回到普通各向同性图。令 $h=w+v$，$w,v\ge0$，在 $x$ 到第 $v$ 组的真实有序臂上以 $k=K_h(x,v)>0$ 归一。记全图两组曲率 $T=K_h(w,v)$，抽臂后的余图曲率 $T_p$。置
$$
        \alpha=-D_v\log K_h(x,v),\qquad
        \ell=\mathbb E_{x\to v}(T-T_p).
$$
$D_v$ 仍只改场，不改读数。区别于此，把 $A(v)=K_{w+v}(x,v)$ 的两处 $v$ 都改变，置
$$
           \nu_i=v_i K_h(x,i)/k,\qquad
           r_i=\frac{\partial_{v_i}A(v)}{K_h(x,i)}
                    \quad(\nu_i>0).
$$
则
$$
    \boxed{\qquad
       0\le r_i\le1,\quad \sum_i\nu_i r_i=1-\alpha,\qquad
       2b=\alpha-\ell,\qquad
       \sum_i \nu_i r_i^2\le1-2\ell .
       \qquad}                                                     \tag{5}
$$
特别有 $\ell\le\alpha-\alpha^2/2$。在 (2) 中可以直接代入 $b=(\alpha-\ell)/2$，所以这份实际删臂损失与外场强度导数的差还控制随后的有限增量。

确实 $A(v)=m_{w+v}(x)-K_{w+v}(x,w)$ 随各 $v_i$ 递增，横核本身沿纵场下降，给 $r_i$ 的范围。加入 $tY_v$，令 $c=(1+t^2)^{-1/2}$，$h_t=w+v/c$。在实色开路上从 $Y_x$ 接到旋转后的第 $v$ 组，其末端横分量为 $t v$。其余场路分别读两组相对余弦为 $c$ 的因子。用[单臂删除律 (1)](../../../ising-to-o-n/work/xy-cft/pressure/deletion.md#两端角与删路)的 $G(c)$ 记角配分比，计算它与 $G_p(c)$ 时两组强度取 $w,v/c$。于是
$$
       \frac{\langle Y_x\rangle_{h;t v}}t
           =\int \frac{G_p(c)}{G(c)}\,d\mu_{xv,h_t}
           = k+\tfrac12 t^2\big(D_v k+k\ell\big)+O(t^4).
$$
第二个等号可直接在固定图展开。$c=1$ 时分式对任意两组强度都为一，角方向的导数为 $T_p-T$。有限场邻域内的有标开路级数可由逐项增大强度后的级数支配，故展开保留余项。与 $a/t=k-t^2 k b+O(t^4)$ 比较得中式。最后 (3) 左侧除以 $k$ 为 $\sum_i\nu_i(1-r_i)^2$，右侧为 $4b$，即得末式。

当 $x=w$ 时，$\ell T$ 正是[一次删除的方差差额](../../../ising-to-o-n/work/xy-cft/arm/angle.md#指数尾与均值)，即 $T-\operatorname{Var}N$，$N$ 为真正贯穿数。此时 (5) 的末式也可由[两端角的逐根微分](../../../ising-to-o-n/work/xy-cft/pressure/rootflow.md#单个位置的场导数)按端点作 Cauchy 得到。上述版本另允许任意外端 $x$，不要求其取 $w$ 的权。
