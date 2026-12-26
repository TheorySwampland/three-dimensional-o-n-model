# 真实二点的短偶极收缩只付局部常数

**研究推导，待复核。** 取[非高斯纪录的四腿尺度比](signal.md)的三维临界自由 XY 及 $G,A,B,\Theta,H$。以下只需 $3/2<\rho<3$，与全局二荷盒和增长无关。若 $p,b$ 到 $u$ 的距离都至少 $d$，则
$$
             \boxed{\qquad
             G_{pu}G_{ub}\ \lesssim A_d H_d^{2\rho} G_{pb}.
             \qquad}                                                \tag{1}
$$
可将右侧的 $A_dH_d^{2\rho}$ 换成 $C a_l$，$l=1\vee\lfloor c d/H_d^2\rfloor$，$c$ 为小的模型常数。特别是 $p=b$ 也可用。这里的 $H_d$ 是二点的局部对数变动量，不是三点。

## 双迹平均

在[零背景开迹 (1)](../../switch/background.md#定理)中从 $p$ 至 $b$ 读访问不同点事件，测度总质量为 $G_{pb}$。在 $E=u+Q_l$ 上，若 $c d/H_d^2\ge1$，则所有 $G_{pz}\asymp G_{pu}, G_{zb}\asymp G_{ub}$，见[相对梯度的局部用法](signal.md#实际两个方向的版本)。若小于一，可只取 $E=\{u\}$。以 $N_E$ 计所访点数，一访与二访给
$$
       \int N_E\asymp |E| G_{pu}G_{ub},\qquad
       \int N_E^2\lesssim
          G_{pu}G_{ub}\sum_{z,z'\in E}G_{zz'}
                    \lesssim G_{pu}G_{ub}|E|^2 a_l .
$$
Cauchy 立即给 (1)。所有外点固定后，先在有限自由盒作矩比较再取极限即可。这与[同壳背景的两头下界 (3)](../endpoint/shell.md#在一个壳上求和)中的势比较使用的是同一种双迹，保留了两端间的实际方向值。

## 可调的辅助端

固定 $0<\epsilon<1/10$，$d\ge1$。若 $\epsilon d/H_d^2$ 足够大，可在 $u$ 旁取一枚辅助点 $v=u+s e_1$，使 $W=G_{uv}$ 有
$$
 \begin{aligned}
      G_{pv}&\asymp G_{pu},\qquad
      G_{p u}G_{v b}\le\epsilon W G_{pb},\\
      \Theta_s &\gtrsim
              (\epsilon/H_d^2)^{\rho-1}\Theta_d,\qquad
      G_{pv}\lesssim \epsilon W.
 \end{aligned}                                                      \tag{2}
$$
确实取 $l$ 如上，$m$ 为小于等于 $c_1\epsilon l$ 的最大二幂，$s$ 为达到 $A_m$ 的二进纪录。则
$$
       W\asymp a_s\ge A_m\gtrsim (l/m) a_l,
          \qquad \Theta_s\asymp\Theta_m .
$$
前者由普通历史指数 $3-\rho>0$ 及滑动红外。后者用 $A_m=(s/m)^\rho A_s,\ B_m\ge(s/m)^\rho B_s$ 及[荷比准单调性](ratio.md)。用 (1) 的局部版本，取 $c_1$ 充分小就得到 (2)。若 $\epsilon d/H_d^2$ 有界，则 $\Theta_d\lesssim(H_d^2/\epsilon)^{\rho-1}$。此时可直接把所需负二荷当作两枚普通标签。

这里选用的辅助端不必达到 $B_m$。在至多一枚所用偶极时，(2) 给实际两点的相对下界，结合[真实四腿 (6)](signal.md#实际两个方向的版本)可以对加标记后产生的重复端点保留 $\Theta_s$。多枚偶极时，若仍要求所有跨偶极项的总和小于一，就要把 $\epsilon$ 按标记数再缩小。该累积问题未在 (1) 中解决。
