# 把物理曲率还原为每个频率的精确角向界

**条件定理，研究推导待复核。** 沿用[开形状到物理曲率](shape.md)的三维零场自由 XY、$\beta_\chi$ 和 W。记 $H=P_u,\ Q=P_{y^2}$ 及
$$
   \mathcal R(\xi)=Q[H\xi]-\Re\langle H^2\xi,Q\xi\rangle,\qquad
   A_\tau=\tau^2+2\tau b+C,\qquad
   F(v,w)=i\{b(v,Cw)-b(Cv,w)\}.
$$
$A_\tau$ 按[闭算子笔](../modular/pencil.md)在 $\mathcal D=\operatorname{Dom}\sqrt{1+C}$ 上取形式，$F$ 先只读于 $\mathcal D_\infty=\bigcap_{n\ge1}\operatorname{Dom}C^n$。

## 等价条件

固定 $K\ge0$。以下四条等价。

* 在一片非空相对开形状中，支于其内的 $\mathcal D_\infty$ 测试有 $F[w]\le K C[w]+K_0\|w\|^2$，$K_0$ 有限。
* 在每个正紧 $p$ 段及有界 $Q$ 段上，支于其内的 $\operatorname{Dom}H^2$ 测试有 $2(H[\xi]-\mathcal R(\xi))\le K H[\xi]$。
* 全域 $\mathcal D_\infty$ 上有 $F[w]\le K C[w]$。
* $b$ 在 $\mathcal D$ 上有到 Hilbert 空间的有界算子表示，且对每个非零 $w\in\operatorname{Dom}C$，
$$
 \boxed{\qquad
   2\Im\langle Cw,bw\rangle
      \le K\inf_{\tau\in\mathbb R} A_\tau[w]
       =K\left(C[w]-\frac{b[w]^2}{\|w\|^2}\right).
       \qquad}                                                       \tag{1}
$$

左端同时反号仍成立，两个方向分别使用，未要求同时有界。特别正号四条的最佳非负常数与开集无关，即使允许任意局部低阶项。由[反向曲率的磁维数阈值](../copy/curvature.md#结论)，正号任一条在 $K\le3-2\Delta$ 时就给全阶磁矩共形。若最佳常数为该阈值但只以局部常数列趋近，在第二条上取极限即得同一结论。由 W 本身尚未证明这个阈值。

第一条推出第二条见[高能复制](shape.md#一份固定形状加一份任意输入)，第四条推出第三条、第三条推出第一条直接成立。以下从第二条到第四条。

## 只留正半径内的质量测试

写 $H_*=\mathsf M^2/4,\ Q_*=R^2$，$R$ 为外楔交半径。用[消去横向坐标](../copy/curvature.md#消去横向坐标)及[曲率的图逼近](../copy/harmonic.md#用预解式保留曲率符号)，对 $\zeta,H_*\zeta$ 均在 $\operatorname{Dom}\sqrt{H_*}\cap\operatorname{Dom}R$ 的测试有
$$
        2\big(H_*[\zeta]-\Im L(H_*\zeta,\zeta)\big)
                                    \le K H_*[\zeta],                \tag{2}
$$
其中 $L=i[Q_*,H_*]$ 为形式。两个步骤只用原曲率界，任意实阈值或反向均可，横向普通 Laplace 算子的能量可送零。以下只取 $\zeta,H_*\zeta$ 支在一段正紧半径之内并在 $P=-i\partial_x$ 的域中，$x=\log R$。

在这两槽上 $L=-P-b$，按形式配对。确实由[正半径的频率公式](../copy/shape.md#在单份上和物理伸缩比较)，在质量形式中共轭 $e^{-isR^2}$，$P$ 换成 $P-2sR^2$，除以四后的一次项为此式，继而极化。两个输入都属于 $L^2(dx;\mathcal D)$，由 $C\le 2A_\tau+2\tau^2$ 的形式界及 $P$ 的域条件。物理伸缩 $e^{-itP}$ 使 $H_*$ 的形式值乘 $e^{-2t}$，故 $\Im\langle H_*\zeta,-P\zeta\rangle=H_*[\zeta]$。因此 (2) 左端等于
$$
                   2\Im\int b\big((H_*\zeta)(x),\zeta(x)\big)\,dx .
                                                                    \tag{3}
$$
该式此时不使用 $b$ 的算子实现。

## 先在对数半径取得可用核心

令 $\mathfrak A$ 是[闭形式](../modular/pencil.md#结论) $\mathfrak a$ 对应的非负自伴算子，Fourier 端为 $\int^\oplus A_\tau\,d\tau$，与 $P$ 强交换。考虑
$$
      h,\ \mathfrak A h\ \in
          \mathcal X:=\operatorname{Dom}\sqrt{\mathfrak A}
                                      \cap\operatorname{Dom}P .
$$
$\mathcal X=H^1_x(\mathcal V)\cap L^2_x(\mathcal D)$，图范数等价，由 $C\le2A_\tau+2\tau^2$ 和 $A_\tau\le 2C+2\tau^2$。先假设 $h,\mathfrak A h$ 都有紧 $x$ 支撑。置 $\zeta=R h$，在零半径补零。则
$$
               4H_*\zeta=R^{-1}\mathfrak A h .                      \tag{4}
$$
在任一质量形式测试上，先乘以正半径内的光滑紧支截止，在上述两支撑邻域为一。由[质量的局域性](../atlas/pencil.md#紧支测试与局域性)不改变左侧配对。截后的输入除以 $R$ 即在 $\mathfrak a$ 的形式域，故 (4) 由表示定理成立。右侧也在质量形式域，因为 $R^{-2}\mathfrak A h$ 在 $\mathcal X$ 且紧支。两槽的 $P$ 域同理由 $\mathcal X$ 得到。

将 (4) 代入 (2)–(3)，以 $w(\tau)=\widehat h(\tau)$，在 $\mathcal D$ 中作 Plancherel，得
$$
          \int 2\Im b(A_\tau w(\tau),w(\tau))\,d\tau
                       \le K\int A_\tau[w(\tau)]\,d\tau .           \tag{5}
$$
这里两槽所乘 $R,R^{-1}$ 在同一 $x$ 上准确消去。

去掉 $x$ 支撑限制。先说明 $\cos(t\sqrt{\mathfrak A})$ 在 $x$ 上的传播速度至多一。$C_c^\infty(\mathbb R)\otimes\mathcal D$ 是 $\mathfrak a$ 的形式核心，因可先截 $P$ 谱带，在该带内得到 $\mathcal X$ 向量，再按交图范数用光滑紧支张量逼近。对光滑有界实乘子 $D(x)$，$|D'|\le1$，在此核心展开 $P^2+2P b+C$ 得
$$
       \Re\mathfrak a(e^{-sD}u,e^{sD}u)
                    =\mathfrak a[u]-s^2\|D'u\|^2 .
$$
为按形式域延续，先展开 $e^{isD}$ 相位，二次项是 $\|D'u\|^2$，由非负性有 $\sqrt{\mathfrak a[e^{isD}u]}\le\sqrt{\mathfrak a[u]}+|s|\|u\|$。对有界值域上的指数用光滑紧支延伸及 Fourier 积分即可。于是如[有限传播证明](block.md#保持开集余量的平滑)，热核在 $D$ 两段上的界给余弦速度一。$D$ 可在任意指定有界段内等于 $x$，得到所需传播。

取 $g$ 偶 Schwartz，Fourier 变换光滑紧支，$g(0)=1$，另取光滑紧支 $\chi$ 在零附近为一。用
$$
              h_{\epsilon,n}
                   =g(\epsilon\sqrt{\mathfrak A})\chi(x/n)h .
$$
此向量和 $\mathfrak A h_{\epsilon,n}$ 都有紧 $x$ 支撑，因 $s^2g(\epsilon s)$ 仍具有紧 Fourier 支撑。固定 $\epsilon$，两者均由 $\operatorname{Dom}P$ 经有界映射到 $\mathcal X$ 得到，因 $\mathfrak A$ 和 $P$ 强交换。故先令 $n\to\infty$，再让 $\epsilon\downarrow0$，两者分别在 $\mathcal X$ 逼近 $h,\mathfrak A h$。按两槽 $\mathcal D$ 图连续性，(5) 成立于所需的全部测试。

## 取出单个频率

固定 $\tau_0$ 及 $w_0\in\operatorname{Dom}A_{\tau_0}^{3/2}$，令
$$
       u=(1+A_{\tau_0})w_0\in\mathcal D,\qquad
                    w(\tau)=(1+A_\tau)^{-1}u .
$$
$w(\tau),A_\tau w(\tau)=u-w(\tau)$ 在 $\mathcal D$ 中连续。事实上 $1+A_\tau$ 在每个紧频带为 $\mathcal D$ 到其对偶的一致正定形式族，用多项式的形式范数连续性和逆差公式即得。把 $w(\tau)$ 乘任意紧频带指示函数，便满足 (5) 的两个 $\mathcal X$ 条件。令带宽缩向 $\tau_0$，得到
$$
              2\Im b(A_{\tau_0}w_0,w_0)
                          \le K A_{\tau_0}[w_0].                    \tag{6}
$$

先取 $\tau_0=0$，得第三条。使用[单侧界的算子表示](block.md#结论)，形状取全体、统计表取空，即得全域 $\|bw\|\lesssim\|w\|_{\mathcal D}$。故 $A_\tau$ 的算子域正是 $\operatorname{Dom}C$，因为 $2\tau b+\tau^2$ 在该共同形式域上取 Hilbert 向量值。对任意 $\tau_0$，用 $A_{\tau_0}$ 的有界谱截断在算子图范数逼近，将 (6) 的左侧写为 $2\Im\langle A_{\tau_0}w_0,bw_0\rangle$ 并取极限。该值等于 $2\Im\langle Cw_0,bw_0\rangle$，不依赖 $\tau_0$。对右侧最小化得 (1)。
