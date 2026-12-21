# 同一轴向荷二桥四个初段必须同时快离

**研究推导，待复核。** 取三维临界自由 XY，W 且无纯接触，以及[同一列上纪录](../spectrum/rank.md)的 $R$。结论只用一对在轴上相距偶数步的荷二端。这里的四个初段是同一份物理流中两条同向开链的两头。

设端距为 $D$，固定两端 $0,D e_1$，源 $2\cdot0-2D e_1$，以有源配分归一为概率。用[较慢步数](both.md#根的逆矩)的 $H_0(r),H_{D e_1}(r)$，$r$ 取二进，$8r\le D$。设
$$
       M(r,D)=(rD)^{3/2} b_D,\qquad
       b_D^2=\langle z_0^2\bar z_{D e_1}^2\rangle,\qquad
       A=2+\sup_{j\le R}X_j/j^{3/2}.
$$
写 $q_R=b_R/G_{0,R e_1}$ 和
$$
       P(D,r,u)=
       \Pr_{2\cdot0-2D e_1}
       \left\{\max(H_0(r),H_{D e_1}(r))\le M(r,D)/u\right\}.
$$
先送自由盒至无穷，初段事件只读两端小盒内的配对及相邻边，概率有极限。即使不要求到达时间有限，未达到时也可取无穷。

## 结论

每给定 $\tau>0,\ 0<\eta<1,\ \xi>0$，有常数 $C,L<\infty$，使
$$
 \boxed{\quad
  \sup_{\substack{R/A^L\le r\le D/8,\ D\le C R,\ D\ {\rm even}\\
                      1\le u\le L A^{4+\xi} q_R}}
            (r/R)^\eta u^{2+\tau} P(D,r,u)
                            \longrightarrow\infty .
     \quad}                                                         \tag{1}
$$
特别可以选 $u\to\infty$，$u=R^{o(1)}$、$r,D\ge R^{1-o(1)}$。$D/r$ 可以增大，不能将结论直接读作 $D$ 与 $r$ 可比。若能将 (1) 中的概率一致压到 $C (R/r)^\eta u^{-2-\tau}$，就和 W、无纯接触的假设矛盾。证明不需要先验的角流上界。

## 初段的反射

先说明可在[根的逆矩](both.md#求和)中只用 $16r,16t\le d$ 或其固定几何调整。将该文每个 $s\ge128$ 步的端点短段半径从 $s/8$ 改为 $s/32$，初次的 $r_0$ 从 $s/32$ 改为 $s/128$。两处中心相隔至少 $s/2$，所以所用位置对的端距壳 $d$ 至少为 $s/8$。这只改固定常数。$s<128$ 的部分用[有界步计数](polygon.md#在同一圈上计步)直接付 $O(A^2 R^{-1}\log(2+R))=o(1)$ 的角流方差。于是对应的 (4) 型[加权逆矩](both.md#只看靠近原尺度的根)必须在 $r,t\le d/16$ 的范围内发散。

对 $d\le|x-y|<2d$，取最大坐标的最近整格中面作反射 $\theta$。$D_1=|x-\theta x|$、$D_2=|y-\theta y|$ 都是偶数，$D_i\asymp d$。任取
$$
         E_x=\{H_x(r)\le h\},\qquad E_y=\{H_y(t)\le k\}.
$$
也允许去掉任一事件。按[初段的反射构造](../process/plane.md#为什么能取真实原格点的停止)，有
$$
   \mathcal M_{xy}(E_x,E_y)^2
       \le\mathcal M_{x,\theta x}(E_x,\theta E_x)\,
          \mathcal M_{\theta y,y}(\theta E_y,E_y).                    \tag{2}
$$
确实，半图给同一根处两枚同号标签。给定半边副本和方向，递出两条从该根出发的配对链到首次出小盒为止，两段均严格在反射面内侧。条件于重数在半图对配对取平均，加上未读部分权重，以镜面自旋为变量。两侧乘积积分恰是有源全图的未归一筛选质量，分母为真空配分。镜面上两边的插入按荷取共轭，不要求横坐标重合。对两侧向量用 Cauchy–Schwarz，即得 (2)。可先在对称有限盒做，再用局部箭头律的收敛。后者把有限边上的重数固定后，余项是删掉这些边的有限荷矩，重数尾可由阶乘权控制，见[局部流的读取](../../infrared/source.md)。

## 同一阈值足够

先将 (1) 的上确界扩大到 $1\le r\le D/8$ 及所有 $u\ge1$，记为 $T$。按[区间比较](../spectrum/transfer.md#普通二点与荷二的区间比较)，$b_{D_i}\asymp b_d$，因而 $M(r,D_1)\asymp M(r,d)$，另一边同理。令 $U_x=M(r,d)/H_x(r)$，$U_y=M(t,d)/H_y(t)$。对 $a,b\ge1$，
$$
 \frac{\mathcal M_{xy}\{U_x\ge a,\ U_y\ge b\}}{b_d^2}
       \lesssim (1+T)
             (R/r)^{\eta/2}(R/t)^{\eta/2}
                                  (ab)^{-1-\tau/2}.                 \tag{3}
$$
用 (2) 并把两个阈值分别乘固定因子即可。只保留一端条件时相应另一个阈值置一，对无条件的一边用总质量。此处 $D_i\ge8r,8t$，并取 $C$ 足够大。

取 $1<p<1+\tau/2$。再取 $\delta<1$ 充分接近一，使 $p<\delta(1+\tau/2)$。由两处半度在有源律下的全部固定阶矩界，对 (3) 用 Hölder，得 $\lambda_{xy}$ 下的右端至多为所写量的 $\delta$ 次幂乘常数。对两个阈值作尾积分即得
$$
            \mathcal B_p(r,t,d)\lesssim
                 (1+T)^\delta (R/\min(r,t))^{\eta\delta}.
$$
这里按有限盒中的固定端点先取自由极限。对于 (1) 型逆矩，有限盒上所需的 $H^{-1}$ 在没有出盒时取零，可按步数截断一致逼近。半度乘子可由矩界截断。对每个固定 $R$ 只涉及有限多个端点。取 $\eta\delta<\epsilon<1$ 用前页的必要发散，得 $T\to\infty$。

## 缩短所需的尺度窗口

由[浅层下界](../speed/layer.md#对有统一下增长的-wick-分支)在普通上纪录给 $q_R\gtrsim A^{-3}$，又由[荷比传递 (7)](../spectrum/transfer.md#普通二点与荷二的区间比较)得 $q_D\gtrsim q_R$ 于 $D\le C R$。同一区间内 $g_D\gtrsim A^{-1}D^{-3/2}$ 来自[反射下界](../../os/reflection.md)及 $\sum_{j\le D} jg_j\lesssim A\sqrt D$。令 $V_D=D^{3/2} b_D$，则
$$
       A^{-4}\lesssim V_D\lesssim A .
$$
按[根的低尾 (4)](root.md#一个根步数的低尾)，
$$
    P(D,r,u)\lesssim
       \min\left(1, A^{C_2}(D/r)^{3/2}
                       \exp[-c u^2/(A^6 V_D^2)]\right).
$$
故 $u^{2+\tau}P(D,r,u)$ 至多为
$C_\tau (A^4)^{2+\tau}(1+\log A+\log(D/r))^{1+\tau/2}$。
乘 $(r/R)^\eta$ 后可去掉 $r<R/A^{L_0}$，其中 $L_0$ 只需依赖 $\tau,\eta$。在剩下的范围，[普通上纪录的振幅比较](amplitude.md#计入各个端距)给
$$
      V_D\lesssim_\epsilon (R/D)^\epsilon V_R
                   \lesssim_\xi A^{1+\xi/2}q_R
$$
（取 $\epsilon<\xi/(2L_0)$）。因而可再去掉 $u>A^{4+\xi} q_R$，只损失有界量。合取充分大的 $L$ 即得 (1)。

本页只要求控制四个初段**同时**快离。当两个根上的条件分开看时，上面的反射不等式是从双端向单端的推论，不能由单端上界自动得到所需双端幂次。
