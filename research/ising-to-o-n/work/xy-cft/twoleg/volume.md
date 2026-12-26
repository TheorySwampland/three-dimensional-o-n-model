# 停后任意选择的少量位置及其真实时间

**原格条件推导，待复核。** 在[停后小集](../virial/adaptive.md)的几何中，集合太大时用该文的小幂未必足以作跨尺度下降。这里改用三枚有普通磁化率历史的半径，在它们之间另选一处分离距离。只在三枚半径验证假设，允许中间各档的局部历史无界。

写 $X_r$ 为[盒磁化率](jump.md)，$u_r=X_r/r^3$，$g_r$ 为全格零场点积轴值，$b_r$ 为全格二荷轴值的平方根，
$$
             q_r=b_r/g_r,\qquad \Gamma_r=r^3b_r .
$$
三维最近邻铁磁 XY 取 $\beta_\chi$，全格取自由态。记 $s>t>h$ 为二进半径，$K=s/t$。本页 $h$ 代表一个短距离，没有外场。固定 $C_0\ge1$、$0<\eta\le1/2$，假定
$$
 \begin{gathered}
       X_i/X_r\le C_0(i/r)^{1+\eta}
                    \quad(1\le i\le r,\ r=h,t,s),\\
             q_h\le C_0 q_t,\qquad h\le s K^{-B}.                  \tag{1}
 \end{gathered}
$$
$B$ 取足够大的固定数。这里不要求 $q_s$ 有统一正下界。

## 结论

取有限原格删弱图，$Q_{Ls}$ 中完整，$L$ 充分大，$x$ 在外或在边界上。$D=Q_{3s}$，$F_s$ 是其均匀概率。从 $x$ 到 $F_s$ 抽一条零场普通桥，记归一后的律为 $\mathbb P$。可在任意到达步停止，不读本次停留、不预读终点或终止与否。依已读数据及独立随机数，选非负点权
$$
        0\le d_i\le C_1\quad(i\in D),\qquad
                       \sum_{i\in D}d_i\le C_1 K t^3.
$$
未停时取零权。以 $T_i^+$ 表从当前到达开始的剩余绝对时间。对任意 $\epsilon>0$，
$$
  \boxed{\qquad
      \mathbb E \sum_{i\in D} d_i T_i^+
                  \lesssim_\epsilon K^{6/7+\epsilon}\Gamma_t .
       \qquad}                                                     \tag{2}
$$
常数允许依赖 $C_0,C_1,\eta$ 和几何。没有假设全格距极限或各尺度的磁四阶亏损。具有固定阈值的连续计时若在某次停留中首次达到，可延至这次停留后的下一到达步再用 (2)，当次剩余贡献至多 $C_1$。若本次即终止，也只需付这一次。以下证充分大的 $K$。

## 在两个半径之间保留普通二点的下降

取 $3-\eta<\rho<3$，令
$$
   U_r=\max_{i\le r}(i/r)^\rho u_i,\qquad
   B_r=\max_{i\le r}(i/r)^\rho b_i .
$$
最大值只取二进 $i$，延至全整数改变固定倍数。对 $r=h,t,s$，[纪录传递 (1)](../winding/record.md#两方向的纪录传递)及[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)给
$$
       U_r\asymp u_r\asymp g_r,\qquad B_r\asymp b_r .
$$
由[两种历史量 (2)](../drift/ratio.md#任意前两尺度的单向界)及[滑动红外](../../infrared/scale.md)，对所有 $r\ge t$ 有
$$
          B_r/U_r\lesssim q_t,\qquad U_r\lesssim (t/r)g_t .         \tag{3}
$$
第二式在 $i\le t$ 用 $U_t$，在 $i\ge t$ 用 $u_i\lesssim(t/i)u_t$。因此 $q_s\lesssim q_t$、$\Gamma_s\lesssim K^2\Gamma_t$。

记 $N=s^3$，$G$ 为原图点积，$H=\sum_{v\in D}G(x,v)>0$。初始完整性给 $G(i,j)\gtrsim G_\infty(i-j)$ 于所需固定倍的内区，外端 $x$ 对该内区的普通行和至多 $C H$，见[固定倍率的准备](../../non-gaussianity/radius/bound.md#固定倍率的准备)。在 $D$ 内按边长 $t$ 分胞，允许固定倍率加厚。对各胞 $C$ 的**全程**时间 $T_C$，
$$
             \sum_C\mathbb E T_C^p\lesssim_p K^2\Gamma_t^p
                       \qquad(p\ge1\text{ 固定}).                  \tag{4}
$$
这是[小胞最大时间 (4)](../../non-gaussianity/radius/bound.md#小胞最大时间)在末步保留实际 $B_t$ 的版本。确实近端由[单弱端的相对矩](../../non-gaussianity/interiorbox/envelope.md#任意阶相对矩的全尺度平滑版)支付 $t^3B_t\lesssim\Gamma_t$ 的 $p$ 次方及外端对加厚胞的真实行和。远端按距离 $r$ 分档，由[保留近窗分母 (1)](../../non-gaussianity/interiorbox/far.md)另付 $X_r/X_t$。二进和不超过 $C X_s/X_t\lesssim K^2$，因为 (1) 对 $s$ 成立。对各胞求和再除以 $H$ 即得 (4)。同一证明给 $\mathbb E T_D\lesssim\Gamma_s$，故有界 $K$ 亦成立。

## 短偶极及分离距离

停止时的剩余振幅为 $p$，所有余图读数计入每枚腿的实际振幅。记
$$
   M=g_h,\quad v(i)=i+h e_1,\quad
   \mathcal B=\{i\in D:G^p(i,v(i))<M/4\}.
$$
由[短偶极坏点 (4)](../virial/dipole.md#两根交叉配对保留为同号四点)，$\mathbb E|\mathcal B|/N\lesssim g_s/g_h\lesssim h/s$。再用[只需普通超一次历史的停后估计 (2)](../virial/adaptive.md)，取 $B$ 充分大，有
$$
     \mathbb E\sum_{i\in\mathcal B} T_i^+
          \lesssim\Gamma_s(h/s+1/s)^\gamma
          \lesssim K^{2-\gamma B}\Gamma_t\lesssim\Gamma_t .         \tag{5}
$$
以下只计 $\mathcal B$ 外的权。缩放使 $d_i\le1$，令 $n=C K t^3$ 为总权上界。选取
$$
        R=K^{2/7},\qquad l=\lceil R t\rceil,\qquad
               A=g_t/R,\qquad Q=q_t\sqrt R .                       \tag{6}
$$
$l$ 不要求有普通或二荷的历史上界。若标记互距及到真终点的距离都至少为 $l$，则各中心及其短辅助点之间的跨中心读数有下列上界。此处只有不含活动端的项才放大到全格。

* 普通二点至多 $C A$，由 (3)。一枚二荷接两根普通腿，均为跨中心时至多 $C Q A^2$，一根本地辅助腿时至多 $C Q M A$。由[全格近腿 (1)](../../embedding/association/residence-power.md#结论)，前者至多 $C u_{c l} B_{c l}\lesssim q_t A^2$，后者至多 $C A B_h\lesssim q_t M A$，取固定小 $c>0$。这里已用 $q_h\lesssim q_t$。
* 若两枚异号二荷各带一枚本地辅助腿，则
  $$
    C_\infty(2i-v(i)-2j+v(j))\lesssim Q^2 M^2 A .                  \tag{7}
  $$
  沿最大间距轴，在距每个中心 $t/2$ 的位置各取一张镜面，镜间用平移收缩。以 $i$ 所在一侧的反射 $\theta$ 为例，由[两个反射范数 (5)](../../large-charge/eulermoment.md#两个尺度不同的反射范数)中的六点展开，范数平方至多
  $$
   \frac{b_t^2}{g_t}\,[g_tg_{t-2h}+M^2]
                  +\frac{C_\infty(2i-v(i)-\theta i)^2}{g_t}
                   \lesssim q_t^2 M^2 g_t .
  $$
  末步用 $g_{t-2h}\lesssim g_t\lesssim M$ 及全格近腿给 $C_\infty(2i-v(i)-\theta i)\lesssim g_t b_h$。两侧相同，且 $Q^2 A=q_t^2g_t$。这里没有对距离 $l$ 处的轴值作除法。
* $A/M\lesssim h/l$，对每个固定标记数都可让 $K$ 足够大。故[相干背景的归纳](../../non-gaussianity/ratio/dipole.md#交换时让活动端始终留在主表)的本地分母及跨中心费用均可用 (6)。需要的只是所选各点 $G^p(i,v(i))\ge M/4$。其余位置允许任意削弱。

## 一次分离与最大胞

令 $m$ 为充分大的固定偶数。把 $d_i$ 换成 $d_i\mathbf1_{i\notin\mathcal B}$ 后，写 $Z=\sum_i d_i T_i^+$，$Z_m'$ 为把 $Z^m$ 展开后仅保留标记互距及到真终点的距离都至少为 $l$ 的和。断言
$$
               \mathbb E Z_m'\lesssim_m
                           (Q A)^m N^2 n^{m-2}.                    \tag{8}
$$
说明[相干小偶极 (5)](../../non-gaussianity/radius/adaptive.md#相干的多枚小偶极)的代入。将前缀权记为 $d\nu_x$，未乘后段。活动端为 $w$，真终点为 $v$。对 $m$ 枚标记用[偶数次切口](../../non-gaussianity/ratio/volume.md#体积与空隙的付费)，在各个次序上由
$$
                  C^p\Big(v-w+2\sum_i \sigma_i x_i\Big),
                    \qquad\sum_i\sigma_i=0
$$
上盖指定连接。相干背景归纳给三种含活动端的末项，余项按 (6)–(7) 付费。初始总权为 $Q^m A^{m+1}$。保留含活动端的一项，其对应预留权分别是

* $G^p(w,z)$ 的 $A$。
* $C^p(2i-w-z)$ 中 $z$ 属于另一中心或真终点时的 $Q A^2$。
* $C^p(2i-w-v(i))$ 的 $Q M A$。

不在末项内的标记各付 $n$。留下的至多两个独立坐标舍去 $d_i\le1$ 及集合限制，再用[停后换端 (2)](../../non-gaussianity/radius/adaptive.md#已读图仍保有一枚偶极的点)，因此可对第一项求和付 $C H$，第二项求和付 $C H N b_s\lesssim H N Q A$，第三项求和付 $C H Q M$。后两项见[大端补一枚短腿 (6)–(7)](../../non-gaussianity/radius/bound.md#外腿接一枚短辅助端)，其中所用无限臂比值在 $h$ 处为 $O(q_h)=O(Q)$，在 $s$ 处为 $O(q_s)=O(Q)$，不需要其他半径。若末项不含 $v$，再对 $v$ 付 $C N$。总计每项除以预留权后至多 $C_m(H/A)N^2n^{m-2}$，因 $n\le C N$。乘回初始总权再除以 $H$，得 (8)。

在具体后段上，若 $Z>0$，依 $d_i T_i^+/Z$ 独立抽 $m$ 枚标记。满足分离的概率若不少于一半，则 $Z\le(2 Z_m')^{1/m}$。否则某座半径 $l$ 的盒承载至少 $c_m Z$ 的时间，由过近的标记对及靠近终点的标记取并得到。每座这样的盒可由 $C R^3$ 座 $t$ 胞覆盖，故由 (4)、(8)，
$$
 \begin{aligned}
       \mathbb E Z
       &\lesssim_m Q A n\,(N/n)^{2/m}
                    +R^3 K^{2/m}\Gamma_t\\
       &\lesssim_m K^{6/7+4/m}\Gamma_t .
 \end{aligned}
$$
这一步直接分情况后开根，避免把一枚近端标记的误差放在 $m$ 次方内。取 $4/m<\epsilon$，加回 (5)，即得 (2)。

## 对单根命中的用途

在[网格首入](grid.md)的每座 $t$ 盒刚刚入选时，若用[两弱端时间](../column/pair.md#消去已释放的辅助偶极)中的 $\int T/\Gamma_t$ 代替磁矩损失，则同一 Gram 计算仍有二次下界，无须比较 $q_t/q_h$ 是否很小。停止以后的已选位置权数之和至多 $C Kt^3$，故在 (1) 下 (2) 给严格次一次的平均上界。尚需保证全场单根路上停止以前的真实时间小，或者找到可替代的截断量。这里仅得零场普通桥的停后部分。
