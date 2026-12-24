# 两份独立原图把真平面换成弱报告

**研究推导，待复核。** [两次坐标反射](leakage.md)中需要控制弱报告与一张真平面的二阶散度。本页在两份独立的零场原图上作反射，改成只对分离的固定剂量弱报告作检验。归约不需 W，尚未证明检验本身。

## 一对分离盒的充分条件

沿用[零场设置](leakage.md#只给定一张坐标平面)的 $R,b,Y,\rho,z,h,l,\tau_0,\mu$ 和振幅 $q_i$，$N=3,4$ 在偶周期磁化率端点 $\beta_*$。也可按该文取 XY 态。只取 $l\ge1$ 的档。对离 $x=0$ 至少 $h$ 的一座长方体 $A$ 和它的镜像 $\Theta_x A$，读两处的报告
$$
                         O_i=\sqrt{\tau_0/Y}\ q_i+Z_i ,
$$
其中噪声均为独立标准高斯，与原图独立。$A$ 全在一个半空间内，限于 $Q_{C_* R}$ 内，$C_*$ 固定充分大。按镜像编号，记联合律为 $p_2$，单侧边缘为 $p_1$。坐标轴可平移、置换。

若固定 $\tau_0,c_1>0$ 及 $C,\alpha<\infty$，在所取纪录上均有
$$
       \boxed{\qquad
            \int\left(\frac{dp_2}{d(p_1\otimes p_1)}\right)^4
                               d(p_1\otimes p_1)\le C z^{-\alpha},
                      \qquad}                                      \tag{1}
$$
则开关试验的磁四阶亏损满足 $\liminf D>0$。这里参考律取两份各自真实的报告边缘，不对纯噪声计算散度。指数 $\alpha$ 可任意大但固定。

## 更一般的两项条件

设目标 $j$ 满足 $j_1,j_2\ge h$。报告区域用两座长方体
$$
     A\subseteq \{x\le-h\},\qquad
     B\subseteq \{x\ge h,\ y\le-h\}.
$$
两者及以下所用镜像都在 $Q_{C_*R}$ 内。磁窗也在 $x\le-h$。可取严格正概率密度 $\pi_A,\pi_B$。给定自旋时 $A,B$ 上的报告密度分别记作 $f_a,g_c$。取两份独立原图 $s,s'$，记 $\mathbb E_2$ 为其乘积期望。置
$$
      W_A=\int f_a(s)f_a(s')\,\frac{da}{\pi_A(a)},\qquad
      W_B=\int g_c(s)g_c(s')\,\frac{dc}{\pi_B(c)} .
$$
反射同时作用于两份自旋。所需的两项条件为
$$
 \boxed{\qquad
      J_A=\mathbb E_2[W_A\Theta_x W_A],\qquad
      J_B=\mathbb E_2[W_B\Theta_x W_B\Theta_y W_B\Theta_x\Theta_y W_B],
      \qquad J_A+J_B\le C z^{-\alpha}.
        \qquad}                                                      \tag{2}
$$
$J_A$ 正是 $A$ 及其镜像的报告联合律对两份 $\pi_A$ 的乘积的密度平方积分。$J_B$ 同样是 $B$ 及三个镜像的报告联合律对四份 $\pi_B$ 的乘积的密度平方积分。这两条等式只要展开各 $W$ 并在两份原图上分别取期望。故 (2) 是关于单份零场原图的条件。若某块未用，可令其 $W=1$。

先说明 (1) 推出 (2)，允许改动指数。取 $\pi_A,\pi_B$ 为各自单块边缘，$J_A$ 直接用 (1)。在 $B$ 的四份中先将 $B,\Theta_y B$ 合为一对，另两份为该对的 $x$ 镜像。记单对联合律为 $p$，$L=dp/d(\pi_B\otimes\pi_B)$，四份联合律为 $p_4$，$H=dp_4/d(p\otimes p)$。将 $B,\Theta_yB$ 放进同一座 $x\ge h$ 的长方体，(1) 用于该长方体后按条件 Jensen 缩小记录，故 $H$ 在 $p\otimes p$ 下的四阶矩至多 $C z^{-\alpha}$。对 $L$ 由 $y$ 反射也有同样上界。于是
$$
       J_B=\mathbb E_{p\otimes p} H^2(L\otimes L)
          \le (\mathbb E_{p\otimes p} H^4)^{1/2}
                                     \mathbb E_{\pi_B\otimes\pi_B}L^3 .
$$

## 双图中的消矩

采用[消矩和两张镜面](leakage.md#消矩和两张镜面)的 $U_r,M$ 及固定大整数 $m$，$1\le r\le l$。写 $\overline U=U_r(s)U_r(s')$。对 $x\le-h$ 自旋的任意函数 $0\le H_0\le L_0$，写 $\overline H_0=H_0(s)H_0(s')$，则
$$
 \begin{aligned}
    \iint \frac{|\mathbb E_\mu[U_r H_0 f_a g_c]|^2}
                      {\pi_A(a)\pi_B(c)}\,da\,dc
       &=\mathbb E_2[\overline U\,\overline H_0\, W_A W_B]\\
       &\lesssim_m L_0^2 J_A^{1/2} J_B^{1/4}
                                      M^2(r/h)^{4m}.                \tag{3}
 \end{aligned}
$$
确实在 $x=0$ 用反射 Cauchy，左半的 $\overline H_0 W_A$ 至多给 $L_0^2\sqrt{J_A}$。右半平方为
$$
            \mathbb E_2[\overline U\,\Theta_x\overline U
                                               W_B\Theta_x W_B].
$$
在 $y=0$ 再用反射 Cauchy，$W_B\Theta_xW_B$ 一侧给 $\sqrt{J_B}$，其余一侧给
$$
 \left(\mathbb E_2[\overline U\,\Theta_x\overline U
                       \Theta_y\overline U\,\Theta_x\Theta_y\overline U]
 \right)^{1/2}
  =\mathbb E_\mu[U_r\,\Theta_x U_r\,\Theta_y U_r\,\Theta_x\Theta_y U_r]
                      \lesssim_m M^4(r/h)^{8m}
$$
由[分离四点的差分](../symmetric/chart.md#点上的界)，见[前页 (2)](leakage.md#消矩和两张镜面)。两次合并即得 (3)。反射正性在乘积图上成立，也可直接在两份真平面上作条件 Cauchy。为处理无界的 $W$，先只在紧集内且参考密度有正下界的报告集上积分，反射后的各项不增，最后在 (3) 左侧单调放宽。

## 纳入开关与真实密度

固定两枚开关的取值 $d=(p,q)$，以 $H_d$ 表[开关先验](switch.md#两个相反方向的开关)在这一切片上相对 $\mu$ 的密度，包括整份先验的归一常数。它只读 $x\le-h$ 的磁窗，且对每个固定 $k$ 有 $\mathbb E_\mu H_d^k\lesssim_k1$。令
$$
      \mathcal G=\sigma(P,Q,O_i:i\in A\cup B),\qquad
      p_d(a,c)=\mathbb E_\mu[H_d f_a g_c] .
$$
在 $\mathcal G$ 下对 $U_r$ 取开关先验条件均值，其平方范数为 (3) 左侧把 $H_0$ 换成 $H_d$、分母换成 $p_d(a,c)$ 后再对四张切片求和。

先在读数中截断 $H_d>L_0=h/r$ 的部分。这里是将 $U_r$ 写成两个事件上的和，分母仍是 $p_d$。被截去部分的投影平方范数由条件 Jensen 和任意高的固定阶密度矩至多为
$$
              C_m M^2 (h/r)^{2\rho} L_0^{-100}.
$$
确实 $\|U_r\|_{4,\mu}\lesssim_m M(h/r)^\rho$，余下密度尾部用 Cauchy。保留部分取 $t=(h/r)^{200}$，在 $p_d(a,c)<\pi_A(a)\pi_B(c)/t$ 上真实概率至多 $4/t$，四阶矩给 $C_m M^2(h/r)^{2\rho} t^{-1/2}$，开关先验的四阶矩用零场八阶矩和密度二阶矩。在其余处应用 (3) 且多付 $t$ 倍。

由 $h/r\gtrsim z^{-(\theta-\kappa)}$，取 $4m>290+3\alpha/(4(\theta-\kappa))$，此处 $\alpha$ 用 (2) 的指数。再缩小 $c_1$ 以使 $2ml\le h/10$，得
$$
      \|\mathbb E_\nu[U_r\mid\mathcal G]\|_2^2
                \lesssim_m M^2 (r/h)^{80},\qquad
      \|\mathbb E_\nu[q_j-A_{j,l}\mid\mathcal G]\|_2^2
                \lesssim_m M^2(l/h)^{80}.
$$
第二式由逐级减半直接求和。各常数在进一步缩小 $c_1$ 时可保持不变。

## 用两座长方体覆盖较早的报告

按[删边与空带](leakage.md#删边与空带)在两坐标低侧各删 $2h$ 个位置，并只报告未删的点。若目标子方块的两坐标下端为 $u,v$，令 $a_0$ 是测量母盒第一坐标的下端。将前页坐标改为
$$
             x=i_1-\big(\max(u,a_0-2h)+h\big),\qquad
             y=i_2-(v+h).
$$
第一坐标低于 $u$ 的较早点在 $x\le-h$，若 $u<a_0$ 则没有此类点。对 $i_1\ge u$ 的已读点，在 $\max$ 取 $u$ 时用同档每方块的低侧删边，在其取 $a_0-2h$ 时直接用母盒下端，即知 $x\ge h$。这些点均有 $i_2<v$，故在 $y\le-h$。于是可各用一座上述 $A,B$ 覆盖。目标 $j$ 的两坐标均至少为 $h$，磁窗全在 $x\le-h$。

按[确定报告模拟可预测时钟](leakage.md#用确定报告控制可预测时钟)，两侧都加独立布朗桥即可。所得替换误差不超过该页 (6) 的右侧，因 $l/h\le1$。同样先缩 $c_1$ 再取 $\tau$，收回两开关即得结论。整个证明只在四个分离位置的原图差分上使用消矩，在 (1) 中没有真平面或已知磁源。
