# 对称速度方程控制速度模的二阶差与归一斜率

**原格推导，待复核。** C143 用 [C137](hull.md#时间权) 的 $\ell,t_i,w_i,m_i$，$s_i$ 如 [C139](epoch.md#结论)，是到两端的步数。写 $s(t)$ 为相应的实时间分段线性版本。$V=V(t)$、$D=D_*(t)$ 如[对称矩阵方程](../extended/codazzi.md#结论)，$v=|V|$，$v_i=v(t_i)$。$w_i$ 包含全局包络和格长尾。所问实际段有充分的固定端点余量。记 $\mathrm{tail}_i=O(e^{-c m_i^{c'}})$，$c,c'>0$ 可变。因 $m_i\ge c s_i^\xi$，此项可按 $C_P s_i^{-P}$ 计，$P$ 任意预定。

## 两份估计

在 $v>0$ 处记
$$
             u=V/v,\qquad p=-\langle u,D u\rangle,\qquad
                    \Lambda=\|D u\|^2 .
$$
$v=0$ 处把三者设为零。固定 $P>6$，$\tau(t)=s(t)^{-P}$，$h(t)$ 为 [C141](smooth.md#结论) 的全纯正向读数向量。置
$$
          A(t)=|h(t)|^2+\tau(t),\qquad
            \omega=\frac{v}{v+A},\qquad K(t)=\omega p .
$$
$\Delta$ 取报告步长，$\Delta_-v_i=v_i-v_{i-1}$。则在充分小邻域有
$$
 \boxed{\begin{aligned}
   |\Delta_- v_i|+|\Delta v_i|
            &\le C\big(v_i\sqrt{\Lambda_i}+w_i^2\big)+\mathrm{tail}_i,\\
   \Delta\Delta_-v_i&\ge c v_i\Lambda_i-Cw_i^2-\mathrm{tail}_i,\\
   K_{i+1}-K_i&\ge-C w_i-C s_i^{-2},
                       \qquad K_i=K(t_i).
 \end{aligned}}                                                       \tag{1}
$$
$\Lambda_i=\Lambda(t_i)$。且给任意 $\lambda>0$，可取充分小的 $\epsilon_0>0$ 使在满足
$$
     i\text{ 为第二种内点},\qquad
     s_i^{-P/2}\le w_i\le\epsilon_0 |e_i|^2,\qquad
                         \sqrt{\Lambda_i}\ge\lambda |e_i|
                                                                    \tag{2}
$$
时有
$$
                \boxed{\qquad
                   K_{i+1}-K_i\ge c_\lambda w_i-C s_i^{-2}.
                       \qquad}                                      \tag{3}
$$
对距两端有固定步数的小段若坐标未定义，可把 $\Delta_- v_i$ 和 $K_i$ 置零，只用含 $\mathrm{tail}_i$ 和 $s_i^{-2}$ 的粗界。此处 $\epsilon_0$ 可在 $\lambda$ 和固定几何以后取得。

## 速度模的二阶差

在 $[t_{i-1},t_{i+1}]$ 有 $V'=-DV+E$，$\|E\|\le C(w_i^2+\mathrm{tail}_i)$，$\|D'\|\le C(w_i+\mathrm{tail}_i)$。若 $w_i$ 不超过某个稍大指数尾，前两行均只需粗估计。否则由 $v+\sigma\asymp H_\nu+\sigma$ 及包络可比，$v\asymp w_i$ 且整个固定步内有
$$
     v'=pv+O(w_i^2),\qquad
        u'=-D u-pu+O(w_i),\qquad
          p'=2(\Lambda-p^2)+O(w_i).
$$
这些式子仅需几乎处处成立，采用实际对称矩阵。特别
$$
                         (pv)'=(2\Lambda-p^2)v+O(w_i^2)
                                             \ge v\Lambda-C w_i^2.
$$
在固定步内，因 $|u'|\le2|D u|+C w_i$、$\sup\|D\|=o(1)$，对 $D u$ 作差得
$$
          |D(t)u(t)-D_i u_i|\le o(1)\sqrt{\Lambda_i}+C w_i .
                                                                    \tag{4}
$$
具体先以右侧第一项的 $\sqrt{\Lambda_i}$ 换成区间上确界，再吸收即可。故 $v\Lambda$ 在此处至少为 $c v_i\Lambda_i-C w_i^3$。对 $v'=p v+O(w_i^2)$ 积分给第一行，两个相邻步之差为 $(pv)'$ 对三角权 $(\ell-|t-t_i|)_+$ 的积分加 $O(w_i^2)$。由此得第二行，未对误差 $E$ 求导。

## 速度比活动平方更小时的斜率

$K=-\langle V,DV\rangle/(v(v+A))$ 在每个有界内段局部绝对连续。确实 $V\mapsto VV^\mathsf T/|V|$ 延至零仍 Lipschitz，$A$ 在该段有正下界。在 $v>0$ 处令 $w=H_\nu+\sigma$。按上段计算保留 $v$ 可能小时的除数，得到
$$
 \begin{aligned}
    p'&=2(\Lambda-p^2)+O(w+w^2/v),\quad
                  v'=pv+O(w^2),\\
    K'&=2\omega(\Lambda-p^2)+\omega(1-\omega)p^2
                -p\,\frac{v A'}{(v+A)^2}
                  +O\!\left(\omega w+\frac{w^2}{v+A}\right).
 \end{aligned}
$$
用 $|h'|\le C w$、$|\tau'|\le C_P\tau/s$。关于 $A'$ 的项可用 $\frac12\omega(1-\omega)p^2$ 及
$$
                      C\frac{v w^2}{(v+A)^2}
                          +C_P\frac{v\tau}{(v+A)^2 s^2}
$$
支付。又 $w\le C(v+\mathrm{tail})$，$\tau\ge s^{-P}$，所有 $\mathrm{tail}$ 损失可用 $C_Ps^{-2}$。因此
$$
               K'\ge c\,\omega(1-\omega)\Lambda
                            - C\frac{v^2}{v+A}-C_P s^{-2}.         \tag{5}
$$
零水平集上 $K'=0$ 几乎处处，也满足 (5)。直接积分即得 (1) 末行。

在 (2) 的整一步有 $v\asymp w_i$，$|h(t)|\asymp |e_i|$，因为 [C139 (2)](epoch.md#正向行给沿途的共同标尺) 及 $w_i=o(|e_i|)$。还有 $\tau=O(w_i^2)$。取 $\epsilon_0$ 小，$\omega\asymp w_i/|e_i|^2$，$1-\omega\ge1/2$。由 (4) 有 $\sqrt{\Lambda}\ge\lambda |e_i|/2$。故 (5) 的第一项至少为 $c'\lambda^2 w_i$，第二项损失至多 $C\epsilon_0 w_i$，即证 (3)。
