# 由一片开形状的单侧交换子得到全域平移曲率

**条件定理，研究推导待复核。** 在三维零场自由 XY 于 $\beta_\chi$ 的[非零全格距磁极限 W](../normalization.md)下，取 $H=P_u,\ p=P_v,\ k=P_y$ 和[抛物线](../action/moment.md) $Q=P_{y^2}=p(Y^2+R^2)$，$R$ 为外楔交半径。沿用[开形状单侧界](block.md)的 $b,C,F,\mathcal D_\infty$。若存在非空相对开形状 $O$ 和 $K,K_0\ge0$ 有限，使
$$
       F[w]\le K C[w]+K_0\|w\|^2
         \qquad(w\in\mathcal D_\infty,\quad\operatorname{supp}w\subset O),
                                                                    \tag{1}
$$
则对每个 $\xi\in\operatorname{Dom}H^2$，只要求其 $p$ 支于某个正紧段、$Q$ 有界，有
$$
 \boxed{\quad
   \mathcal R(\xi):=Q[H\xi]-\Re\langle H^2\xi,Q\xi\rangle
                             \ \ge\ (1-K/2)H[\xi] .
        \quad}                                                      \tag{2}
$$
若改用 $-F$ 的上界，则结论为 $\mathcal R(\xi)\le(1+K/2)H[\xi]$。两方向可以取不同的开集。只在 (1) 一侧能把 $K$ 取任意小时，[平移曲率的判据](curvature.md#一个开盒中的检验)就给全阶磁矩共形，即使每次取不同的开集和 $K_0$ 也成立。下文保留有限 $K$，便于使用更低的曲率门槛。尚未从 W 得到 (1)。

## 把两个域放在同一份上

取[有限个剖面的小盒](../copy/shape.md#找一份有正半径的状态)
$$
          E\ni z=(p,\sqrt Q,P_{f_1},\ldots,P_{f_m})
$$
使闭盒上的全部可取读数满足 $p,R$ 落在固定正紧段内，$Y$ 有界，归一形状支在[留有余量的闭盒](block.md#结论) $V\subset O$，且 $E$ 内某紧子盒的投影非零。为说明 $V$ 的选择，均值零、方差一的形状上弱收敛自动保持指定的二次矩，故拓扑可用有限个光滑紧支测试的开盒作基。在 $O$ 内先取一份有限原子形状，固定其附近的 $V$ 和所需余量，再令 $E$ 内所有形状落在 $V$ 即可。

记 $G_s=e^{isJ}$ 实现 $(u,v,y)\mapsto(e^{2s}u,v,e^s y)$。先考虑在 $E$ 内的平滑向量 $\xi$，要求 $\xi\in\operatorname{Dom}H^2$ 且 $\xi,H\xi$ 均在 $J,k$ 的域。由[光面传播](../copy/window.md#热传播)作余弦差商，$H\xi,H^2\xi$ 仍在闭盒上。写 $x=\log R,\ P=-i\partial_x,\ dm=dp\,dY\,dx/p$，则
$$
       J=(Yk+kY)/2-P,\qquad 4pH=k^2+\mathsf M^2 .
$$
于是 $\xi,H\xi$ 在 $P$ 的域，且
$$
            \|P\xi\|\le c_E(\|J\xi\|+\|k\xi\|+\|\xi\|).              \tag{3}
$$
这里 $\mathsf M$ 为物理质量。取 $\psi=R^{-1}\xi$，
$w(p,Y,\tau)=\widehat\psi(p,Y,\tau)$，对 $x$ 作酉 Fourier 变换。按[闭算子笔](../modular/pencil.md#结论)及 $P\psi=R^{-1}(P+i)\xi$，
$$
    \int A_\tau[w]\,\frac{dp}p\,dY\,d\tau=\|\mathsf M\xi\|^2,\qquad
      C[w]\le(1+\delta)A_\tau[w]+(1+\delta^{-1})\tau^2\|w\|^2
                                                                    \tag{4}
$$
对每个 $\delta>0$ 成立，其中 $A_\tau=\tau^2+2\tau b+C$。特别 $\psi,\xi$ 取值在 $L^2(dm;\mathcal D)$，$H\xi$ 同样成立。这里 $\mathcal D=\operatorname{Dom}\sqrt{1+C}$，用这个 Hilbert 空间的 Plancherel。各向量及 $w$ 的形状支撑都在 $V$，因形状乘子不作用于 $p,Y,x$。于是[局部算子界 (2)](block.md#结论)可用于每个非零切片，$b\xi,b\psi$ 都是 Hilbert 向量，$bw$ 是 $b\psi$ 的 Fourier 变换。

实际还有 $w\in\operatorname{Dom}C$ 几乎处处。确实 $\mathsf M^2\xi$ 是 Hilbert 向量，且在正紧半径段内，后者用[径向余弦差商](../modular/pencil.md#闭包和紧支撑)。因此对闭算子笔初域中的 $h$，
$$
      \mathfrak a(h,\psi)=
            \langle\mathsf M R h,\mathsf M\xi\rangle
                   =\langle h,R\mathsf M^2\xi\rangle .
$$
由初域的图稠密性和频率直积分，$A_\tau w=\widehat{R\mathsf M^2\xi}$ 几乎处处。再按局部表示，形式 $C(\cdot,w)$ 由向量 $A_\tau w-\tau^2 w-2\tau bw$ 表示，得到所称域结论。不需要 $\|Cw\|^2$ 对频率可积。

## 物理曲率的角向表达

在同一盒中的上述测试上，[物理伸缩的一次项差](../copy/shape.md#在单份上和物理伸缩比较)经极化给
$$
      \langle H\xi,b\xi\rangle
      =\langle H\xi,J\xi\rangle
               -i\big(Q[H\xi]-\langle H^2\xi,Q\xi\rangle\big).
$$
此处用 $\xi$ 和 $H\xi$ 两槽，二者均为该一次项差所需的 $H,J$ 图域向量。由 $G_{-s}HG_s=e^{-2s}H$ 对能量作一次微分得 $\Im\langle H\xi,J\xi\rangle=H[\xi]$。故上式虚部为 $H[\xi]-\mathcal R(\xi)$。

在左侧代入 $4pH=k^2+\mathsf M^2$。$k^2$ 项为实数，因在 $Y$ 作 Fourier 变换后 $b$ 仍逐片作用且对称，所用局部算子界对这些切片同样成立。质量项可把 $R$ 移给第一槽，用 $b\psi$ 作第二槽。由 (4) 及 $A_\tau w$ 的表达有
$$
 \boxed{\quad
      2\big(H[\xi]-\mathcal R(\xi)\big)
        = \int 2\Im\langle Cw,bw\rangle
                    \,\frac1{4p}\frac{dp}p\,dY\,d\tau .
       \quad}                                                       \tag{5}
$$
这里先以 $\langle A_\tau w,bw\rangle$ 作可积配对，再逐点去掉实数项。由[局部图域上的单侧界 (3)](block.md#结论)，应用 (1)、(4) 和 (3)，得到
$$
      2\big(H[\xi]-\mathcal R(\xi)\big)\le
         K(1+\delta) H[\xi]+c_{\delta,E}
                         \big(\|\xi\|^2+\|J\xi\|^2+\|k\xi\|^2\big).
                                                                    \tag{6}
$$
使用 $-F$ 时只需将左端反号。这一步只发生在正半径留有余量处，未选定 $R=0$ 的算子边界条件。

## 一份固定形状加一份任意输入

把 (6) 转到两份张量和上，仅用 $z$ 的总读数在 $E$ 的一个紧内盒中。具体用[支持不出盒的平滑](../copy/window.md#保持传播范围的平滑)，先把读数乘紧支在 $E$ 内且在内盒附近为一的光滑函数，接着施以 $g(\epsilon\sqrt H)$，再用 $G_s$ 和横向平移群的光滑紧支平均。这里 $g$ 偶 Schwartz，Fourier 变换光滑紧支，$g(0)=1$。各步参数小到保持支撑余量，见[两份输入的群平均](energy.md#在两份输入上使用同一估计)。横移使 $P_f$ 中的 $f$ 平移，读数变动一致趋零，因 $p$ 有上界。

平滑像满足前面的全部域要求，$J,k$ 移到群平均核的导数，$H,H^2$ 穿过群平均只多有界伸缩因子。$Q$ 作用于像和其 $H$ 导数时可用同一有界连续截断。因此 (6) 诸项都是[光向复制](../copy/pair.md#有界连续函数)适用的矩阵元，传到两份后先撤去 $\epsilon$，再撤去群平均。前者用 $H^2$ 图收敛，后者用 $H^2,J,k$ 共同图收敛。因此 (6) 在两份上适用于紧内盒中的所有共同图域向量。取非零内盒投影后作同一平滑，可先得到一枚固定单位向量 $\eta$，仍支在 $E$ 的紧内盒中。

现在任取单位向量 $\xi\in\operatorname{Dom}H^2$，只要求正紧 $p$ 和有界 $Q$ 支撑，暂让它也在 $J,k$ 的域中。按[推进的缩放式](curvature.md#光向移远及推进)作 $\xi_\lambda$，使 $H$ 乘 $\lambda$，$p,Q,P_f$ 乘 $\lambda^{-1}$，$J,k$ 不变。对充分大的 $\lambda$，$\eta\otimes\xi_\lambda$ 的总读数始终在 $E$ 的同一紧内盒内。代入传过去的 (6)，利用 $\mathcal R,H$ 在张量积向量上的可加性，得
$$
  2\big(H[\eta]-\mathcal R(\eta)+\lambda(H[\xi]-\mathcal R(\xi))\big)
      \le K(1+\delta)(H[\eta]+\lambda H[\xi])+O_{\delta,E,\eta,\xi}(1).
$$
除以 $\lambda$，依次送 $\lambda\to\infty,\ \delta\downarrow0$。最后去掉 $\xi$ 的 $J,k$ 域要求，只需用同一群平均作 $H^2$ 图逼近，$p,Q$ 谱支撑有共同界，$Q$ 在 $H$ 像上的截断同样适用。于是得到 (2)。
