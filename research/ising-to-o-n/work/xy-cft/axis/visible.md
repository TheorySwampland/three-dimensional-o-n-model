# 第一次实际相遇以前删去整条前缀

**研究推导，待复核。** 取[独立两桥](../drift/near.md)的三维最近邻自由 XY 在 $\beta_\chi$，$G,X_R,a_R,K,Y_R,f,A,B,P$ 均同该文，保留两条路径的[实际时间](../../non-gaussianity/interior/damping.md)。对 $0\le q\le1$ 写 $p=\sqrt q$，用 $p_i p_jJ_{ij}$ 为边强，$z_i=p_i e^{\mathrm i\theta_i}$，记
$$
    F_y(q)=\langle z_y\bar Z_f\rangle_q,\qquad
    H_y(q)=\langle z_y^2\bar Z_f^2\rangle_q .
$$
记 $Z(q)$ 为真空配分，只用到有限改动的配分比。对顶点集 $D$，$F_y^D,H_y^D$ 表示 $q=\mathbf1_D$，即自由诱导子图。$a=a_R$，
$$
        b=\max_{1\le l\le R}(l/R)^{7/4}\sqrt{K(le_1)},\qquad
        W=R^3 b^2\lesssim Y_R .
$$

## 结论

设 $Y_R=R^{o(1)}$。在 $A,B$ 实际相交时，按 $A$ 的时间顺序记第一次相遇位置为 $y$，在 $A$ 抵达 $y$ 的入步前截断，前缀记 $\Gamma$，若起点就是 $y$ 取空前缀。记 $S$ 为 $\Gamma$ 的访问集，$D=S^c$，$T_B$ 为 $B$ 的整张时间表。给定任意固定 $\epsilon,\xi>0$，存在 $\eta>0$，使除 $O(R^{-\eta})$ 的相交质量外有
$$
 \boxed{\begin{aligned}
    \mu_{ff}\{y\in B',\ B'\subset D\}
         &\ge b R^{-\epsilon},\qquad H_y^D\ge b R^{-\epsilon},\\
    F_y^{D\cup(y+Q_{\lceil R^\xi\rceil})}
         &\ge \sqrt a\,R^{-\epsilon},\\
    1\le
    \frac{Z(\mathbf1_D-T_B)Z(\mathbf1)}
         {Z(\mathbf1_D)Z(\mathbf1-T_B)}
         &\le R^\epsilon .
 \end{aligned}}                                                     \tag{1}
$$
首行 $\mu_{ff}$ 表示原图独立新桥 $B'$，给定 $D,y$ 后才求该质量，未在避开 $S$ 的条件下归一。第二行的局部开口可取任意小的正幂。末行用原相遇的那一条 $B$，删去前缀 $S$ 后它的**逐路权**相对原权至多取得次幂的放大。三个结论对桥的交换和两种读取方向可同时要求。

## 入步前的三臂计数

对每一对 $u\sim y$，用 $\mu_{fu}$ 取一条候选 $\Gamma$，只保留未到过 $y$ 的情形，记 $q=1-T_\Gamma$。两路首次相遇且最后入步为 $u\to y$ 的质量，对给定 $\Gamma$ 为
$$
   \frac{\beta_\chi}2\, F_y(q)\,L_y(S)\,d\mu_{fu}(\Gamma),\qquad
           L_y(S)=\mu_{ff}\{y\in B',\ B'\cap S=\varnothing\}.        \tag{2}
$$
这是[步列分组](pack.md#依次断开指定步列)，给定各次实际时间后配分比逐项相消。起点即相遇的总质量 $\lesssim b$，见[去掉两端](../drift/chord.md#先读两端)。

对每个 $u\sim y$ 有统一界
$$
 \begin{gathered}
       L_y(S)\le H_y^D\le H_y(q),\qquad
                 F_y(q)\lesssim\sqrt a,\qquad H_y(q)\lesssim b,\\
       \int F_y(q)\,d\mu_{fu}\lesssim b,\qquad
       \int H_y(q)\,d\mu_{fu}\lesssim b^2/\sqrt a .                    \tag{3}
 \end{gathered}
$$
第一式在 $L_y$ 上只涉及避开 $S$ 的步列，改到 $D$ 内图，实际时间密度逐项不减。确实真空配分的乘性给
$$
                \mathcal K(S,B):=
          \frac{Z(\mathbf1_D-T_B)Z(\mathbf1)}
               {Z(\mathbf1_D)Z(\mathbf1-T_B)}\ge1
$$
即其权重比，见[真空比 (4)](../../large-charge/twotrail.md#真空比的乘性下界)。于是更有
$$
        \int_{\{y\in B,\ B\subset D\}}
                 \mathcal K(S,B)\,d\mu_{ff}(B)\le H_y^D              \tag{4}
$$
由[普通一访](../../switch/visit/ordinary.md)。再用 Ginibre、[全尺度一访](../virial/charge.md#所有尺度)得第一行。

第二行用[余图同图插入 (6)](../../embedding/association/three-loss.md#同图内再放两枚荷)再[挪动一格](../../embedding/energy.md#有界电荷的局部换位)，分别付
$C C(2y-f-f)$ 与 $C C(3y-f-f-f)$。前一项已知至多 $C b$。
把 $f$ 增成 $g=f+\mathbf1_{y+Q_R}/(R^3\sqrt a)$。仍有
$C(2y-g-g)\lesssim b$，且 $C(y-g)\gtrsim\sqrt a$。按[同号源 (2)](../../non-gaussianity/reconnect/pin.md#钉点后的同号源)，
$$
              C(3y-3g)\le C(2y-2g)^2/C(y-g),
$$
其中 $ng$ 表示 $n$ 枚独立取窗权的腿。得 (3)。所有有限削弱和路径权可以先在自由盒内计算，固定 $R$ 以后用[全格步列紧性](../drift/near.md#近接的两处切口)及局部配分比极限。对固定前缀的 $D$ 只改有限多条边，轨迹积分上界可用 Fatou。

## 省掉局部开口以外的整个前缀

将 $y$ 限在 $Q_{R^{1+\zeta}}$ 内，损失 $O(R^{-\zeta})$，由六面触及及滑动红外。这里 $0<3\zeta<\epsilon/2$。在 (2) 遇到 $L_y(S)< b R^{-\epsilon}$ 时，用 (3) 中 $F_y(q)$ 的积分界；遇到 $F_y(q)<\sqrt a\,R^{-\epsilon}$ 时，改用 $H_y(q)$ 的积分界。两项总计至多
$$
                        C R^{3\zeta-\epsilon} W .                    \tag{5}
$$
保留 $B$ 时，按 (4) 在 $\mathcal K(S,B)>R^\epsilon$ 上也至多付 (5)。这即给 (1) 的首末两行。

令 $D'=D\cup (y+Q_{\lceil R^\xi\rceil})$。由[相遇处禁止短弦远游 (1)](../virial/return.md)，除幂小的质量外，$A$ 从 $y$ 出发的后段必留在 $D'$。确实若其到达 $S$ 在此小盒外的一点，前后同点的弦包含 $y$ 这一实际交点，直径大于 $R^\xi$。故 (2) 的后段质量可改为在 $q$ 图要求留在 $D'$ 的质量。在这些路径上把 $D'$ 以外的半径全部置零只会使配分比增大，放开路径后用 Ginibre 恢复 $D'$ 内的半径，给出 $F_y^{D'}$ 上界。因而 $F_y^{D'}<\sqrt a R^{-\epsilon}$ 的费用也至多为 (5) 加上幂小误差。得到第二行。

## 从另一侧删去整条桥

记 $E$ 为 $B$ 的访问集，$D_B=E^c$。在同一例外质量以外还可要求
$$
  1\le\frac{Z(\mathbf1_{D_B}-T_\Gamma)Z(\mathbf1)}
         {Z(\mathbf1_{D_B})Z(\mathbf1-T_\Gamma)}\le R^\epsilon .       \tag{6}
$$
事实上用此比加权，给定 $B$ 后将 $\Gamma$ 按 $D_B$ 上的图求和。把原来的 $F_y(q)$ 放大到 $C\sqrt a$。$\Gamma$ 总质量至多是 $F_u(1-T_B)$，由 $\mathbf1_{D_B}\le1-T_B$。于是在 $B$ 上剩
$$
       \int\mathbf1_{\{y\in B\}}F_u(1-T_B)\,d\mu_{ff}(B)
                       \lesssim C(2y+u-3f)\lesssim b^2/\sqrt a .
$$
首步为同图两条指定配对中的一条在 $y$ 切开，再按[有源度数界](../../large-charge/twotrail.md#单点次数与访问概率)去掉配对限制，末步同 (3)。故 (6) 的坏事件仍至多付 (5)。

在第一份配分比中可把 $T_B$ 换成任何 $0\le T'\le T_B$，或把 $\mathbf1_S$ 换成 $0\le U'\le \mathbf1_S$，比值只能下降。对 (6) 同理。这由 $\log Z$ 的不同坐标混合偏导非负即得。例如任取 $U'\le T_\Gamma,T'\le T_B$，
$$
      0\le\int_0^1\!\!\int_0^1\sum_{i\in S,j\in E}
          U'_i T'_j \,\partial_i\partial_j\log Z
                  (\mathbf1-t U'-s T')\,ds\,dt
          \le\epsilon\log R
$$
在所有这些选择中同时成立。可先对有限自由盒积分再取极限。这里仍有一侧使用实际时间，未把两侧同时换成整个访问集的指示。也未将第二行的局部开口缩到零。
