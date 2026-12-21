# 从远目标交换，保留完整的近窗分母

**研究推导，待复核。** 在[任意阶相对矩的全尺度平滑版](envelope.md)的条件下，取相同的
$$
        a_l=X_l/l^3,\qquad B(l)=\max_{1\le i\le l}(i/l)^\rho b_i,
        \qquad m(l)=l^3 B(l),\qquad 3/2<\rho<3.
$$
特别地，$D$ 是边长 $r$ 的胞，$w\notin D$，$0\le J\le\beta_\chi$ 且
$F_{xy}=G^J_{xy}\ge cG(x-y)$ 对 $x,y\in D$ 成立。$h(E)=\sum_{z\in E}F_{wz}$。
对 $\operatorname{dist}(t,D)\ge s\ge4r$ 以及任意固定实数 $p\ge1$，
$$
 \boxed{\qquad
       \int T_D^p\,d\mu^J_{wt}
               \le C_p\frac{a_s}{X_r}\,h(D)\,m(r)^p .
       \qquad}                                                       \tag{1}
$$
不要求 W、上纪录或排除纯接触。这里把[该页 (1)](envelope.md)中远目标的分母 $r^3g_r$ 加强到 $X_r$，不再需要轴值与平均值可比。以下用到该页已得的近端任意阶估计。两个外端允许重合。

## 近端带任意符号的二荷

取边长 $d$ 的子胞 $E\subset D$，取 $l\asymp d/L$，$L$ 为固定大常数。对 $j\ge0$，星号限制 $x_1,\ldots,x_j\in E$ 互距至少 $l$。对任意 $\epsilon,\sigma_i\in\{-1,1\}$ 有
$$
    \sum_{z\in E}\sum_{x_1,\ldots,x_j}^{*}
          C_J\left(-w+\epsilon z+2\sum_i \sigma_i x_i\right)
            \lesssim_{j,L} h(E)\,m(d)^j .                           \tag{2}
$$
此处 $C_J$ 表示单位圆自旋的 Fourier 矩，$z$ 距任何标记均不受限制。

令 $U_x=\cos(2\theta_x)$，$Y_x=\cos\theta_x$。由 Fourier 展开非负，单项不超过 $2^{j+2}\langle Y_wY_z\prod_i U_{x_i}\rangle_J$。按[有限端的剩余真空](../../embedding/association/harmonic-bridge.md#保留两根普通腿)，后一个期望的两倍是对 $\mu^J_{wz}$ 积分
$$
        \left\langle\prod_i(T_{x_i}+p_{x_i}^2 U'_{x_i})
                                          \right\rangle_{pJp},
               \qquad p_x=\sqrt{1-T_x}.
$$
这里 $\mu^J_{wz}$ 的质量是 $F_{wz}$。任取 $q$ 个位置用 $U'$ 的项，把这份真空的 Fourier 矩按 Ginibre 恢复到全格。由[固定轴距的二荷估计](envelope.md#固定轴距代替壳平均)中不带普通端的归纳，上界为 $C_j B(l)^q$。这些位置的求和至多付 $d^{3q}$，其余位置放开分离条件付 $T_E^{j-q}$。用[近端矩 (1)](envelope.md)及 $d^3B(l)\lesssim_L m(d)$ 即得 (2)。零次矩直接用总质量。

## 远端的交换

取奇数 $j\ge1$，$\sum_i\sigma_i=1$，令 $I=\{i:\sigma_i=1\}$，$k=|I|$，
$$
       P=2\sum_i\sigma_i x_i-w-t,\qquad
       Q=\sum_{i\in I}(x_i-y_i).
$$
各 $y_i$ 独立在 $E\cap(x_i+Q_{\lfloor l/32\rfloor})$ 中求和。暂取 $l$ 足够大，可去掉该中心本身。则
$$
                   \sum_{(y_i)} C_J(Q)\gtrsim_j X_l^k.              \tag{3}
$$
确实每个偶极至少为 $cG(x_i-y_i)$，且求和后至少 $c' X_l$，因为交集中有一完整八分体。不同偶极间的普通二点至多为任一本地 $G(x_i-y_i)$，由[轴值的两边夹逼 (3)](../../infrared/scale.md)。对任意子组及任意偶极方向，用复 Wick 上界得到至多 $j!$ 乘各本地全格二点之积。再逐次用[双份乘积下界](../../infrared/charged.md#证明)便有 $C_J(Q)\gtrsim_j\prod_i G(x_i-y_i)$，得 (3)。

从差方向的负端 $t$ 做[开迹交换 (3)](../../large-charge/dipole.md#输入和交换)，其可能的正端恰是 $x_i,y_i$，$i\in I$。保持 $w$ 所在的表不变更耦合，得到
$$
 C_J(P)C_J(Q)\le
     \sum_{i\in I}\sum_{\xi\in\{x_i,y_i\}}
                 C_J(P+t-\xi)\,C_J(Q-t+\xi).                       \tag{4}
$$
若 $w=t$ 取两个标签，只从其中的 $t$ 出发。

* 到 $y_i$ 时，第二表不再含 $y_i$。对其它 $y$ 求和，复 Wick 给 $C_j a_s X_l^{k-1}$。确实 $t$ 的伙伴在 $E$，每个其它负端的求和至多付 $X_d\lesssim_L X_l$。第一表对 $y_i$ 及各标记求和，由 (2) 得 $C_{j,L}h(E)m(d)^j$。
* 到 $x_i$ 时，第一表的 $x_i$ 只剩一枚正端，对它与其它标记求和用 (2) 的 $j-1$ 版，得 $C_{j,L}h(E)m(d)^{j-1}$。第二表有一枚二荷 $2x_i$，对全部 $y$ 求和至多为 $C_{j,L} a_s X_l^{k-1}m(d)$。

说明第二项中的单二荷费用。先把其它普通正端逐一配掉，留到最后的三点有两种。若含 $t$，则由[全格近腿 (1)](../../embedding/association/residence-power.md#结论)，
$$
        \sum_{y\in E}H^J_{ty}(x_i)\lesssim a_s m(d).
$$
其中 $y=x_i$ 的一项直接用 $F_{t x_i}\lesssim a_s$，其余近腿按壳求和用 $\rho<3$。若 $t$ 已与某个普通端配掉，则前面已付一次 $C a_s$，且
$$
        \sum_{y,y'\in E}H^J_{yy'}(x_i)\lesssim X_d m(d).
$$
后一式将两腿按远近分开，近腿求和至多 $C m(d)$。远腿要用 $X_d$，不能将每一壳的 $a$ 直接相加。具体地，若远腿长为 $v$，先对近腿求和至多 $C m(v)$，故两个非零腿合计至多
$$
        C\sum_{v=1}^d v^2 a_v m(v)
        \le C X_d m(d)\sum_{v=1}^d v^{-1}(v/d)^{3-\rho}
        \lesssim X_d m(d).
$$
有零腿的和直接付 $C X_d$。这证明了第二项的费用。

将 (4) 对辅助点和分离标记求和，除以 (3)，得到
$$
             \sum_{x_1,\ldots,x_j}^{*} C_J(P)
                    \lesssim_{j,L}\frac{a_s}{X_d} h(E)m(d)^j .      \tag{5}
$$
若 $l$ 有界，则 $d$ 也有界，直接把全部标记拆为普通腿，$w$ 的伙伴贡献 $h(E)$，$t$ 的伙伴贡献 $C a_s$，同样够用。

## 分格

由[奇数次时间切口 (2)](../../embedding/association/harmonic-bridge.md#保留两根普通腿)，(5) 支付全部分离的实际时间标记。照[相对矩分格](power.md#一访和高阶同时估计)的记号，令 $U_i$ 为第 $i$ 层各子胞 $\int T_E^j\,d\mu^J_{wt}$ 的和，不对 $t$ 求和。先取 $j$ 充分大使 $\alpha=j(3-\rho)-2>0$，再固定 $L$ 充分大。对该层边长 $d$，
$$
       U_i\le C_j U_{i+1}
                      + C_{j,L}\frac{a_s}{X_d}h(D)m(d)^j .
$$
$C_j$ 与 $L$ 无关。由[滑动红外 (1)](../../infrared/scale.md)及平滑定义，
$$
       X_r/X_d\lesssim (r/d)^2,\qquad m(d)/m(r)\le (d/r)^{3-\rho}.
$$
有界底层由 $T_E\le |E|$ 及 $H^J_{wt}(x)\le F_{wx}F_{xt}$ 得 $U_i\le C_{j,L}a_s h(D)$。取 $C_j<L^\alpha$ 后几何求和即为 (1) 的大奇数阶。一次矩可直接取 (5) 的 $j=1$，再与大奇数阶插值，得到所有实数 $p\ge1$。
