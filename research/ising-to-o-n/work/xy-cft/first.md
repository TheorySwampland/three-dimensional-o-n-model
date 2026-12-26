# 两条独立普通桥的前一批相遇挤在同一小盒

**研究推导，待复核。** 三维零场自由 XY，取 $\beta_\chi$。写 $C(P)=\langle z^P\rangle$，$G(x)=C(x-0)$，$K(x)=C(2x-2\cdot0)$，$X_R,Y_R$ 为二点及二荷的盒和，$a_R=X_R/R^3$。假设
$$
           Y_R=R^{o(1)},\qquad
           X_l/X_R\lesssim(l/R)^{1+\eta}\quad(1\le l\le R),        \tag{1}
$$
其中 $\eta>0$，后式只对所选外尺度 $R$ 要求。按[同图近接](drift/near.md)取 $f=\mathbf1_{Q_R}/(R^3\sqrt{a_R})$ 和两条独立普通桥 $A,B$，各自按 $f\to f$ 混合，乘积测度记 $P$。不除以总质量 $G(f,f)^2\asymp1$。

有固定 $\kappa,\epsilon>0$，令 $m=\lfloor\kappa\log R\rfloor$。对每个 $v\in Q_{R^\kappa}$，把 $A_i=B_j+v$ 的全部时刻对按 $i$ 递增、同一 $i$ 内按 $j$ 递增排序。除去 $O(R^{-\kappa})$ 的 $P$ 质量外，下列两种情形必居其一。

* 对所有这些平移均无相遇。
* 对每个平移都有至少 $m$ 对相遇。把各张表中前 $m$ 对的 $A_i$ **共同**收集，所得点集直径不超过 $R^{1-\epsilon}$。

交换 $A,B$ 或从任一端起排也同时成立，各排序的小盒可不同。若在[非高斯正密度母尺度](virial/record.md)上使用 (1)，第二项有固定正质量。这里不主张所有相遇同处一盒。证明的要点是在较晚相遇处截短一条桥，形成两个相隔的三荷、四荷，而把尚未读的尾巴只按一枚普通磁腿计。

## 分离的三荷和四荷

取 $s=R^{1-\epsilon}$，$\epsilon>0$ 充分小。设 $y,z,i,j,k$ 两两间距至少 $s/2$，则
$$
 C(4y-3z-i-j+k)
       \lesssim R^{C_\eta\epsilon+o(1)}
                   a_R^5(R^{-3/2}/a_R)^5
       = R^{-15/2+C_\eta\epsilon+o(1)} .                            \tag{2}
$$
上界不要求这些点所在盒的直径有界。下文各 $C_\eta$ 可依赖 (1) 的常数，取 $\epsilon$ 时与它无关。

先取二进 $r\le R^{1-5\epsilon}$，使 $X_r/r^{1+\eta/2}$ 在该范围取最大。由[滑动红外](../infrared/scale.md)，在右端最后一个二进半径此比值至少为 $c R^{-5\epsilon}X_R/R^{1+\eta/2}$。在 $l\le R^{1-C_\eta\epsilon}$ 时，由 (1) 至多为 $C R^{-C_\eta\epsilon\eta/2} X_R/R^{1+\eta/2}$。故 $r\ge R^{1-C_\eta\epsilon}$。
记 $A_0=g(r)$，$b=\sqrt{K(\lfloor r/16\rfloor e_1)}$。由 $r$ 的纪录性及[轴向对数凸](pole/history.md#迫使真二荷跟上历史上界)，
$$
 A_0\asymp a_r,\qquad
 A_0\gtrsim (R/r)a_R,\qquad
 g(\lfloor s/4\rfloor)\lesssim R^{3\epsilon}a_R=o(A_0),
              \quad b\lesssim r^{-3/2}R^{o(1)} .
$$
后式用二荷的盒和及位置比较。取 $y'=y+re_1,\ z'=z+re_1$，共同背景
$$
          Q=y-y'+z'-z,\qquad C_Q(U)=C(Q+U)/C(Q).
$$
则 $C(Q)\asymp A_0^2$。上界用复 Wick；下界把两偶极取余弦用 Ginibre，反向的另一个矩至多为 $A_0^2+o(A_0^2)$，由复 Wick 可见。

在 $Q$ 上补正标签 $y,y,y,y',k$，负标签 $z,z,z',i,j$。用[共同背景 Wick (1)](stress/background.md#目的和规模)，该条只是有限图换向。任一正负对 $u,v$ 满足
$$
       C_Q(u-v)\lesssim A_0\,w(u)w(v),\qquad
       w(y)=w(z)=b/A_0,\quad w(y')=w(z')=1/A_0,\quad
                                  w(i)=w(j)=w(k)=1 .
$$
若补腿含 $y,z$ 两者，分子是 $C(2y-2z+z'-y')\lesssim b^2 A_0$，由[两枚二荷与两枚普通腿 (2)](../large-charge/pointmirror.md)。只补 $y$ 而另一腿是 $z'$ 时，分子 $C(2y-y'-z)\lesssim b A_0$，由该文 (1)。若另一腿是 $i$ 或 $j$，先抽出 $z'$ 处一腿，分子至多 $C b A_0^2$。只补 $z$ 的各项同理。均不含时按位置抵消辅助标签并用复 Wick 即可。所有剩余的异址对都相隔至少 $r$。五对相乘后乘回 $C(Q)$，总费用 $C b^5$，得到 (2)。

若把 $4y$ 换成 $2y+2y_*$，$|y_*-y|\le 2R^\kappa$，且两种位置分别都满足分离要求，(2) 右侧只须再乘 $C R^{8\kappa}$。事实上[两份荷表的乘积界](../infrared/charged.md#证明)给几何平均除以 $K(y-y_*)$，如[近接界 (4)](drift/near.md#近接的两处切口)，并用 $K(x)\ge G(x)^4\gtrsim(1+|x|)^{-8}$。

## 丢掉靠近端点的相遇

对每个固定平移，先把 $B$ 平移到新位置，两端权改由 $Q_{2R}$ 同密度大窗支配。后文用 $f$ 兼记大窗，隐常数可变。去掉任意两端距离小于 $4s$ 的情形，同桥费用 $O(X_{4s}/X_R)$，异桥费用 $O((s/R)^3)$，后一式由各端边缘密度至多 $C/R^3$。选小常数 $\zeta>0$，将两条路限于 $Q_{R^{1+\zeta}}$，由[六面触及](drift/image.md#不损失的方向)和滑动红外，损失 $O(R^{-\zeta})$。

再去掉任一相遇点距某一端小于 $4s$ 的情形。记 $P_0(y)$ 为普通无限臂的一访概率，用[真访问界 (2)](virial/charge.md#所有尺度)及 (1) 有
$$
     P_0(y)\lesssim(1+|y|)^{-3/2+o(1)},\qquad
     H_{if}(x)\le P_0(x-i)G(x,f)+G(x-i)P_0(x,f).
$$
这里 $H_{if}(x)=\langle z_x^2\bar z_i\bar Z_f\rangle$，$P_0(x,f)=\sum_i f_iP_0(x-i)$。令 $b_*=R^{-3/2+o(1)}$，可取次幂因子使
$$
         G(x,f)\lesssim\sqrt{a_R},\quad
         P_0(x,f)\lesssim b_*/\sqrt{a_R},\quad
         H_{ff}(x)\lesssim b_*
$$
一致成立。
若端 $i$ 距交点 $x$ 至多 $4s$，则 $x\in Q_{3R}$。按该端所在的桥先求和，[访问公式](../large-charge/twotrail.md#单点次数与访问概率)给总费用
$$
 \begin{aligned}
    \sum_{x\in Q_{3R}}H_{ff}(x)
         \sum_{|i-x|\le4s} f_i H_{if}(x)
        &\lesssim b_* \left(s^{3/2+o(1)}
                                  + b_* X_{4s}/a_R\right)\\
        &\lesssim R^{-\epsilon+o(1)} .
 \end{aligned}
$$
因此对所有 $v\in Q_{R^\kappa}$ 同时作这些删除，总费用至多 $R^{3\kappa-\min(\epsilon,\zeta)+o(1)}$。各表的点移回或再平移 $2R^\kappa$ 后，所需的分离余量仍有 $s/2$。

## 在较晚的接触处截短

固定两位移 $v,w\in Q_{R^\kappa}$，允许相同。若两表的前 $m$ 项有两个位置 $y,z$ 相隔至少 $s$，调换两表的名称使对应的 $A$ 时刻依次严格递增，早者为 $v$ 表。把 $B$ 整条平移 $w$，在新图中它访问
$$
             y_*=y+w-v,\qquad z .
$$
$A$ 从 $i$ 到其终点，途中先访 $y$ 再访 $z$。在所选的 $z$ 时刻截短为前缀 $A^-$，保留这个时刻。在严格较早的时刻，$A$ 与新 $B$ 的相遇时刻对数至多为 $m-1$。

把 $A$ 尚未指定的后段全部求和，至多付 $C\sqrt{a_R}$ 乘以实际的 $i\to z$ 前缀权。具体地按[逐步删路](../sector/fold.md)读到此时，已读段的系数乘以余图从 $z$ 到终点窗的二点。余图半径为 $p$，此二点由 Ginibre 至多为 $p_z G(z,f)$。若在此终止，恰乘 $p_z$。这里用每步出发时扣半径的约定，允许以前已访问过 $z$。也可在下一条出边上切开，如[极大共同访问 (3)](../large-charge/twinwick.md#极大共同访问)的证明。先对可能的截口求和，不要求选法由已读路决定。

前缀 $A^-$ 与新 $B$ 现在各是一条完整开迹，后一条端点记为 $j,k$。二者的乘积权由[同图合并 (5)](../large-charge/twotrail.md#真空比的乘性下界)至多为同图指定配对权乘
$$
                    2^{m+h_z(B)} .
$$
这里 $B$ 已取平移后的位置，只在最后一个 $A^-$ 时刻允许不受 $m$ 控制的重访数。再把 $j,k$ 的名字按 $B$ 上两次访问的顺序选成
$$
             i\to y\to z,\qquad j\to y_*\to z\to k .
$$
若有多种选择，可直接对选择求和。

断开 $A^-$ 在 $y$ 处的指定接合，以及 $B$ 在 $y_*,z$ 的两处指定接合。把所得五段分别定向为
$$
           y\to i,\quad y\to z,\quad
           y_*\to j,\quad y_*\to z,\quad k\to z .
$$
正负整体可一起反向。由[同图两处切口](drift/near.md#近接的两处切口)相同的编号配对计算，这部分总费用至多为
$$
                     C\,2^m C(2y+2y_*-3z-i-j+k).                    \tag{3}
$$
确实每个新增端口有指定标签，重接就恢复原步列及三个指定接合。改变有向段不改无向副本重数，在切口处的配对阶乘之比只付该点总度数加常数的固定次幂。$y=y_*$ 时两个标签组仍区分。$h_z(B)$ 也至多为 $z$ 的总度数加常数。上述费用在放开输出配对后由[固定源的边重数指数矩](../large-charge/shellpower.md)和 Hölder 统一吸收。这里所需固定指数可大于一，在该文 (3) 的 Bessel 级数中把 $eJ$ 换成 $e^cJ$ 即得，常数允许依赖 $c$。各步可在充分大的自由盒内证明，再令自由盒穷竭，按[真空步列及指定配对的紧性](drift/near.md#近接的两处切口)得到全格界。

## 求和

端 $i,j,k$ 在 (3) 之外各有一次 $f$，求和共付 $O(a_R^{-3/2})$。被截去的尾巴已付 $O(\sqrt{a_R})$。$y,z$ 的选择不超过 $C R^{6+6\zeta}$，$y_*$ 已由 $y,v,w$ 决定。由 (2) 及其移动版，全部位移对的坏事件之和至多为
$$
        C a_R^{-1} R^{6+6\zeta} 2^m
                       R^{-15/2+C_\eta\epsilon+14\kappa+o(1)} .
$$
由[全半径增长下界](growth.md)，$a_R^{-1}\lesssim R^{3/2-\tau}$，$\tau>0$。先取 $\epsilon,\zeta$ 使 $6\zeta+C_\eta\epsilon<\tau/2$，再取 $\kappa$ 充分小，便得 $O(R^{-\kappa})$。合用[独立桥的全部小平移](drift/near.md#独立步列的形状比较)即可。有限个端序可以同时选择参数。
