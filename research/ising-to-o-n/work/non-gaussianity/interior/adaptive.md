# 任意弱外端的停后时间不集中在自选小集上

**研究推导，待复核。** 三维临界自由 XY，采用[内区一访](response.md)和[任意停时体积界](../clock/volume.md)的 W、无纯接触及普通上纪录 $R$。写
$$
      N=R^3,\qquad m_r=r^3 b_r,\qquad q_r=b_r/g_r .
$$
取以 $0$ 为中心、边长为 $R$ 的固定倍数的格盒 $D$。$0\le J\le\beta_\chi$ 在同心充分大固定倍数盒内保持临界值，$w$ 在该大盒外。$h_x=G^J_{wx}$，$H=\sum_{b\in D}h_b>0$。以下用概率
$$
                 d\mathbb P=H^{-1}\sum_{b\in D}d\mu^J_{wb}.
$$
允许在到达步上按既知的轨迹及时间停止，未读本次时间和是否终止，**不预读 $b$**。允许用外加随机性。以 $p$ 表此时的剩余半径，以 $T_x^+$ 记停后在 $x$ 的实际时间。在停止时选出任意格点集 $A\subset D$，未停取空集并令 $p=1$。有 $\gamma>0$ 一致于规则及外端，满足
$$
 \boxed{\qquad
      \mathbb E\sum_{x\in A}T_x^+/m_R
            \ \lesssim\ (\mathbb E |A|/N+1/R)^\gamma .
 \qquad}                                                             \tag{1}
$$
这里对真实终点只用一份盒混合。更小的终点窗或时间区域可以在应用时放大。与[原先的体积界](../clock/volume.md#结论)不同，这里没有对这条弱桥的原始步列邻域给出估计。我们按剩余图是否还保有短偶极来分组。

## 一个有限图不等式

在任意图上用 $F_{ij}$ 记原来的点积二点，允许原图已有半径并乘在外腿上。整条 $w\to b$ 普通链读完后同样计半径的二点为 $F^\gamma$。则
$$
     0\le 2\int (F_{xv}-F^\gamma_{xv})\,d\mu_{wb}
                  \le F_{wx}F_{bv}+F_{wv}F_{bx}.                   \tag{2}
$$
事实上对 $\cos(\theta_w-\theta_b)$ 与 $\cos(\theta_x-\theta_v)$ 用 Ginibre，两个四点荷矩之和至少为 $2 F_{wb}F_{xv}$。在每一项按[两条指定链](../../large-charge/rejoining.md#只披露首链)展开。配对 $wb,xv$ 在两项中均为 $\int F^\gamma_{xv}d\mu_{wb}$，另一配对由先读其中一条再恢复原图，上界分别为右侧的两个乘积。半径按标签全部保留，故也允许空间重合。各向同性只用于两条指定链的实际时间表示。对停止时的 $F^p$，左侧的积分只会更小。

令 $v_s(x)=x+s e_1$，$1\le s\le R$。原图有 $F_{xv_s(x)}\ge 2c g_s$，由[内盒比较](../speed/arm.md#在入盒后作三角)取大盒足够大。记
$$
             B_s(p)=\{x\in D:F^p_{xv_s(x)}< c g_s\}.
$$
在 (2) 中对 $b,x$ 求和。$b$ 的全格行和至多 $C X_R$，$\sum_{D+Q_{2R}}h_x\lesssim H$ 由[平均值下界](trial.md#一条相反方向的平均值不等式)得到。因此
$$
                  \mathbb E |B_s|/N\lesssim g_R/g_s\lesssim s/R .   \tag{3}
$$
即使同一张图上处处有轻微削弱，此式也有意义。

## 两处未来标记

取充分小的 $d$，$1/R\le d$，令 $s=\lceil dR\rceil$，$l=\lfloor R d^{1/40}\rfloor$。先假设 $|A|\le n=N\sqrt d$ 且 $A$ 不交 $B_s(p)$。写 $M=g_s,\ Q=q_s,\ L=g_l$。固定前缀，$u$ 是活动点，$d\nu_w$ 为未插入终点的停止测度。取 $x,y\in A$，只留 $x,y,b$ 三者两两相隔至少 $l$ 的项。用[两处偶极 (3)](../clock/dipole.md#两点各有一小段未削弱)得
$$
 \begin{aligned}
 C^p(2x-2y+b-u)
   &\lesssim Q^2 L^2(F^p_{ub}+F^p_{ux}+F^p_{u v_s(y)})\\
   &\quad+\frac{Q L^2}{M}U^p_x(u,v_s(x))
                         +\frac{Q L^3}{M^2}U^p_x(u,y).              \tag{4}
 \end{aligned}
$$
这里所引证明中“未削弱”只为给出这两根本地偶极的下界。确实其 (4) 仍由 Ginibre 和 $L/M\lesssim s/l$ 成立，其 (5) 在全格上计算，其 (6) 交换时各点合计的外腿数不变。两表在差中相消的同号标签仍按原数付半径，其余各步只放大全格。$u$ 与其它点允许重合。若不要求 $A$ 保有短偶极，可用
$$
            C^p(2x-2y+b-u)\lesssim L^2(F^p_{ub}+F^p_{ux})
                                                                    \tag{5}
$$
直接普通配对。

为在 (4) 中换回外端，先记
$$
 \sum_{x\in D} U^J_x(w,v_s(x))\lesssim H b_s,\qquad
 \sum_{x,y\in D} U^J_x(w,y)\lesssim H m_R .                          \tag{6}
$$
第二式是[相对矩 (2)](../interiorbox/power.md)的一次形式。第一式对 $z\in x+Q_{\lfloor s/4\rfloor}$ 用同号三角
$$
 U^J_x(w,v_s(x)) F_{xz}
       \le U^J_x(w,z)F_{xv_s(x)}+h_x U^J_x(z,v_s(x)).
$$
对 $z$ 求和，二点分母至少为 $c s^3g_s$，最后的三点行和至多 $C g_s m_s$，见[近腿界](../clock/dipole.md#格点输入)。按 $s$ 级胞分组，在固定加厚的胞中用第二式的局部版本，再用有界重叠，得第一式。有界 $s$ 也可直接用普通配对或同一三角。

对 $x,y\in A$ 和 $b\in D$ 求和。每个 $F$ 或第一项 $U$ 未用到的标记在积分前至多有 $n$ 种选择。再放开其余限制，用[停时换端 (7)](../clock/dipole.md#对同一停时的总量)将 $u$ 换回原来的 $w$，只留 $J$，用 (6) 即得
$$
 \begin{aligned}
 \frac1{H m_R^2}\int\sum_{b\in D}\sum_{x,y\in A}' C^p(2x-2y+b-u)\,d\nu_w
   &\lesssim
       (Q/q_R)^2(L/g_R)^2 n/N+
          (Q/q_R)(L/g_R)(L/M)^2\\
   &\lesssim d^{1/4}.
 \end{aligned}                                                       \tag{7}
$$
用到 $Q/q_R\lesssim d^{-1/100}$、$L/g_R\lesssim d^{-3/80}$、$L/M\lesssim d^{39/40}$。由[两枚切口](../clock/volume.md#有空隙时)，左式乘常数上控所要的二次时间中分离的贡献。若 $d=1/R$ 而不要求偶极下界，(5) 得第一项中用 $1$ 代 $Q$ 的界，仍成立。

其余近碰撞的代价至多 $C l/R$。确实对边长 $O(l)$ 的小胞用[稀疏集相对矩 (1)](../interiorbox/sparse.md)，在上纪录 $m_l/m_R\lesssim(l/R)^{5/4}$，$X_R/X_l\lesssim(R/l)^2$。取充分大固定阶再对 $O((R/l)^3)$ 个胞及邻居求和，得到每条路径上的最大胞时间除以 $m_R$ 在二范数下至多 $C l/R$。乘总时间用 Cauchy 即得，同样适用于随机终点所在的胞。

因此若 $\mathbb E|A|\lesssim dN$ 且 $A$ 不交 $B_s$，则 (1) 左侧至多 $C d^{1/80}$。超过原体积上限 $n$ 的部分已用 Markov 及总时间二矩付 $C d^{1/4}$。$d=1/R$ 的无偶极版本也有相同结论。

## 逐层去掉偶极要求

先取 $d\asymp\max(1/R,\mathbb E|A|/N)$，大比例直接用全程一次矩。依次取 $s\asymp dR$ 的二进半径、$s/2,\ldots,1$。在每一层保留尚未计入且属于该层偶极良好的点。未计入的部分包含在上一层的坏集中，按 (3) 仍满足本层所需的平均体积界。最末坏集用 (5) 处理。各层的 $d^{1/80}$ 可作几何求和，证明 (1)。不要求坏集随尺度单调。
