# 两条普通桥的相交对任意次线性平移的平均稳定性

**研究推导，待复核。** 三维最近邻自由 XY，零场取 $\beta_\chi$。沿用[多点近接](pack.md)的 $G,X_R,a_R,K,Y_R$、独立两桥乘积 $P$、同图指定配对 $Q$、端窗 $f=\mathbf1_{Q_R}/(R^3\sqrt{a_R})$ 及 $J(v)=|D_1\cap(D_2+v)|$。取[非高斯且有荷比历史的纪录 (1)](../virial/slope.md)中 $j\in\mathcal E,\ R=2^j$，$b_R=\sqrt{K(Re_1)},\ d_R=b_R/a_R$。存在 $\sigma>0$，使对每个 $v,w\in Q_R,\ m\ge0$，
$$
 \boxed{\begin{aligned}
       \int J(v-w)\,dQ
              &\lesssim R^3 b_R^2
                    \left(\frac{1+|v-w|}{R}\right)^\sigma,\\
       \int \mathbf1_{\{J(w)\le m\}}J(v)\,dP
              &\lesssim e^{Cm}R^3 b_R^2
                    \left(\frac{1+|v-w|}{R}\right)^\sigma .
 \end{aligned}}                                                     \tag{1}
$$
这里及以下用最大范数。与固定一个小幂窗内[全部平移同时控制](../drift/multiplicity.md#三维中全部小平移的不同交点)相比，(1) 对位移差远大于该幂窗仍有用，但按每对位移分别估计。

特别，若 $Y_R=R^{o(1)}$，则每个固定 $0<\epsilon<1$ 有 $\eta>0$，对 $|v-w|\le R^{1-\epsilon}$，
$$
        P\{J(v)>0,\ J(w)\le \eta\log R\}\lesssim R^{-\eta}.           \tag{2}
$$
这在通过四点下界给出 $P\{J(0)>0\}\gtrsim1$ 的同一组纪录上成立。取 $v=0$ 并在 $Q_{\lfloor R^{1-\epsilon}\rfloor}$ 内平均 $w$，即知除幂小的相交质量外，该盒内除幂小比例的位移外都有至少 $\eta\log R$ 个不同交点。

## 反号源固定后的同号比

对有限支非负窗 $u$ 写
$$
    P_i(x;u)=\langle z_x^i\bar Z_u^i\rangle,\qquad
    M_{ij}(x,y;u)=
         \langle z_x^i z_y^j\bar Z_u^{i+j}\rangle .
$$
有
$$
       M_{22}(x,y;u)
         \le 3\,P_2(x;u)P_2(y;u)
                  \frac{M_{11}(x,y;u)}{P_1(x;u)P_1(y;u)}.           \tag{3}
$$
确实，取 $F(s,t)=\langle\exp(s z_x+t z_y+\bar Z_u)\rangle$。按[两类荷源的稳定逼近 (3)](../../continuity/cone-source.md#两个独立荷源及定向作用)，固定反号源后同号变量是实稳定多项式的局部一致极限，见[钉点同号源 (2)](../../non-gaussianity/reconnect/pin.md#钉点后的同号源)中相同的旋转和特化。故
$$
      c_{ij}=\partial_s^i\partial_t^j F(0,0)=M_{ij}/(i+j)!
$$
满足 $c_{i+1,j+1}c_{ij}\le c_{i+1,j}c_{i,j+1}$，也允许 $x=y$。在 $i,j\in\{0,1\}$ 相乘但保留 $(0,0)$ 的实际比值得
$c_{22}/(c_{20}c_{02})\le c_{11}/(c_{10}c_{01})$，即 (3)。有限盒先做，再取自由态。

## 取一枚中间纪录

以 $h=1+|x-y|\le R$ 记两枚标记的分离尺度。只考虑 $R/h$ 大于充分大固定常数的情形。由[荷比历史](../virial/slope.md)有
$$
 \frac{X_l}{X_R}\lesssim(l/R)^{1+\alpha},\qquad
       \frac{d_R}{B_i/A_i}\lesssim(l/R)^\delta
           \quad (l=2^i\le R),
$$
其中 $A_i,B_i$ 仍是该文的指数 $\rho$ 上包络，允许增大 $\rho$ 的初始选择使 $\rho>3-\alpha/2$。

取 $t\asymp R(h/R)^\theta$ 为不超过右侧的最大二进半径，$\theta>0$ 充分小。在 $l\le t$ 的二进半径中取 $k=2^i$ 使 $X_l/l^{1+\alpha/2}$ 最大。[滑动红外 (1)](../../infrared/scale.md)给 $X_t/X_R\gtrsim(t/R)^2$，故
$$
           (k/R)^{\alpha/2}\gtrsim(t/R)^{1-\alpha/2},
             \qquad h\le k\le R(h/R)^\theta .
$$
由 $k$ 的普通历史及[两向传递 (1)](../winding/record.md#两方向的纪录传递)，$A_i\asymp a_k,\ B_i\asymp b_k$，$R$ 处亦然。故
$$
                    d_R/d_k\lesssim (k/R)^\delta .                 \tag{4}
$$

## 对所有位置作一侧裂腿

令 $u$ 为至多固定数目个 $f$ 的平移之和，窗中心之间的距离任意。允许把各盒半径增到固定倍数。记 $P(z)$ 为[普通无限臂一访](../virial/charge.md#所有尺度)，$\tau(z)=P(z)/G(z)$。对任意 $x$ 一致有
$$
   P_1(x;u)\lesssim\sqrt{a_R},\qquad
   \sum_p u_p P(p-x)\lesssim b_R/\sqrt{a_R},\qquad
   P_2(x;u)\lesssim b_R.                                            \tag{5}
$$
这由该文 (2)–(4) 立即得到，窗离开 $x+Q_{4R}$ 的部分用点态上界即可。下证
$$
                    M_{11}(x,y;u)\lesssim a_R (h/R)^{c},
                         \qquad c>0.                                \tag{6}
$$

先按 $u_p G(p-x)$ 取一根锚腿。以下任一条件不满足时，这种锚腿的总质量至多 $C\sqrt{a_R}(k/R)^{c_1}$，其中 $c_1>0$。
$$
 \begin{gathered}
    |p-x|>32k,\qquad
    G(p-z)\asymp G(p-x)\quad(|z-x|\le 8k),\\
          \max\{\tau(p-x),\tau(p-y)\}\le c_0 d_k .
 \end{gathered}                                                     \tag{7}
$$
$c_0$ 是[裂腿单段 (4)](../pole/split.md#二荷纪录处的一段)中的充分小常数。首项由历史界，末项在前两项成立后用 (5)、(4) 即得。证明中项的统一性，记
$$
 \omega(q)=\max_{|z|\le 8k}|G(q-z)-G(q)|.
$$
在 $l<|q|\le2l,\ l\ge32k$ 上，由[逐坐标单调](../../infrared/scale.md#自由态与两个方向的反射)，
$$
                \sum\omega(q)\lesssim k l^2 a_l .
$$
事实上将 $|q_i|$ 全部增 $8k$ 和全部减 $8k$ 后截到非负，所得两个二点夹住整盒。逐坐标相减。在变化坐标为最大坐标时沿该轴望远镜，其余情形同理，但始终保留一个大坐标。
每条坐标线只需付 $Ck$ 项，每项至多 $C a_l$，证得此界。至 $l\le R$ 的二进和由普通历史控制在 $C(k/R)X_R$；$R\le l\le R(R/k)^{1/2}$ 用滑动红外得 $C(k/R)^{1/2} X_R$。更远的点只用 $G(q)\lesssim (k/R)^{1/2} a_R$，因只需控制不合格的锚腿质量。乘窗密度或总质量，即得中项，相对比较常数可取二。

对同时按 $u_p G(p-y)$ 计的坏腿，前两项的同一证明适用，因 $G(p-y)$ 与 $G(p-x)$ 的差已在 $\omega$ 内。故由复 Wick，去掉不合格的第一锚腿给 $M_{11}$ 的误差 $\lesssim a_R(k/R)^{c_1}$。保留 (7)，以 $p$ 作锚，用[裂腿单段 (4)](../pole/split.md#二荷纪录处的一段)于 $x,y$，对另一腿不加条件，得到
$$
  M_{11}(x,y;u)
         \lesssim a_R(k/R)^{c_1}
                      +[P_2(x;u)+P_2(y;u)]/d_k .
$$
由 (4)、(5) 即得 (6)。

## 两标记的位置和

每给 $x,y$，把原窗放大到包含以这两点为中心的两份同形窗的和 $u$。由正性可在 $M_{22}$ 中如此放大，而 $P_1(x;u),P_1(y;u)\gtrsim\sqrt{a_R}$。从 (3)、(5)、(6) 得
$$
            M_{22}(x,y;f)\lesssim b_R^2(h/R)^c .
$$
在 $h/R$ 不小时，(3) 及 Wick 直接给 $C P_2(x;f)P_2(y;f)$ 的上界。
实际上后一界在所有 $h$ 都有效，在 $|x|\ge LR,\ L\ge 8$ 且 $|x-y|\le2R$ 时，按[全格真四荷求和](../drift/near.md#真四荷的全格和)中的远部二荷估计，至多为 $C (R/|x|)^4 b_R^2$。

由[同图两处切口 (3)](../drift/near.md#近接的两处切口)，固定 $y=x-v+w$ 后
$$
   \int J(v-w)\,dQ
       \lesssim\sum_x M_{22}(x,y;f)
       \lesssim R^3 b_R^2 [L^3(h/R)^c+L^{-1}].
$$
取 $L=8\max\{1,(R/h)^{c/4}\}$ 得 (1) 首行。同一证明适用于固定倍数大窗，且端窗可逐点被该窗支配。把独立两桥的第二条平移 $w$，端腿由大窗支付，$J(w)$ 是新图的共同访问点数。利用[固定访问集 (3)](../drift/multiplicity.md#对两个访问集直接比较)切换到同图，即证 (1) 次行。由于 $R^3 b_R^2\lesssim Y_R$，取 $m=\eta\log R$ 即得 (2)。此处尚未将位移差与 $R$ 的比固定时的上界化为小量。
