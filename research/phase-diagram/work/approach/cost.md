# 允许磁化趋零时场路的熵费用

研究推导，待复核。沿用[真实场路熵](entropy.md)的 $d$ 及[宽度检验](width.md)的记号，$S_0=m/h$ 为各向同性带场图，$S_q=\chi_q$ 为实际图，$a_i=X_i^2+Y_i^2$，另记
$$
                b_0=E_0(Z_0^2-X_0^2)\asymp b .
$$
三、四分量，$h>0,\ q=\gamma-\kappa\ge0$，普通键在正紧段，$h\le1$。有
$$
 \boxed{\quad
      d\le C\big(q b_0+q^2\chi_2(q)\big),\qquad
               \chi_2(q)=\sum_x E_q X_0X_xY_0Y_x.
          \quad}                                                   \tag{1}
$$
关键是把一次项写成实际同温二荷。没有用普通二点的温度单调性。

## 原位的虚拟横轴

以 $\Pi_{00}$ 表两活动标号同点时的开路权，质量 $E_q X_0^2$，$z=\kappa/\gamma$。置
$$
       W=\Pi_{00}z^D,\qquad F=E_q X_0^2-W,\qquad
                         A_q=E_q Z_0^2-W .
$$
四分量下 $W$ 就是第四轴的平方均值。三分量无须加入真实轴。$A_q\ge0$，因为 $Z_0$ 两标签互接的部分就是 $W$，余项各接一个场端。由单位球面及活动两轴同强，
$$
       1=N E_q X_0^2-(N-2)F+A_q,\qquad
     \frac N2(E_q a_0-E_0 a_0)=b_0-A_q+(N-2)F .
$$
沿 $\Pi_{00}$ 的开路切一步，两个残段在活动平面用两色标记，得
$$
         F\le (1-z)\Pi_{00}D\le C q\chi_2(q) .
$$
末步只把两枚相邻割口标号并在一起，代价如[场路一阶衰减](width.md#一阶衰减的上界)。因此
$$
            0\le E_q a_0-E_0 a_0\le C(b_0+q\chi_2(q)).              \tag{2}
$$

## 把单点变化送到键能

令 $T=P_0\cdot P_{e_1}$。三、四分量的[点对真边响应](../stream/step.md)及[实轴版本](../stream/axis.md)在保留被动场时，按[真响应 (1) 的补充](../stream/cone.md#真响应)仍适用于每一个 $T_{xy}$，该证明中的停步给定的是这两个标号，并未先求和。取 $F=T$，以 $v$ 为所有活动平方的共同单点参数，用两次求导交换即得
$$
     \partial_\gamma E T\le C(\partial_v E T+E T)
                 \le C\big(1+\tfrac13\partial_\gamma E a_0\big).
$$
第二步用了每点有三条无向普通边。积分和 (2) 给
$$
              E_q T-E_0 T\le C(b_0+q\chi_2(q)).
$$
代入[场路熵的上界](entropy.md#结论)即证 (1)，因 $\chi_2(q)$ 有统一正底。该底只需 $x=0$，用有界单点作用即可。

## 一个不依赖二荷包络的参数段

设沿一列参数 $h\downarrow0$，有 $S_q\le 2S_0,\ V\ge S_0^{3/2}$。令
$$
          \theta=b_0/m^2,\quad L_*=6\kappa b/(h m)\asymp S_0\theta,
                \qquad E_* = m^2\theta^2\sqrt{S_0}.
$$
则
$$
      \boxed{\qquad
           \frac d{hm}\le C\left[q L_*+\frac{(q L_*)^2}{E_*}\right] .
                    \qquad}                                       \tag{3}
$$
确实 $p_x\le k_x^2$ 及红外平方和给 $\chi_2(q)\le C\sqrt{S_0}$。在[逐壳估计](shell.md)允许的邻域，(3) 第二项还可乘 $\Theta(u)^2$。又 $b_0\ge m^4$ 由[单点谐波](../disorder/duration.md#从磁化率下降到平均步数)。故若
$$
                 m\ge c h^{1/13},\qquad q L_*\to0 ,
$$
则 $E_*\ge m^6\sqrt{S_0}\ge c'>0$，因而 $d=o(hm)$。这允许磁化随温区位置和场一起趋零。此时三分量的[宽度条件 (4)](width.md)也自动成立，因 $b L_*\asymp E_*\sqrt{S_0}$。

## 端点尺度

在 (3) 右端趋零时，[场路熵式 (4)–(5)](entropy.md#一份未加活动标签的图)给
$$
 \frac1{S_0}\sum_{|x|>R} \Pi_{0x}z^D
           \le C\left( \frac d{hm}+\frac1{R^2hm}\right) .
$$
如果还满足 $q\mathbf E_q D\to0$，可改用未衰减的 $K_q(x)$，只多 $Cq\mathbf E_q D$。特别在[一次切口偏置](bias.md)的中间参数上，若 $m\ge c h^{1/13}$，则
$$
    S_q/S_0\longrightarrow1,\qquad
    \lim_{B\to\infty}\limsup\frac1{S_0}
                \sum_{|x|>B/\sqrt{hm}} K_q(x)=0 .                   \tag{4}
$$
比值用 $S_0\le S_q$、$S_q\mathbf E_q z^D\le S_0$。这里控制的是原路的端点，不含再按步数偏置的端点，这一区别在[窗口检验](window.md)中仍然重要。
