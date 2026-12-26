# 短偶极坏点与下一层一访代价的乘积

**研究推导，待复核。** 三维最近邻零场铁磁 XY，取自由磁化率端点 $\beta_\chi$。全格自由态记
$$
 G(x)=\langle z_0\bar z_x\rangle,\quad g_l=G(le_1),\quad
 X_l=\sum_{Q_l}G,\quad a_l=X_l/l^3,\quad
 b_l=\langle z_0^2\bar z_{le_1}^2\rangle^{1/2},\quad q_l=b_l/g_l,
 \qquad Q_l=[-l,l]^3\cap\mathbb Z^3.
$$
取 $0<\eta\le1/2$，仅在一枚二进外尺度 $R$ 上要求
$$
            X_l/X_R\le C_0(l/R)^{1+\eta}\qquad(1\le l\le R).          \tag{1}
$$
固定 $3-\eta<\rho<3$。写
$B(l)=\max_{1\le k\le l,\ k\ {\rm dyadic}}(k/l)^\rho b_k$，与全整数最大值可比。由[两向纪录比较 (1)](../winding/record.md)得 $B(R)\asymp b_R$、$g_R\asymp a_R$。任一 $B(k)=b_k$ 的尺度 $k$ 及其固定倍率，普通二点、真二荷和无限臂有[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)。

## 弱外端的结论

取[停后时间](../../non-gaussianity/radius/adaptive.md)的有限图条件。$D=Q_{\lfloor C_1 R\rfloor}$，$C_1\ge1$ 固定，$N=R^3$。边耦合 $0\le J\le\beta_\chi$，在 $Q_{L R}$ 内完整，$L$ 足够大固定，$w$ 在此大盒以外。用 $C_J$ 表归一复荷矩，写
$$
   F_{xy}=C_J(x-y),\quad H_{ab}(x)=C_J(2x-a-b),\quad
   h_x=F_{wx},\quad H=\sum_{t\in D} h_t>0 .
$$
以 $H^{-1}\sum_{t\in D}\mu^J_{wt}$ 取普通桥，$\mu$ 的质量为普通点积二点。沿步列读出任意前缀及其时间，$F^p$ 为余图二点，包含两端剩余半径。对二进 $h\le c_*R$，$v(x)=x+h e_1$，定义
$$
 \mathcal B_h=\{x\in D:F^p_{x v(x)}<g_h/4\},\qquad
                   Q(h)=\max\{1,B(h)/(q_R g_h)\}.
$$
$c_*>0$ 取固定小常数。则
$$
\boxed{\qquad
        \frac{\mathbb E|\mathcal B_h|}{N}\, Q(h)\le C (h/R)^\eta .
       \qquad}                                                       \tag{2}
$$
这里 $Q(h/2)\le 2^\rho Q(h)$，故 (2) 也控制下一层的代价。常数独立于 $H$，允许 $H$ 任意小。没有使用磁高斯条件或单臂的全历史指数。

## 两根交叉配对保留为同号四点

在任意有限铁磁 XY 图、任意四个点上有
$$
  0\le 2\int (F_{xv}-F^p_{xv})\,d\mu^J_{wt}
                     \le C_J(x+v-w-t).                             \tag{3}
$$
只要考虑完整桥，因为删减只会降低二点。按[两条链的时间分配](../../large-charge/rejoining.md#只披露首链)写出 $C_J(w+x-t-v)$ 和 $C_J(w+v-t-x)$ 的两种开链配对。指定 $w$ 连 $t$ 的质量在两项都是 $\int F^p_{xv}d\mu^J_{wt}$。另一配对在第一项为 $wv,xt$，第二项为 $wx,vt$。反转从 $w$ 出发的整条开链，两项恰好给出 $C_J(x+v-w-t)$ 的两个配对。反向时带标号的无向边、逐点配对分母和权重不变，重合位置仍按各自标签计。两原项之和由余弦 Ginibre 至少为 $2F_{wt}F_{xv}$，即得 (3)。与[普通坏点界 (2)](../../non-gaussianity/interior/adaptive.md#一个有限图不等式)相比，此处尚未将交叉的两条链独立放大。

下文把所有中心、短段和平移都放在 $D$ 的适当固定倍数盒内。该盒仍记为内区。可按需先定这些几何再定 $L$。由[内区二点与弱外端平均 (2)](../../non-gaussianity/radius/bound.md#固定倍率的准备)，在内区有 $F_{xy}\ge G(x-y)/2$、$\sum h_x\lesssim H$。所用结论只需 $R$ 的固定倍率比较。对 (3) 的右侧用普通配对，已得
$$
             \mathbb E|\mathcal B_h|/N\lesssim g_R/g_h .              \tag{4}
$$

## 保留一枚真二荷的短段

固定实现 $B(h)$ 的二进 $k\le h$，写 $d_k=b_k/a_k$。于是 $B(k)=b_k$。设 $u,u'$ 在中心内区，$|u-u'|_\infty\le k$。设 $V$ 为边长 $\asymp R$、距中心内区 $\asymp R$ 的辅助盒。另取与两者都相距 $\asymp R$ 的第二个同类盒 $V'$。以下对任一盒均成立。假设
$$
                            d_k\ge C_* q_R                           \tag{5}
$$
其中 $C_*$ 充分大。则对 $V$ 中至少一半的 $a$，**一切**另一锚点 $r$ 都有
$$
       C_J(u+u'-a-r)\lesssim
                      \big(H_{ar}(u)+H_{ar}(u')\big)/d_k .             \tag{6}
$$
关键是先保住一批可用的 $a$，不限制 $r$ 所在处或响应大小。

为证 (6)，对固定的 $y=u$ 或 $u'$，$2k\le |z-y|_\infty\le6k$，希望 $H_{az}(y)\gtrsim g_R b_k$。在全格，对每个这样的 $z$ 都成立。事实上无限臂比值 $t(\cdot)$ 在 $z-y$ 上与 $d_k$ 可比，在 $a-y$ 上与 $q_R$ 可比，故[三点下界 (2)](../drift/cone.md#小锥和两端)及 (5) 给
$$
       H^\infty_{az}(y)\ge
           G(a-y)G(z-y)|t(a-y)-t(z-y)|\gtrsim g_R b_k .             \tag{7}
$$

现证对每个固定 $y$，从全格换到 $J$ 的损失满足
$$
   \sum_{a\in V}\sum_{2k\le|z-y|_\infty\le6k}
         (H^\infty_{az}(y)-H_{az}(y))
                 \le C L^{-1/2} |V| k^3 g_R b_k .                     \tag{8}
$$
取自由盒 $\Lambda=Q_{\lfloor LR/2\rfloor}$。对任一 $j\in Q_k$，$\Lambda-j$ 包含在完整区。所以左边不大于把 $H_{az}(y)$ 换成 $H^{\Lambda}_{a+j,z+j}(y+j)$ 后的值，因全格平移不变，余图由 Ginibre 放大。对 $j$ 平均并放宽非负和，可用
$$
  \frac{C}{k^3}\sum_{A\in V+Q_k}\sum_{Z\in y+Q_{7k}}
                     \sum_{Y\in y+Q_k}(H^\infty_{AZ}(Y)-H^{\Lambda}_{AZ}(Y))
$$
作上界。取边长 $\asymp k$ 的胞 $D_0$ 包含两小盒，$A$ 与之相距 $\asymp R$。对固定 $A$，后两重求和至多为全格自由逼近盒内
$$
               2\sum_{Z\in D_0}\int T_{D_0}
                     \mathbf1_{\{\gamma\not\subset\Lambda\}}
                                           \,d\mu_{AZ}
$$
的上极限。这里用实际时间的一次标记及[留盒步列和时间的比较](../../non-gaussianity/interior/trial.md#在原图的自由内盒中保住一次标记)。出盒质量按六面反射至多 $C g_R/L$ 每端，见[内盒比较 (2)](../../non-gaussianity/speed/arm.md#在入盒后作三角)。另一方面，[近端平滑二阶矩 (1)](../../non-gaussianity/interiorbox/envelope.md#任意阶相对矩的全尺度平滑版)给
$$
          \sum_{Z\in D_0}\int T_{D_0}^2\,d\mu_{AZ}
                         \lesssim k^3 g_R(k^3 b_k)^2 .
$$
在自由逼近盒足够大时，$D_0$ 内的局部二点下界成立，且 $B(C k)\lesssim b_k$。将两界用 Cauchy 合并，除以 $k^3$ 后再求和 $A$ 即得 (8)。

取 $E=u+4k e_1+Q_k$。它对两端 $y$ 都在 (8) 的壳内。先固定 (7) 的常数，再把 $L$ 取得足够大，由 (8) 对至少一半 $a\in V$，能在 $E$ 中保留公共子集 $E_a$，$|E_a|\ge |E|/2$，使两端在此子集都有 $H_{az}(y)\gtrsim g_R b_k$。对这些 $a$，照[带背景的二访 (5)](../pole/split.md#二荷纪录处的一段)操作。具体取 $U(y,z)=C_J(y+z-a-r)$，$W_z=H_{az}(y)$，$F'_{zl}=C_J(a+z-y-l)$。对 $E_a$ 有
$$
 \begin{aligned}
    \left(\sum_z U(y,z)\right)^2
       &\le 4H_{ar}(y)\sum_z \frac{U(y,z)}{W_z}\sum_l F'_{zl},\\
    \sum_l F'_{zl}&\lesssim k^3 g_R a_k.
 \end{aligned}
$$
第二式用普通配对和盒和比较。故 $U(y,z)$ 的平均至多 $C H_{ar}(y)/d_k$。以 $a$ 作锚点，对 $z\in E_a$ 作[裂腿三角 (3)](../pole/split.md#裂腿三角和短段)，分母所用的 $F_{az}$ 与两端 $F_{ay}$ 都与 $g_R$ 可比，得到 (6)。若涉及重合的外标签，直接在带标号版本使用上述公式。对有界的 $k$，亦可用固定步数的局部换位直接得到 (6)。

## 从一小段到整根偶极

对相距 $h$ 的 $x,v=x+h e_1$，将线段等分为 $h/k$ 段。记
$$
               U_{ar}(u,u')=C_J(u+u'-a-r).
$$
先固定 $a\in V$，对 $r=w$ 及 $r=t\in D$ 均有
$$
             U_{ar}(x,v)\lesssim
                  \sum_{[u,u']} U_{ar}(u,u').                         \tag{9}
$$
确实 $U_{ar}(u,u')/(F_{au}F_{au'})$ 满足常数为一的三角，且全部 $F_{au}\asymp g_R$。不能在分段处对有常数的比较直接迭代。

对于每小段，另外取 $a'\in V'$，差方向交换给
$$
 U_{ar}(u,u') F_{u a'}
      \le U_{a'r}(u,u') F_{u a}+ U_{a'a}(u,u')F_{u r} .
$$
在该段可用的 $a'$ 中平均，按 (6) 及 $H_{a'a}(y)\lesssim g_R b_R$，得
$$
        U_{ar}(u,u')\lesssim
        d_k^{-1}\left(\frac1N\sum_{a'\in V'}
            (H_{a'r}(u)+H_{a'r}(u'))+ b_R F_{ur}\right).             \tag{10}
$$
这里 $H_{a'a}(y)$ 先按 Ginibre 恢复到全格，再用[近腿上界 (1)](../../embedding/association/residence-power.md#结论)。因此每段分别选多数锚点即可。

对 $r=w$，(10) 在 $x\in D$ 上的和至多 $C H b_R/d_k$。事实上段端 $u,u'$ 都是 $x$ 的确定平移，且由[大盒一次矩](../../non-gaussianity/interiorbox/envelope.md#任意阶相对矩的全尺度平滑版)，
$\sum_{y,a'}H_{a'w}(y)\lesssim H N b_R$，盒取包含全部端的内区，使用 $\sum h_y\lesssim H$。对 $r=t$，固定 $x$ 后在 $t\in D$ 上的和至多 $C N g_R b_R/d_k$。此时 $\sum_t F_{ut}\lesssim X_R$，且
$$
          \sum_{t\in D}H_{a't}(y)
                  \lesssim g_R\sum_{t\in D} B(1\vee |y-t|_\infty)
                  \lesssim g_R N b_R ,
$$
用近腿上界和 $\rho<3$。重合时 $B(1)$ 可用常数替换。

最后一次交换为
$$
        C_J(x+v-w-t) F_{x a}
               \le U_{aw}(x,v) F_{xt}+U_{at}(x,v)h_x .
$$
由上述两种求和、(9) 及 $\sum_t F_{xt}\lesssim N g_R$ 得
$$
        \sum_{x,t\in D} C_J(x+v(x)-w-t)
                    \lesssim H N b_R(h/k)/d_k.                       \tag{11}
$$
未满足 (5) 时 (11) 也成立，因为普通配对已给 $C H N g_R$，而 $d_k\le C_*q_R$。整个计算只在含 $w$ 的腿保留真图，没有以全格的远端代替 $H$。

## 乘积给出的正幂

代 (11) 到 (3) 并除以 $H N g_h$。于是按 $B(h)=(k/h)^\rho b_k$，
$$
 \begin{aligned}
   \frac{\mathbb E|\mathcal B_h|}{N}\frac{B(h)}{q_R g_h}
    &\lesssim \frac{g_R a_k}{g_h^2}(k/h)^{\rho-1}\\
    &\lesssim (h/R)^2 (R/k)^{2-\eta}(k/h)^{\rho-1}
            =(h/R)^\eta (k/h)^{\rho-3+\eta}
            \le (h/R)^\eta .
 \end{aligned}
$$
这里 $g_h/g_R\gtrsim R/h$ 用[轴值比较 (6)](../../continuity/prediction.md#逐点的尺度比较)，$a_k/a_R\lesssim(R/k)^{2-\eta}$ 用 (1)。加上 (4) 即为 (2)。此处不要求 $g_h$ 与 $a_h$ 可比。
