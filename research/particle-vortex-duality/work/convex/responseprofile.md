# 热折点的磁响应在质量轴上的分布

**研究定理，推导待复核。** 固定任意实质量平方位移 $t$，原 GG 的无源压强 $P$ 在此处可有折点。记
$$
    r_\pm=P'_\pm(t),\quad D=[r_-,r_+],\quad
       \lambda=\lambda_t,\qquad
       \sigma_\pm=\lambda(r_\pm)=c_e^2 w_{t\pm},
       \qquad \sigma(s)=c_e^2 w_{s+} .
$$
用[共同放大](parabola.md#热密度截面)及[两端精确系数](left.md#结论)。区别 $\sigma_-$ 与 $\sigma(t-)=\lim_{s\uparrow t}\sigma(s)$，后者不超过前者，由[正频率响应序](../current/response.md#结论)即得。下面将[真实局部热响应](dose.md#两种实验)放大到质量距离为磁幅平方的区域。

## 两个响应函数

取 $z\ge0,\ u>0$，$n$ 为单位向量，
$$
 \begin{aligned}
    L_z(u)&=\max_{r\in D}
                  \{\tfrac12 z^2\lambda(r)-u(r-r_-)\},\\
    C_z(u)&=\min_{r\in D}
                  \{z^2/(2\lambda(r))+u(r-r_-)\}.
 \end{aligned}
$$
只在 $\sigma_+>0$ 时使用 $C_z$。非零除零为无穷，$0/0=0$。则
$$
    \boxed{\quad
     \frac{G(t-a^2u,a z n)}{a^2}\longrightarrow L_z(u),\qquad
     \frac{A(t-a^2u,a z n)}{a^2}\longrightarrow C_z(u)
      \quad(a\downarrow0).
    \quad}                                                         \tag{1}
$$
两式均在 $(u,z)$ 有界集上一致，允许 $u=0$。第一式直接用共同放大。第二式取磁共轭。确实由[右真空的支撑式](joint.md#联合支撑式)，第一式左端在磁参数 $h$ 处有下界 $\sigma_+h^2/2-O(1)$，故在有界密度参数上只需取固定紧集。$C_{|z|}(u)$ 在整个实 $z$ 轴为闭凸函数，因为 $z^2/(2\lambda(r))=\sup_h(zh-h^2\lambda(r)/2)$ 联合凸，$D$ 紧。其共轭恰为 $L_{|h|}(u)$，证明 (1)。

在 (1) 的第一个极值问题取任一最优热密度 $r_G(u,z)$，第二个取 $r_A(u,z)$。对 $z=0$ 都取 $r_-$。则
$$
          -L'_z(u)=r_G(u,z)-r_- ,\qquad
              C'_z(u)=r_A(u,z)-r_- .                              \tag{2}
$$
第一式除至多可数个 $u$ 外成立，在这些可微点 $r_G$ 唯一。第二式对**所有** $u>0$ 成立，且 $r_A$ 总是唯一。因为 $z>0$ 时若两点都有穷代价且 $\lambda$ 值不同，倒数在其间有严格凸不等式。若 $\lambda$ 值相同，线性项严格偏好较小的 $r$。两个响应均在 $[0,r_+-r_-]$ 内且随 $u$ 不增。$u<0$ 时 (1) 相应极限为 $z^2\sigma_+/2$ 和 $z^2/(2\sigma_+)$，热密度相应为 $r_+$，相对真空的响应为零。

## 在实际实验中选热密度

在[圆环与径向散度实验](dose.md#两种实验)中令剂量为 $a$，热位置窗为任一光滑紧支 $\eta$。分别取 $z(x)=|F(x)|$ 或 $z(x)=|B(x)|$，即未缩放的磁窗模长或径向 Coulomb 场模长。写 $R_a(t';\eta)$ 为对应的真实长波热响应，减去同质量 $t'$ 的无源热斜率。则
$$
   \boxed{\quad
      R_a(t-a^2u;\eta)
            \longrightarrow
                 \int\eta(x)\,[r_i(u,z(x))-r_-]\,dx ,
            \qquad
              i=G\ \text{或}\ A .
    \quad}                                                         \tag{3}
$$
对 $u>0$，有任意 $1\le p<\infty$ 的 $L^p_{\rm loc}$ 收敛，包括紧段的左端可为零。径向实验中，对**每个** $u>0$，上、下选取的真实热读数都有所写极限。在圆环实验中，只须 $r_G(u,z(x))$ 在所读位置几乎处处唯一，故至多排除可数个 $u>0$。这里固定 $u$ 时允许原始 $R_a$ 只在相应质量上的聚点意义存在。

确实圆环和径向散度的[局部切态](dose.md#不需测试本身具有对称性)分别把可能的热密度限在
$$
       \partial_{t'}[P(t')+G(t',a z n)],\qquad
          \partial_{t'}[P(t')-A(t',a z n)] .
$$
减去 $P(t)$、除以 $a^2$，作为 $u$ 的凸函数，由 (1) 分别趋向 $-r_-u+L_z(u)$ 和 $-r_-u-C_z(u)$。所以在 (2) 的唯一点，所有热密度由左右差商夹到同一值，允许同时有 $z_a\to z$。无源热密度同样趋于 $r_-$，线性热读数的极限可按每个 $a$ 先取任何局部平衡的聚点或零集上的极值，再令 $a\to0$。上述区间的两端在 $u,z$ 紧集上一致有界，因原参数下均为处处有限凸函数的有界差商。可据此对 $x,u$ 使用控制收敛。圆环实验的例外集至多可数，因为 $z>0$ 时唯一性只读 $u/z^2$，$u$ 例外必须使一个异常比值对应于位置上 $z^2$ 的某枚正原子。得 (3)。若在 $u$ 的某个可用点考察随机热读数，则在该值任一固定正容差内的概率按先长波后稀释的次序趋于一，由[局部联合大偏差](equilibrium.md#联合大偏差)和全部零点的上述夹逼得到。这里没有要求有限 $a$ 的各相已经选定。

## 放大后保留的质量

令 $R_a$ 用按质量几乎处处唯一的版本。对任意紧支 $\eta\ge0$，(3) 保留的总响应为
$$
 \boxed{\begin{aligned}
     \lim_{M\to\infty}\lim_{a\downarrow0}
          \frac1{a^2}\int_{t-Ma^2}^{t}
                                R_a(s;\eta)\,ds
      &=\frac12\int\eta z^2\cdot
       \begin{cases}
           \sigma_+-\sigma_- ,& i=G,\\
           1/\sigma_- - 1/\sigma_+ ,& i=A .
       \end{cases}
 \end{aligned}}                                                     \tag{4}
$$
径向若 $\sigma_-=0$ 且 $\int\eta z^2>0$，右侧无穷。若 $\int\eta z^2=0$，读数为零。第一式将 (2) 积分，$u\to\infty$ 时 $L_z(u)\to z^2\sigma_-/2$。第二式同理，$C_z(u)\to z^2/(2\sigma_-)$，无穷的可能性由紧性和下半连续性包括在内。

若把 (4) 的区间改为 $[t-\delta,t]$，先送 $a$ 再送 $\delta\downarrow0$，则两项中的 $\sigma_-$ 要改成 $\sigma(t-)$，径向这条只在 $\sigma(t-)>0$ 时使用。事实上按[局部热量 (1)](dose.md#两种实验)对质量积分，得到两端压强差或磁代价差，无需端点本身可微，再用固定质量小剂量极限即可。圆环实验中，若两种左值不同，差额
$$
                  \tfrac12(\sigma_- -\sigma(t-))
                                          \int\eta z^2
$$
因此落在趋向 $t$ 而放大坐标 $u$ 逃往无穷的部分。还可更精确地取任意 $\Delta\downarrow0$，使 $a^2=o(\Delta)$ 且 $P(t-\Delta)-P(t)+\Delta r_-=o(a^2)$。把 (4) 的区间换成 $[t-\Delta,t]$，结果仍是 (4)，由[左端的两参数极限](left.md#截面及密度)和同样的端点差得到。径向在 $\sigma_->0$ 时，按 $A(t-\Delta,a z n)\le a^2 z^2/(2\sigma_-)+P(t-\Delta)-P(t)+\Delta r_-$ 控制积分，$\sigma_-=0$ 时对非负差用 Fatou。

## 两份实验间的换算

取 $r$ 在 $D$ 严格内部，$\lambda(r)>0$，$z>0$。由一元次梯度，
$$
 \begin{aligned}
      r\ \text{是圆环的最优密度}
       &\ \Longleftrightarrow\
                     2u/z^2\in[\lambda'_+(r),\lambda'_-(r)],\\
      r\ \text{是径向的最优密度}
       &\ \Longleftrightarrow\
                 2u\lambda(r)^2/z^2
                              \in[\lambda'_+(r),\lambda'_-(r)].
 \end{aligned}
$$
两份实验在同一密度处所读的质量距离之比因此由 $\lambda(r)^2$ 确定。若 $r_-<r_+$ 且只有两种遍历零代价热场边缘，由[热场遍历分解](thermalface.md#共同极限的热场表示)，$\lambda$ 仿射。对 $\sigma_+>\sigma_-$，令 $d_0=(\sigma_+-\sigma_-)/(r_+-r_-)$。圆环响应在 $u=z^2 d_0/2$ 两边分别为全部跳幅和零。径向实验则满足
$$
                 \lambda(r_A)
                     =\min\big(\sigma_+,
                        \max(\sigma_-,z\sqrt{d_0/(2u)})\big).
$$
若观测与这些仿射公式不符，则必有中间遍历热相。反向没有排除对相同公式无影响的其它热相。
