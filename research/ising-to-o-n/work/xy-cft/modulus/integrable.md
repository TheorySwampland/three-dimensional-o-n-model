# 只在稠密输入上逐个积分角向能量

**条件定理，研究推导待复核。** 三维自由 XY 在 $\beta_\chi$ 取 [W](../normalization.md)。沿用[重建一次嵌入](rebuild.md)的 $d,\ H=\mathsf M^2/4,\ Q=R^2,\ E,\ V,\ S_s,\ \gamma$。本页将一致增长率换成每个输入可有不同常数的积分条件，允许新能量的形式域严格变小。

## 判据

设有[单侧角向界](../weakform/semigroup.md#结论)给出的正时等距半群 $Z_s$，
$$
         H[Z_s v]\le e^{K_0s} H[v]\qquad(v\in E,\ s\ge0).
$$
这里只要求 $K_0$ 有限，允许大于 $\lambda=2(1-d)$。令 $U_s=S_s Z_s$。若存在任一在 $E$ 图范数中稠密的子集 $\mathcal C$ 使
$$
          \boxed{\qquad
            \int_0^\infty e^{-\lambda s} H[Z_s v]\,ds<\infty
                                 \quad\text{对每个 }v\in\mathcal C,
             \qquad}                                                \tag{1}
$$
则全阶磁共形。没有要求左侧在 $\mathcal C$ 的单位球上一致有界。特别，只要对 $\mathcal C$ 的每一枚向量
$$
           \limsup_{n\to\infty}\frac1n
                   \log(1+H[Z_n v])<2(1-d)
$$
便已足够，因整数之间按单侧界最多损失 $e^{K_0}$。也可将 (1) 改成 $\sum_{n\ge0}e^{-\lambda n} H[Z_n v]<\infty$，同一界给出两个方向的比较。在 $U_s$ 的坐标里，(1) 的被积函数是 $e^{2ds} H[U_s v]$。

本页不要求压强、角向半群满射或 $\mathcal C$ 对它不变。由 W 本身还没有证明单侧有限界或 (1)。

## 闭形式和单向收缩

记
$$
 \begin{aligned}
      B[v]&=\int_0^\infty e^{-\lambda s}H[Z_s v]\,ds,\\
      A[v]&=\frac{\epsilon H[v]+B[v]}{\epsilon+\lambda^{-1}},
          \qquad E_A=\{v\in E:B[v]<\infty\}.
 \end{aligned}                                                      \tag{2}
$$
取 $\epsilon>0$ 足够小，使 $\epsilon(K_0-\lambda)\le1$。$A$ 稠定非负，支配 $H$ 的一个正倍数，$E_A$ 是 $E$ 的图核心。它是闭形式。确实在其图范数下的 Cauchy 列有 $E$ 中的极限；对每个 $s$，$Z_s$ 在 $E$ 中有界，故对列及其差用 Fatou 便得所需收敛。物理伸缩与 $Z_s$ 交换，故
$$
               A[S_t v]=e^{-2t}A[v]\qquad(t\in\mathbb R).
$$
而
$$
         e^{-\lambda t} B[Z_t v]
                   =B[v]-\int_0^t e^{-\lambda s}H[Z_s v]\,ds ,
$$
故 $Z_t$ 保持 $E_A$。在 $t=0$ 的右上导数上，
$$
   (\epsilon+\lambda^{-1})\limsup_{t\downarrow0}
       \frac{e^{-\lambda t}A[Z_t v]-A[v]}{t}
                   \le\big(\epsilon(K_0-\lambda)-1\big)H[v]\le0 .
$$
这里 $H[Z_s v]$ 在 $s=0$ 连续，因等距强收敛和图范数上界，在图内先弱收敛再用范数上极限即可。半群律及紧时间图界给全程连续，积分恒等式给加权 $A$ 读数也连续。将右导数比较用于每个 $Z_s v$，由连续函数的右上导数判据，
$$
          A[Z_t v]\le e^{\lambda t}A[v],\qquad
                 A[U_t v]\le e^{-2dt} A[v]\qquad(t\ge0).            \tag{3}
$$

## 当形式域变小时的乘子和传播

由于与 [M32](rebuild.md#参照能量判据) 相比现在只知道 $H\le C A$，说明需调整的几步。$Z_s$ 与所有半径乘子交换，且[保持一次项](../weakform/velocity.md#先用等距性再对能量取一侧导数)。于是对 $\xi\in E_A$ 及固定光滑有界的径向乘子 $g(R)$，若 $g$ 是偶 Schwartz 函数、此类函数加常数或其光滑截断，均有
$$
        \sqrt{A[g(R)\xi]}\le C_g\sqrt{A[\xi]}
                                                +C_g\|\xi\| .
                                                                    \tag{4}
$$
具体地，对 $H$ 先用[径向相位界](../modular/pencil.md#局部相位的精确系数)作 Fourier 积分，以逆变换的绝对零阶、一阶矩控制两个系数。将该估计代入 (2)，用 $Z_s$ 等距及积分的三角不等式，得 (4)。特别对 $g(r)=e^{-u r^2}$、$u$ 在固定有界非负段，图上界一致。

以 $\chi(R/n)$ 截断，$\chi$ 偶光滑紧支、零附近为一，得到有界半径向量在 $E_A$ 图中的稠密性。事实上对固定 $s$ 有 $H$ 图收敛，再由 (4) 的 $H$ 版本作积分的支配收敛。对 $V_A=E_A\cap\operatorname{Dom}R$ 也保持图收敛。在有界半径上逐项使用相位公式，得
$$
      A[e^{-iuQ}\xi]=A[\xi]+uL[\xi]+u^2 Q[\xi]
                                     \qquad(\xi\in V_A).
$$
这里 $L=i[Q,H]$，且 $L[Z_s\xi]=L[\xi]$，$\|RZ_s\xi\|=\|R\xi\|$，权重之和按 (2) 归一为一。故 $D=A-H$ 与这些相位在有界半径上交换，并且在整个 $E_A$ 的两槽可搬移 $e^{-uQ}$，$u\ge0$。后一项可先按光滑函数的 Fourier 积分在有界支撑上核对，再由 (4) 和截断收敛撤去支撑。

径向切开公式也由 (2) 逐项积分得到，因导数平方乘子与 $Z_s$ 交换。对光滑实有界、两端为常值、斜率至多一的 $F$ 有
$$
          \Re A(e^{-u F(R)}v,e^{uF(R)}v)
                          \ge A[v]-u^2\|v\|^2/4 .
$$
仍可对 $H$ 的同一式逐项积分。从该估计用[热核到余弦](../action/radial.md#热核的支撑结论)，得 $\cos(t\sqrt A)$ 的半径传播宽度至多 $|t|/2$。故 $A$ 所需的局域性和图逼近全部保留。

## 从参照磁迹回到真实能量

(3)、[等距半群的弱导数](../weakform/velocity.md#先用等距性再对能量取一侧导数)和前面的相位式给
$\Im L(Aw,w)\ge d A[w]$ 于有界半径的 $\operatorname{Dom} A^2$ 上。确实 $V_A\subset V$，$Aw$ 保持支撑，故可用弱导数配对。由[低振子谱的卸权估计](../copy/harmonic.md#结论)，对 $0\le l<d$ 及 $\eta=\mathbf1_{[0,l]}(A+Q)\eta$，
$$
      \|e^{sQ}\eta\|^2\le C_l(1-s)^{-l}\|\eta\|^2,\qquad
       H[e^{sQ}\eta]\le C_l'(1-s)^{1-l}\|\eta\|^2
                          \qquad(s\uparrow1).
$$
第二项只用 $H\le C A$。故同[低谱上的磁迹插值](perturbation.md#参照振子的低谱也是实际低谱的一部分)有 $\mathbf1_{[0,d)}(A+Q)\gamma=0$。

现在 $\gamma$ 在 $E_A$ 连续，且限制仍非零，由 $E_A$ 是 $E$ 图核心。$\ker A\subset\ker H$，它消去这个核。物理齐性、零半径支撑及有限传播给[参照一次嵌入与同阈值谱序](rebuild.md#同一枚标签的质量谱)，故[磁高斯取等](rebuild.md#参照高斯必须取等)仍成立。写 $w_t=e^{-tA}\gamma$，在 $E_A$ 上
$$
       |D(v,w_s)|=(t/s)^d |D(e^{-(1/s-1/t)Q}v,w_t)|
                    \le C_{v,s} t^{(d-1)/2}\longrightarrow0 .
$$
确实 $|D|\le C' A$，(4) 给第一槽的一致图界。于是
$$
                   H(v,w_s)=\langle v,A w_s\rangle
                                           \qquad(v\in E_A).
$$
最后才用图核心条件将此式延至 $v\in E$。所以 $w_s\in\operatorname{Dom}H$ 且 $H w_s=A w_s$。还须把真实热方程的初值由 $E_A^*$ 的收敛提升到 $E^*$ 的收敛。

令 $R_H=(1+H)^{-1}$，$R_A=(1+A)^{-1}$。因为 $w_s$ 上两算子作用相同，积分 $\int_s^\infty e^{-t}w_t\,dt$ 属于两算子域并分别等于 $e^{-s}R_H w_s=e^{-s}R_A w_s$。这可在每个有界谱段上解热方程，也可对 $t\ge s>0$ 作算子图积分。因此 $R_H w_s=R_A w_s$。当 $s\downarrow0$，右端按 $E_A$ 范数趋于 $R_A\gamma$，由 $A$ 的谱定理；左端遂按 $E$ 范数收敛到同一向量。由于 $R_H:E^*\to E$ 是同构，$w_s$ 在 $E^*$ 收敛。该极限在 $E_A$ 上与 $\gamma$ 相同，由图稠密性就是 $\gamma$。故可用[真实热轨道的还原](rebuild.md#将精确轨道送回真实质量)得到全阶磁共形。
