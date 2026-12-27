# 一个局部四点亏损控制任意固定荷的相对误差

**研究推导，待复核。** 取任意有限图的零场铁磁单位球面，固定 $N\ge3$，允许各点有确定半径，吸收入相互作用和外腿。沿用[局部四次亏损](../../../../phase-diagram/work/fieldpower/pole.md#窗的比较)的规范。$X,Y$ 为两根实轴，$z=X+\mathrm iY$，没有 $\sqrt2$。对任意非负实窗 $f,w$ 写
$$
          L_f=\langle z_f\bar z_w\rangle>0,\qquad
          V_f=\langle |z_f|^2\rangle,\qquad
          d_{f|w}=V_w-\frac{\langle z_f z_w\bar z_w^2\rangle}{2L_f}.
$$
上述窗比较在 $V_f d_{f|w}\ll L_f^2$ 时给二荷的同阶下界。这里在这个范围内把常数提高到一，并去掉荷数限制。

## 结论

对每个整数 $p\ge1$，
$$
 \boxed{\quad
    0\le1-\frac{\langle z_f^p\bar z_w^p\rangle}{p!\,L_f^p}
          \le C_p\left(\frac{V_f d_{f|w}}{L_f^2}\right)^{1/3}.
       \quad}                                                       \tag{1}
$$
更一般地，对 $p$ 枚非负窗 $f_l$ 及任意 $t>0$，
$$
   0\le1-\frac{\langle z_{f_1}\cdots z_{f_p}\bar z_w^p\rangle}
                         {p!\prod_l L_{f_l}}
       \le C_p \max_l\left(t d_{f_l|w}
                      +\frac{\sqrt{V_{f_l}}}{\sqrt t\, L_{f_l}}\right).
                                                                    \tag{2}
$$
取所有窗相同后平衡两项给 (1)。各窗可任意弱。证明不需要给定振幅后的序，也不使用 Wick 反设。

## 先把实场下的整根向量定住

用下标 $t$ 表按 $e^{2\sqrt t X_w}$ 倾斜。固定 $f$，记 $m=\sqrt t\,L_f,\ \sigma=\sqrt{V_f}$。由[一根腿的根测度 (3)](../../../../phase-diagram/work/fieldpower/pole.md#窗的比较)，
$$
          \frac{m}{1+t d_{f|w}}\le\langle X_f\rangle_t\le m .
                                                                    \tag{3}
$$
对 $s\ge0$ 和任意实角 $\theta$，
$$
 \left\langle e^{s(X_f\cos\theta+Y_f\sin\theta)}\right\rangle_t
       \le\langle e^{s X_f}\rangle_t
       \le \exp(ms+\sigma^2s^2/4).                                 \tag{4}
$$
第一步将两列平面源按 $z,\bar z$ 展开，矩系数非负，把新增角度的相位取模即可。第二步对附加场 $u X_f$ 求导，[同号源的一阶界 (2)](../spur/field.md)或 (3) 的上界用于总场给出导数至多 $m+uV_f/2$，从零积分到 $s$。这里用到的是从已有场开始的对数比值。

设 $R=|z_f+m|$。取 $s=1/\sigma$，将 (4) 乘 $e^{s m\cos\theta}$ 后按均匀角积分，有
$$
          \langle I_0(R/\sigma)\rangle_t
                      \le I_0(m/\sigma)\, e^{m/\sigma+1/4}.
$$
由角积分和 $1-\cos\theta\asymp\theta^2$ 于 $[-\pi,\pi]$，$I_0(v)\asymp e^v/\sqrt{1+v}$ 于非负半轴，且 $I_0$ 递增。因此
$$
         \Pr_t(R>2m+a\sigma)\le C\sqrt{1+a}\,e^{-a}
                                                   \quad(a\ge0).     \tag{5}
$$
把圆心移到 $-m$ 使两份角积分的平方根因子相抵，且有
$$
  \langle |z_f-m|^2\rangle_t
       =\langle R^2\rangle_t-4m\langle X_f\rangle_t
       \le C(m\sigma+\sigma^2)+4m^2 t\,d_{f|w}.
$$
当 $m\ge\sigma$，在 $R\le3m$ 用 $|z_f-m|\le5m$，补集用 (5)。于是对每个固定 $k\ge2$，
$$
        \left\langle |z_f/m-1|^k\right\rangle_t
                  \le C_k\left(\sigma/m+t\,d_{f|w}\right).           \tag{6}
$$
把 $Y$ 换成其余任一轴均成立。一次项的均值由 (3) 及横轴的反号对称控制。

## 同号端撤场

由[同号荷的逐项上界](../duplicate/charged.md#放大与撤场)和[单侧荷源](../../phase-diagram/charge.md)，
$$
   0\le t^{-p/2}\left\langle \prod_l z_{f_l}\right\rangle_t
      \le \frac{\langle \prod_l z_{f_l}\bar z_w^p\rangle}{p!}
      \le\prod_l L_{f_l}.
$$
为说明分量数的范围，在 $P(v)=\langle\exp(v z_w+\bar z_w)\rangle$ 上依次加正标签，固定非负反号源用[实稳定逼近](../../continuity/cone-source.md#平面荷的逼近系数)。每个相邻商在 $v\ge0$ 非负且不增，故累积的商至多为在 $v=0$ 时的值。这用到了带标签的同号导数，允许每根窗不同及标签重合。整体转动选出同次项后 $v=t$ 就是左侧。在 $v=0$ 将各个标签逐一放回空表上作比较，得最后一个不等式。该推导适用于所有固定有限 $N\ge3$。

若 (2) 右边的最大量至少一，结论已得。否则各窗均有 $m_l\ge\sigma_l$。将 $\prod_l z_{f_l}/m_l$ 展开为常数一与误差的乘积。对恰取一枚误差的项用 (3)，恰取 $k\ge2$ 枚的项用 Hölder 和 (6)。其和的均值与一的差即由 (2) 右侧控制。现在用刚才的撤场不等式即可。

## 只取一个局部窗的极限

若 $V_f d_{f|w}/L_f^2\to0$，则还能取 $t$ 使 $t d_{f|w}\to0$ 而 $V_f/(tL_f^2)\to0$。归一后沿场方向的整根 $f$ 向量趋于单位向量，在所有固定阶平均范数成立。若只用无场 Cauchy
$d_{f|w}\le\sqrt{V_w d_{w|w}}$，由此只能在平方根亏损的范围取窗。在[空间分组](span.md)中不必作这次 Cauchy。
