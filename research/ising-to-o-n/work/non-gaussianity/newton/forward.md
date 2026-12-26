# 从体窗走向单点时同时保留两种双角比较

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)的周期热力学极限。记
$$
    z=s^1+\mathrm i s^2,\qquad G(i,j)=\langle z_i\bar z_j\rangle,\qquad
    X_R=\sum_{j\in Q_R}G(0,j),\quad
    g_R=G(0,Re_1),\quad b_R^2=\langle z_0^2\bar z_{Re_1}^2\rangle ,
$$
$$
       x=\limsup_R\log_R X_R,\qquad p=\limsup_R\log_R(R^3 b_R).
$$
不用 W、可积二荷纪录或磁红外振幅的正下界。把[在一份终窗中选取子窗](filter.md#在一张角图中)的比较接入[从窗向真端的角变化率](../continuation/budget/slow.md#固定终点和一根活动腿)，得到
$$
  \boxed{\qquad
       p\ge \frac x2+\frac6{19},\qquad
                   x=2\ \Longrightarrow\ p\ge\frac{25}{19}.
       \qquad}                                                      \tag{1}
$$
与[同终点的首交](third.md#再交换一次保留两枚分离的同号腿)相比，这里在同一条已读前段后的角图内做插值，再将各单项角矩与前段合回物理图。按距离合计时，允许另一枚磁窗就在活动点附近。

## 单张角图上的插值

设当前零场铁磁 XY 图的平方半径 $0<r_i\le1$，角平均用帽号，自旋含实际半径。固定活动点 $k$、终点 $y$ 和非负窗 $F$，记
$$
 \begin{aligned}
   t&=r_k,\qquad g=\widehat{z_k\bar z_y},\quad
   h=\widehat{z_k\bar z_F},\quad V=\widehat{|z_F|^2},\\
   C_{ab}&=\widehat{z_k^{a+b}\bar z_y^{\,a}\bar z_F^{\,b}},
                  \quad J=C_{11},\qquad K=C_{20}.
 \end{aligned}
$$
用[两份角图](../slow/angle.md#有限图)的整数荷式及[选窗 (1)](filter.md#在一张角图中)分别得
$$
       g^4\le t K,\qquad J^2 g^2\le C_{21} h,\qquad
                     J^2 h^2\le C t C_{12} g V .
$$
中式把 $2k-y-F$ 与 $k-y$ 取和、差荷，逐个固定窗位置开根相加，用 Cauchy 合并，余下 $r_y\le1$。前式保留了一份 $t$。后式中只将 $h$ 里的一份 $F$ 先换成依角图而定的子窗，故右侧不含 $h G_r(y,F)$。

将中式平方乘末式，约去 $h^2g$，得到 $J^6g^3\le C t C_{21}^2 C_{12}V$。零值时直接用 $J\lesssim gh$ 即可，或取全连通正耦合后放开。于是
$$
  \boxed{\quad
   \frac{Jg}{t^2}\le C
       \left(\frac{J}{t^2}\right)^{3/5}
       \left(\frac K{t^2}\right)^{1/5}
       \left(\frac{C_{21}}{t^3}\right)^{2/15}
       \left(\frac{C_{12}V}{t^3}\right)^{1/15}.
       \quad}                                                       \tag{2}
$$
确实先分出 $J^{3/5}(g^4)^{1/5}(J^6 g^3)^{1/15}$。代入两界后只需支付 $t^{-26/15}$，而 (2) 右侧已放大到 $t^{-33/15}$。四个插值指数之和为一。

## 单个尺度

设充分大二进 $R$ 满足 $X_R\le C_0 R^3 g_R$，置
$$
         A=\sqrt{X_R/R^3},\qquad B_D=\max_{1\le l\le D}(l/D)^2 b_l .
$$
我们证明
$$
  \boxed{\qquad
     A^2\lesssim B_R+
      B_R^{13/15} A^{-8/15}
       \sum_{\substack{1\le D\le R\\ D\ {\rm 二进}}}
                            D^3(D/R)^{1/3} B_D^{5/3}.
       \qquad}                                                      \tag{3}
$$

取 $y=0$，$F=\mathbf1_{Q_R}/(R^3 A)$，有限偶周期图上先按原图抽第一平面的平方振幅 $a$，再读 $F\to y$ 的未归一角桥，当前 $r$ 等于 $a$ 扣去前段的实际占时。各式先固定 $R$ 取热力学上下极限。取常数 $C_1$ 充分大，只用整路留在 $Q_{C_1R}$ 的桥。和[反向读法](filter.md#在上指数二的一列上)一样，留盒质量按 $a$ 积分后至少 $c A$，条件于 $a$ 时至多是初图 $G_a(y,F)$。确实六面出盒质量合计至多 $C g_R/(C_1 A)\lesssim A/C_1$，而总质量趋于 $A$。由 Jensen，初值 $G_a(y,F)$ 对留盒桥的积分至少 $c^2 A^2$。将其换成末值再加沿程下降，末值的积分由[同表两条桥](../traceaxis/color.md#一份公共的底层测度)至多为 $\langle z_y^2\bar z_F^2\rangle\lesssim B_R$。

在 $k$ 的实际时间切开，续段质量至多为 $g$。前段与当前振幅的测度写成
$$
       d\Lambda_k=d\mu_{Fk}(\omega)\,d\rho_q(r),
                 \qquad q=\mathbf1-T^\omega ,
$$
其中 $\mu_{Fk}$ 是物理图的普通桥，$\rho_q$ 是扣量后的平面平方振幅律。由[角变化率 (3)](../continuation/budget/slow.md#固定终点和一根活动腿)，在 $k$ 的下降积分至多为
$$
         C\int\left[\mathbf1_{\{k=y\}} h/t+ F_k g/t+J/t^2\right]
                                                    g\,d\Lambda_k .
                                                                    \tag{4}
$$
在 $k=y$ 有 $g=t,J=t h$，于是本点代价至多为 $C(B_R+F_y A)$。这里积分 $h$ 用同一份表上的二荷。

### 物理表上的几种同号腿

设 $k\ne y$，$D=\min\{|k-y|_\infty,R\}$，$B=B_R$，$L=B_D$，$u=G(k,y)$。可取大均匀窗 $W\ge F$，支在 $Q_{(C_1+2)R}$，高度 $1/(R^3 A)$。写
$$
           P_{ab}=\langle z_k^{a+b}\bar z_y^{\,a}\bar z_W^{\,b}\rangle .
$$
由[单窗和一真腿的比较 (3)](growth.md#保留三荷的共同角图)有
$$
 \begin{gathered}
          P_{01}\asymp A,\quad G(W,W)\lesssim1,\quad
         P_{02}\lesssim B,\quad P_{11}\lesssim A L,\quad
                        P_{20}\lesssim L^2,\\
                         u\gtrsim (R/D) A^2 .                      \tag{5}
 \end{gathered}
$$
下界用[最大坐标的反射 (5)](../onset/radial.md#最大坐标上的反射)给 $u\gtrsim g_{2|k-y|_\infty}$，然后用[轴点选距 (3)](third.md#轴点附加一对窗腿)。这里 $d\le R$ 的轴值下界直接由 $X_R\le C_0R^3g_R$ 和[逐点尺度比较](../../continuity/prediction.md#逐点的尺度比较)给出，固定倍数延伸仍用轴向对数凸性。也可直接用 $X_R/R^\delta$ 的历史纪录，$0<\delta<x$。

在 $k$ [钉点比较 (2)](../reconnect/pin.md#钉点后的同号源)，保留一枚 $W$ 的表上添加 $W$ 至多付 $C B/A$，保留一枚 $y$ 的表上添加 $W$ 至多付 $C A L/u$。故有
$$
 \begin{aligned}
      P_{12}&\lesssim B L,\qquad
      P_{21}\lesssim A L^3/u,\qquad
      P_{22}\lesssim B L^3/u,\\
      P_{13}&\lesssim B^2 L/A,\qquad
      P_{04}\lesssim B^3/A^2 .                                    \tag{6}
 \end{aligned}
$$
尤其 $P_{21}$ 从 $P_{20}$ 出发，留下一枚真腿；$P_{22}$ 再从 $P_{21}$ 出发，改留窗腿。

### 积回已经走到的活动点

有
$$
 \begin{aligned}
    \int J/t^2\,d\Lambda_k&\lesssim P_{12},&
    \int K/t^2\,d\Lambda_k&\lesssim P_{21},\\
    \int C_{21}/t^3\,d\Lambda_k&\lesssim P_{22},&
    \int C_{12}V/t^3\,d\Lambda_k&\lesssim P_{13}+A P_{04}.          \tag{7}
 \end{aligned}
$$
每项在 $k$ 的正标签数至少是所收逆幂。由[活动端的径向换元 (4)–(6)](../continuation/budget/response.md#消去任意固定次数的逆端点因子)，可在本点把前段占时减半、平面表改为 $(1+t)/2$，用非负角级数及邻边重数界以常数消掉逆幂，细节同[反向切口 (6)](filter.md#从初点向体窗读)。拼回前段时给 $k$ 添正标签、给窗添负标签。末式中须先用 XY 余弦 Ginibre 把 $V$ 合并到同一份角矩，因 $|z_F|^2$ 与共轭等权，和、差荷之和相同。拼回后至多是
$$
                  C\langle z_k^4\bar z_y\bar z_W^3 |z_W|^2\rangle .
$$
唯一正窗腿与真空[交换 (4)](../../large-charge/labelexchange.md#多标签交换)，抽出一根负窗付常数，抽出一根 $y$ 付 $O(A)$。故得末式，且 $A P_{04}\lesssim B^2 L/A$，因为 $B\le L$。

由 (2)、(7)、(6) 及 Hölder，
$$
 \begin{aligned}
      \int Jg/t^2\,d\Lambda_k
       &\lesssim (B L)^{3/5}(A L^3/u)^{1/5}
                          (B L^3/u)^{2/15}(B^2L/A)^{1/15}\\
       & = B^{13/15} L^{5/3} A^{2/15} u^{-1/3}
          \lesssim B^{13/15} L^{5/3} A^{-8/15}(D/R)^{1/3}.
 \end{aligned}
$$
(4) 中余下 $F_k$ 一项，用 $g/t\le C$ 及 $\int g\,d\Lambda_k\lesssim P_{11}$，至多 $C F_k A L$。[删一条有向边](../continuation/shift/angle.md#一张角图上从首达到平方)给前一界。距离分档后，因 $B_D\le(R/D)^2B_R$，显式 $F_k$ 项合计至多为 $C B_R$。把最外侧固定倍数算入 $D=R$ 一档，(3) 得证。

## 逐尺度与计数

在 (3) 代入 $B_D\le(R/D)^2 B_R$，每档同阶，得
$$
         A^2\lesssim B_R+R^3\log(2R)\,B_R^{38/15}A^{-8/15}.
$$
由 $X_R\gtrsim R$，两项任一达到左侧的常倍均推出
$$
             R^3 B_R\gtrsim
                    R^{6/19}\sqrt{X_R}\,[\log(2R)]^{-15/38}.        \tag{8}
$$
取达到上指数的[磁历史纪录子列](axis.md#指数)，用 $p\ge1$ 得 $R^3 B_R\lesssim_\epsilon R^{p+\epsilon}$，故有 (1)。

更一般地，在 $X_R\le C_0 R^3g_R$ 的每个上述尺度，按[二次端点的传递](count.md#逐尺度下界)有 $b_R\gtrsim B_R(Rg_R)^2[\log(2R)]^{-C}$。故 (8) 左侧可以换成 $R^3 b_R$，只须在右侧乘 $(X_R/R^2)^2$ 以及把对数指数改为某个固定负数。因此当 $x=2$，在[相同的计数过程 (2)](count.md#在同一批磁尺度上计数)中可把 $19/11$ 一律改为 $32/19$。只改计数下界的输入，相对平坦和每个平坦纪录后的固定长区间论证都不变。在[相对能量 (1)](energy.md#一张确定窗与一条普通桥)及其[先平滑的版本](neighborhood.md#先作空间平均仍需大能量)中相应可以取任意 $\xi<3/16$，因 $(2-\rho)/\rho\to 3/16$ 于 $\rho\downarrow32/19$。这个增益仍未到 $p>3/2$。
