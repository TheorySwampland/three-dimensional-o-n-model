# 不改变半径的历程坐标

**研究推导，待复核。** 采用[单轴删圈](tilt.md)的记号和有限图，$X,Y$ 为正交实分量。初始势为零，允许同时更新多处。通过布朗观测，旧势也可以一直保留在原半径图上。所得正路径测度只计算指定外腿互相配成一条路的部分。它和纵向自旋的带场非截断二点或协方差一般不同。

## 逐臂更新

记 $B(q;v,h)$ 在 $B(q;v)$ 的指数内加 $\sum h_iX_i$。定义
$$
  d\Gamma_b^{q;v,h}=
     e^{-vT_\alpha}\frac{B(q-T_\alpha-T_\beta;v,h)}{B(q;v,h)}
                                  dR_{wb}(\alpha)dR_{w'b}(\beta).
$$
这份权非负，$h=0$ 时与[两臂公式](tilt.md#负二次势和两条路)相同。由 $B$ 对 $q$ 的 Laplace 变换多出因子 $\exp(h^\top A_v^{-1}h/4)$ 可知，若仍在两条路以外的余配分任意使用场，以上质量对应 $4\langle X_w X_b Y_bY_{w'}\rangle_{q;v,h}$ 中两枚 $X$ 直接连路的项。其它项的两枚 $X$ 分别连到场腿，$h$ 异号时这些项未必非负。单臂只取 $Y$ 时，$Y$ 两端仍必须互连。

给定 $u\ge0$，令 $\nu_u$ 是各点独立、方差 $2u_i$、均值零的实高斯。定义
$$
        \Pi^q_{v,h;u}(dz)=
              \frac{B(q;v+u,h+z)}{B(q;v,h)}\,d\nu_u(z).
$$
这是概率核，因为新增负平方项恰被高斯平均消去。直接消去配分得
$$
 \boxed{\qquad
       \Pi^q_{v,h;u}(dz)\,d\Gamma_b^{q;v+u,h+z}
           = e^{-uT_\alpha}\,d\Gamma_b^{q;v,h}\,
                           \Pi^{q-T_\alpha-T_\beta}_{v,h;u}(dz).
       \qquad}                                                       \tag{1}
$$
例如从 $v=h=0$ 开始，一层更新可先取不依赖 $b$ 的共同 $z$，在真实两臂上只支付第一臂的衰减。给定两臂以后，$z$ 的条件分布按扣除两份时间的余图计算。可以从任意正时间切口重新开始，前缀也先扣除已读时间再保留后缀积分。对确定性势，历次更新只需累积 $v,h$。若势由过去的记录决定，(1) 仍逐次成立，右侧的路径权是沿**同一份记录**累积的指数，不能提前把记录积分掉。

## 观测与横向磁窗

在初始自旋律下读独立布朗噪声的报告
$$
        dH_i=\lambda_i X_i\,dt+\sqrt{\lambda_i}\,dW_i,\qquad
        v_i(t)=\tfrac12\int_0^t\lambda_i\,ds .
$$
$\lambda_i$ 非负有界、可预测。后验正是 $B(q;v,H)$ 的物理图。分段常数更新的条件核为 $\Pi$，一般有界可预测更新也可直接按似然指数计算。特别在有界停时 $\tau$，保持指定路径的余图时，初始联合测度与改图测度的相对因子正是 $e^{-v(\tau)T_\alpha}$，余图采用同一记录规则。事实上在纯噪声参考测度下两张图的密度分别为各自 $B(\cdot;v,H)/B(\cdot;0,0)$，只要对相同路径的记录取商，就得到 (1) 的停止版本。

固定非负窗 $f$，归一到 $\langle Y_f^2\rangle=1$。令 $U_t=\langle Y_f^2\rangle_t,\ D_t=U_t^2-\langle Y_f^4\rangle_t/3,\ p_i(t)=\langle Y_iY_f\rangle_t$，下标指上述后验，$D_0=\Delta$。若在 $f_i=0$ 时关闭观测，并使
$$
         \lambda_i(t)\,p_i(t)\le a(t) f_i,\qquad
                    \int_0^\tau a(t)\,dt\le A
$$
其中 $a\ge0$ 可预测，$A$ 确定，则
$$
 \boxed{\qquad
       \mathbb E D_\tau\le e^{2A}\Delta,\qquad
       \mathbb E\sup_{t\le\tau}|U_t-1|^2\le4(e^{2A}-1)\Delta .
       \qquad}                                                       \tag{2}
$$
由[留一根轴 (1)](../../continuity/last-axis.md#两个比较)和后验鞅，$U_t$ 的平方变差率至多 $2a(t)D_t$，$\langle Y_f^4\rangle_t$ 本身为鞅。故 $e^{-2\int_0^t a}D_t$ 为非负上鞅，证明第一式。再用 $\mathbb E(U_\tau-1)^2=\mathbb E D_\tau-\Delta$ 和极大不等式。若观测 $X$ 所在的整个第一块，各点在块内取各轴同一 $\lambda_i$，公式原样成立，因该引文的协方差界含全部横向分量。

## 对带两臂权的误差

给定原始窗 $f$ 和不依赖于记录的任意一族切口、两外端及路径上的非负权。记它给出的初始路径测度为 $\Lambda$，假定 $0<\|\Lambda\|<\infty$。改图上同样的权给出 $\Lambda_t$。在布朗报告的**真空**律下，
$$
       \mathbb E\|\Lambda_\tau\|=
          \int\mathbb E_{q-T_\alpha-T_\beta}e^{-v(\tau)T_\alpha}\,d\Lambda .
$$
若有 $\|\Lambda_\tau\|\le C\|\Lambda\|$ 的逐记录上界，则
$$
       \frac{\mathbb E\big[\|\Lambda_\tau\|
                      \sup_{t\le\tau}|U_t-1|\big]}{\|\Lambda\|}
               \le 2\sqrt{C(e^{2A}-1)\Delta} .
$$
这里使用 Cauchy 和 $\mathbb E\|\Lambda_\tau\|\le\|\Lambda\|$。更一般地，可用 $\|\Lambda_\tau\|/\|\Lambda\|$ 的一致可积性控制固定误差事件。逐记录上界和一致可积性在一般的远端筛选下均是额外条件。

对于边长 $s$ 的普通盒窗，初始 $p_i/f_i$ 是磁核在盒内的行和，典型量级为 $X_s$，所以 (2) 直接适合总势约 $1/X_s$ 的预算。若 $m_s=s^3 b_s\ll X_s$，使第一臂在自然时间上受固定衰减所需的势约为 $1/m_s$。当前这两种费用之间仍有缺口。
