# 全部方向和全部远腿的相对幂降

**研究推导，待复核。** 取[真二荷严格幂降](power.md)的三维最近邻零场自由 XY、$\beta_\chi$。用最大范数，记
$$
 H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle,\qquad
 A(y)=\lim_{|b|\to\infty}H_{0b}(y)/G(b),\qquad t(y)=A(y)/G(y).
$$
无限臂极限见[固定荷与远端](../../xy-threshold/dormant/cone.md)。有 $\epsilon>0$ 使
$$
 \boxed{\qquad
  t(y)\lesssim (1+|y|)^{-\epsilon},\qquad
  \frac{H_{uv}(x)}{G(x-u)G(x-v)}
       \lesssim (1+\min(|x-u|,|x-v|))^{-\epsilon}.
 \qquad}                                                         \tag{1}
$$
这里允许 $u=v$，从而 $K(y)\lesssim (1+|y|)^{-\epsilon}G(y)^2$。无需沿指定方向假设实际二点与同尺度的盒平均可比。

## 小锥和两端

只证第一式。事实上[三点交换 (3)](../../large-charge/collisionlimit.md#两条格点比较)除以三条普通腿，把一条腿送远，得到
$$
 |t(x-u)-t(x-v)|\le
       \frac{H_{uv}(x)}{G(x-u)G(x-v)}
                \le t(x-u)+t(x-v).                                 \tag{2}
$$
这里用了 $G$ 的固定平移比趋于一，见[两个远处自旋团 (7)](../stress/mass.md#二点相对平移)。

对 $|v|=R$，用带号坐标置换取 $v_1=R$、$v_2,v_3\ge0$。按[前缀纪录 (3)](record.md#全部前缀)在 $R^c\le s\le\sqrt R$ 取一个普通增长纪录，$c>0$ 可固定得足够小。写 $a_s=X_s/s^3$。在小锥
$$
 D_s=\{y:s/2\le y_1\le 3s/4,\quad s/64\le y_2,y_3\le s/32\}
$$
上一致有
$$
   A(v-y)\ge A(v),\qquad G(v-y)\asymp G(v),\qquad
   G(y)\asymp a_s,\qquad A(y)\lesssim B(s)\lesssim s^{-\delta}a_s.
                                                                        \tag{3}
$$
第一条用[无限臂的向内锥比较](../../xy-threshold/dormant/cone.md#一个位移极限的向内锥)。若 $|v_i-y_i|$ 比 $v_i$ 大，就从首坐标向第 $i$ 坐标拆出所需增量，总共不超过 $s/16$，余下逐坐标减小绝对值即可。第二条用上述 (7) 和[临界两尺度界](../../infrared/scale.md)的 $G(v)\gtrsim R^{-2}$。第三条用普通纪录的固定倍比较，先删去小内盒再用轴向对数凸性向外延长，最后用面对角反射。末条取[前缀估计 (1)](record.md)中的 $3/2<\rho<3$ 和
$$
 B(s)=\max_{1\le j\le s}(j/s)^\rho\sqrt{K(je_1)}.
$$
[多标记的一访界 (1)](../../embedding/association/residence-power.md#结论)取 $\lambda=\rho-3/2$，即得 $A(y)\lesssim B(s)$。

## 原图只付一次远腿损失

取有限自由盒上从 $0$ 到 $v$ 的第一色开链测度 $\mu_{0v}$，总质量趋于 $G(v)/2$。用[单链换色 (3)–(4)](../../large-charge/orderhit.md#单链的次序恒等式)的 $0\le P_y\le1/2$，其积分趋于 $H_{0v}(y)/8$。对任意固定的充分大整数 $m$，有
$$
       \limsup_{\rm vol}\int\Big(\sum_{y\in D_s}P_y\Big)^m\,d\mu_{0v}
                          \lesssim_m (s^3 B(s))^m .                 \tag{4}
$$
确实，当 $m$ 个标记互距至少 $l$，$1\le l\le s/4$，单链换色后每个标记的 $s_y^1s_y^2$ 展成 $\pm2$ 荷。用[逐腿包络 (1)](../../non-gaussianity/twoplane/envelope.md#分离多点)把标记距离截短到 $l$，两条普通腿各付有界常数，得乘积 $\prod P_y$ 的积分上极限至多 $C_m B(l)^m$。

为包括重合标记，取固定大整数 $L$，对边长 $r=L^h\le s$ 的半开格子 $D$ 写 $T_D=\sum_{D\cap D_s}P_y$，令 $U_D$ 为其中互距至少 $l=r/L$ 的有序 $m$ 元组之 $\prod P_y$ 和。若某个直接子格质量至少为 $T_D/(54m^2)$，用该格控制。否则按归一质量独立抽样，有一对距离小于 $l$ 的概率至多 $\binom m2 27/(54m^2)<1/2$。故对 $h\ge1$，
$$
 T_D^m\le (54m^2)^m\sum_{D'\text{ 直接子格}}T_{D'}^m+2U_D.
$$
取 $m$ 使 $\xi=m(3-\rho)-3>0$。按 $B(l)\le (s/l)^\rho B(s)$，所有 $r$ 格的 $U_D$ 积分之和上极限至多
$$
     C_{m,L}(s/r)^3 r^{3m} B(s)^m(s/r)^{m\rho}
        = C_{m,L}(s^3B(s))^m(r/s)^\xi.
$$
在单位格上 $T_D^m$ 积分之和为 $O(s^3)$，也符合同一界，因 $B(s)\gtrsim s^{-\rho}$。取 $L$ 满足 $(54m^2)^mL^{-\xi}<1/2$，逐层递推至最大尺度，只剩有界数目的格子，得 (4)。

用 Hölder 除回总质量，得
$$
  \frac1{|D_s|}\sum_{y\in D_s}
          \frac{H_{0v}(y)}{G(y)G(v-y)}
       \lesssim_m G(v)^{-1/m}\frac{B(s)}{a_s}
       \lesssim_m R^{2/m}s^{-\delta}.                               \tag{5}
$$
在 (2) 中取 $x=y,u=0$，由 (3) 有 $t(v)\lesssim t(v-y)$ 和 $t(y)\lesssim s^{-\delta}$。代入 (5) 并取 $m>4/(c\delta)$，即得 (1)，可取 $\epsilon=c\delta/2$。
