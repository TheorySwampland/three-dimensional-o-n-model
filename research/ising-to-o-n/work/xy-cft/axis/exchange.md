# 从近端的单侧换元到任意远端的单臂前缀

**研究推导，待复核。** 沿用[同号点裂](scale.md)的临界自由 XY 及 $\mathcal E,\mathcal E_*,T,G,C$。对普通桥 $0\to p$ 按 $G(p)$ 归一，读到首次到达 $\partial Q_s$，保留实际步列及逐次删除份额，不读到达后那次停留，记所得前缀律为 $\Pi^s_p$。允许 $p=\infty$，此时取[普通单臂](../../xy-threshold/arm.md)，$T(\infty)=\infty$。

固定 $c>0$。取 $R=2^j,\ j\in\mathcal E,\ T(p),T(p')\ge cR$，则存在 $\epsilon>0$ 使
$$
    \boxed{\qquad \|\Pi^s_p-\Pi^s_{p'}\|_{\rm TV}
                    \lesssim (s/R)^\epsilon
                   \quad (1\le s<\min(|p|,|p'|)).
           \qquad}                                                 \tag{1}
$$
在 $j\in\mathcal E_*$ 上，允许任意 $|p|,|p'|\ge R$。任一正混合终点、任一从前缀取出的停时及其全部已读数据都满足同一估计。这里不需全格距收敛或二荷指数存在。对所有 $R$ 但需全格距收敛的版本见[局部削弱与前缀](../amplitude/fresh.md)。证明关键是辅助腿的下界只在距离恰为 $R$ 的一端使用。

## 一侧换元

取 $u=Re_1$。以下设 $p$ 有限，$s/R$ 充分小，置
$$
              \lambda=(s/R)^{1/4},\qquad l=\lfloor R\lambda\rfloor,
                     \qquad y=l e_1.
$$
取接触 $Q_s$ 的任意边同时削弱，允许 $Q_s$ 内外腿的点振幅减小至任意 $[0,1]$ 值，记所得二点与四点为 $B,F$。则
$$
              B(y,p)/G(p)\le 1+C_1\lambda,\qquad
              B(y,u)/G(u)\ge 1-C_1\lambda.                            \tag{2}
$$
前者用 Ginibre 及[相对梯度](../../large-charge/relativegradient.md)。后者先对原格用同一梯度，再由[小盒命中 (3)](../drift/relay.md#不同距离两端的乘积)保留所有避开 $Q_s$ 的步列，它们在弱图上的权不会减小，所损至多
$$
       C a_R\frac{s}{l}\frac{R}{l}\sqrt{\frac{X_l}{X_R}}
                         \lesssim G(u)\lambda^2 .
$$
这里 $G(u)\asymp a_R$ 由纪录的普通历史条件。未要求 $G(p)$ 同样可比于所在盒平均。

对 $z\in Q_s$ 用[差方向交换 (3)](../../large-charge/dipole.md#输入和交换)，
$$
      B(z,p)B(y,u)\le B(z,u)B(y,p)+F(z+y-u-p).
$$
外腿振幅在每项相同，故 (2) 给
$$
 \frac{B(z,p)}{G(p)}\le (1+C_2\lambda)\frac{B(z,u)}{G(u)}
             +2\frac{F(z+y-u-p)}{G(u)G(p)} .                       \tag{3}
$$
单份改图的最后一项由 Ginibre 及[同号点裂 (2)](scale.md)至多 $C\lambda^\eta$。这给任意局部削弱图向极远端延伸时响应的单侧估计。此处没有证得单份图的双侧估计。

## 真前缀的总质量

现在取每条前缀自己的余图和出口 $z$。令 $d\alpha$ 为未归一传递权。由[两根活动腿](../amplitude/shadow.md#两根活动腿)，
$$
        d\Pi^s_p=\frac{B(z,p)}{G(p)}d\alpha,\qquad
        \int F(z+y-u-p)\,d\alpha\le C(0+y-u-p).
$$
这里右端 $C$ 表示原格四点。后式只需上界，先在有限盒披露带标签的原点正腿，再对每条有限前缀及其连续标记用 Fatou 即可。前式在自由极限是概率律，由[实际桥的紧性](../drift/image.md#不损失的方向)和[前缀密度](../../xy-threshold/arm.md#条件于任何有限前缀)。
因两份概率总质量均为一，将 (3) **仅在任意给定事件上**积分，得
$$
   \|\Pi^s_p-\Pi^s_u\|_{\rm TV}
      =\sup_E\big(\Pi^s_p(E)-\Pi^s_u(E)\big)
      \le C_2\lambda+2\frac{C(0+y-u-p)}{G(u)G(p)}
      \lesssim \lambda+\lambda^\eta .
$$
这次点裂作用于原点和 $y$，没有对 $d\alpha$ 的总量作估计。
任意两端经共同的 $u$ 即得 (1)。无穷远可先在固定步数上取极限，再增大步数，单臂几乎必然离开每个有限盒。固定步数的带标记收敛用所引前缀密度公式及支配收敛。
