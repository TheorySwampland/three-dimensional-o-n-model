# 有限次反射控制外场内区的真二荷

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。把[任意外场的内区估计](../../../ising-to-o-n/work/xy-cft/amplitude/interior.md)放到单个普通增长纪录上。这里没有全格距极限，也不假定各内尺度有普通或二荷的固定倍率比较。三维体积使二荷的历史指数可以超过二。问题是辅助偶极递推中的一个六点小分母。用固定次数的局部反射把这个损失开方，再由当地磁化的小量吸收。

## 范围

议定 $\rho\in(3/2,3)$，以零场全格轴值定义
$$
 \begin{aligned}
 G(x)&=\langle z_0\bar z_x\rangle_0,\qquad g_l=G(le_1),\\
 b_l&=\sqrt{\langle z_0^2\bar z_{le_1}^2\rangle_0},\qquad
 L_l=\max_{1\le i\le l}(i/l)^\rho b_i .
 \end{aligned}
$$
于是 $L_l$ 递减，$L_i/L_l\le(l/i)^\rho$ 对 $i\le l$ 成立。设 $1\le s\le R/1000$，有固定 $q,C_0<\infty$ 使
$$
       g_l/g_s\le C_0(s/l)^q\quad(1\le l\le s),\qquad
       w=W_{\lfloor R/4\rfloor}\le\epsilon\sqrt{g_s}.                \tag{1}
$$
$W_r$ 是 $Q_r$ 外全正边界下的中心磁化。给定 $q,C_0,\rho$，只须 $\epsilon>0$ 充分小。任意自由子图，普通边不超过 $\beta_\chi$，纵场 $h\ge0$ 仅在 $Q_R$ 外，$x,y\in Q_{\lfloor R/8\rfloor}$，有
$$
 \boxed{\begin{aligned}
   \langle z_x^2\bar z_y^2\rangle_h &\le C L_{|x-y|_\infty}^2
                                   &&(1\le|x-y|_\infty\le s),\\
   \langle z_x^2\rangle_h &\le C w L_l/\sqrt{g_l}
                                   &&(1\le l\le s).
 \end{aligned}}                                                      \tag{2}
$$
第二式只付一次磁化，够用于与 $s$ 可比的观察窗。若 $s$ 满足[普通历史 (1)](mother.md#在非高斯母尺度上从体窗传到薄支撑)，可取 $q=2-\eta$，且当 $\rho>3-\eta$ 时，$L_s\asymp b_s$ 由[纪录传递 (1)](../../../ising-to-o-n/work/xy-cft/winding/record.md#两方向的纪录传递)得到。

## 把待证上界留给更小半径

增边到全格。在有界外场下取自由穷竭，最后可单调升到硬场。用 $C_h(P)$ 记荷矩，非中性时在共同场点 $\star$ 补足。写
$$
        G^h_{xy}=C_h(x-y),\quad K^h_{xy}=C_h(2x-2y),\quad
        H^h_{ij}(x)=C_h(2x-i-j),\quad U_x=C_h(2x).
$$
在 $1\le r\le s$ 令 $D_r=\lfloor R/2\rfloor+100r$，取 $B\ge1$ 为使
$$
      K^h_{xy}\le B^2 L_r^2
      \quad (|x-y|_\infty=r,\ h\text{ 支于 }(x+Q_{D_r})^c)
                                                                       \tag{3}
$$
成立的最小数。固定 $s$ 后有限。若对 $h$ 作关于 $\vartheta$ 的对称放大 $h'=h\vee h\circ\vartheta$，则所有荷矩按 Ginibre 不减。在 $x$ 处可用的无场半径只损失 $|\vartheta x-x|_\infty$。选用的镜面均为坐标整面、半整面和整数对角面，故这样的新场有[反射正性和同侧比较](../../../ising-to-o-n/work/xy-cft/amplitude/layer.md#层内的初步比较)。每次反射可用自己的放大场。

给定 (3) 的一对点，采用[把两点搬进小盒的反射](../../../ising-to-o-n/work/xy-cft/amplitude/interior.md#向内搬一对点)。可先固定任意大的常数 $M$，再取两座相距与边长均可比于 $r/M$ 的小立方体 $A,A'$，同含于 $x$ 附近边长至多 $r/M$ 的立方体 $F$。原左侧至多为新场下 $K_{ij}$ 在 $A\times A'$ 的平均。新场可以统一取 $t\mathbf1_{(x+Q_{D_r-12r})^c}$，$t$ 为原场上界。具体先把位移移上主轴，再缩短至三个指定小正分量之和，以两次对角反射拆开，最后靠平移把第一端也遍历小盒。有限小 $r$ 只用 $K\le1$，下文取 $r$ 充分大。

下面的计算使用此新场及其局部对称放大。所有新增点和移镜的累计损失均选到小于 $r/4$，因此任一新点处的无场半径仍超过 $D_l$ 对 $l\le r/2$ 成立。所用磁化均至多 $w$。对间距至多 $s/3$ 的位置，
$$
       G(i-j)\le G^h_{ij}\le G(i-j)+w^2\le 2G(i-j) .                \tag{4}
$$
这里用[正场标签分解](../../../ising-to-o-n/work/xy-cft/amplitude/source.md#把二荷窗的矩带入正场)及 $G(i-j)\ge g_{|i-j|_1}$。另有 $g_s/g_l\lesssim l/s$，由[单点远近比较](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)。

对 $i\in F$ 取同轴相距 $l=\lfloor r/8\rfloor$ 的 $j$，先把场关于两点中垂面对称放大。用[同号三角和反射 Cauchy](../../../ising-to-o-n/work/xy-cft/amplitude/layer.md#层内的初步比较)，同一放大场下
$$
      U_iG^h_{ij}\le 2w H^h_{\star j}(i)
                      \le 2w\sqrt{K^h_{ij}G^h_{ij}} .
$$
返回原场，(3) 给
$$
      U_i\le C B L_r e_r,\qquad
      e_r=w/\sqrt{g_r}\le C\epsilon(r/s)^{1/2}.                     \tag{5}
$$
由 $G^h_{ij}\ge g_l$ 得到分母，下界不需要 $g_{r/8}\lesssim g_r$。

## 六点的损失只留任意小幂

选 $\nu>0$ 充分小，使 $\nu<\min(3-\rho,1/8)$。取固定整数 $J\ge1$ 使 $q2^{-J}\le\nu$。以下在边长 $n\le r/M$ 的子盒中，给定固定 $0<\delta<1$ 和整数 $\delta n\le l\le n$。所有基本位置相距至少 $l$。允许以下计算所需的附加点。每轮反射后，距离至多为此前最大距离的固定倍，定下 $J$ 后将 $M$ 取充分大，保证上一节的余量。特别以下没有让次数随 $R$ 增大。

有逐腿上界
$$
              H^h_{ij}(u)\le C B L_l
                         \sqrt{G(u-i)G(u-j)}
                \qquad(|u-i|_\infty,|u-j|_\infty\ge l).             \tag{6}
$$
只用于直径小于 $r/4$ 的上述局部点。按[逐腿反射 (4)–(6)](../../../ising-to-o-n/work/large-charge/pointmirror.md#反射和链)取长度至多十的链，内部点到 $u$ 的一范数不超过 $3\lfloor l/8\rfloor$。在**原场**先用该文 (5)，各普通腿因子按 (4) 换成零场。对每个单段 $p,p'$ 再分别把场关于该段的镜面对称放大。反射平方中的双荷距离为 $\lfloor l/8\rfloor$，由 (3) 支付 $C B^2 L_l^2$。另一个平方用普通 Wick 及反射 Cauchy，上界至多
$2G^h_{p,\vartheta p}G^h_{p',\vartheta p'}$。由 (4) 与[所选镜面的几何](../../../ising-to-o-n/work/large-charge/pointmirror.md#转向链的几何)，至多为 $8G(u-p)G(u-p')$。所以原来的链估计照用，得 (6)。有界 $l$ 用普通同号上界处理。

对四个两两相距至少 $l$ 的点，写 $D=u-v,\ A'=i-j$，此处 $A'$ 表荷差。要用的估计是
$$
       C_h(2D+A')\le C_{\delta,J}
                  B^2 L_l^2 g_l (s/n)^\nu .                         \tag{7}
$$
先用[双向交换 (7)](../../../ising-to-o-n/work/large-charge/pointmirror.md#两个方向的六点交换)，
$$
 \left| G^h_{uv} C_h(2D+A')-K^h_{uv}C_h(D+A')\right|
                       \le H^h_{vj}(u)H^h_{ui}(v).
$$
由 (6)、(4)、普通 Wick 及 (3) 得粗界
$$
       C_h(2D+A')\le C B^2 L_l^2 g_l
                                  (1+g_l/G^h_{uv}) .                \tag{8}
$$
这在两中心为轴向间距 $l$ 时已够。一般时括号至多 $C_\delta(s/n)^q$。若 $G^h_{uv}\ge g_l/2$ 仍已够。否则令 $u=0,\ v=(D_1,b,d)$，$D_1\ge l,\ b\ge0$，取暂用的两枚横向端
$j_0=u-le_2,\ i_0=v+le_2$，$A_0=i_0-j_0$。则
$$
                 C_h(D+A_0)\ge C_0(D+A_0)\ge 3g_l^2/4 .           \tag{9}
$$
这里 $C_0(\cdot)$ 表零场矩。末步是[横向辅助点 (10)](../../../ising-to-o-n/work/large-charge/pointmirror.md#利用两个横向辅助点控制荷比)，用 $G(u-v)\le G^h_{uv}<g_l/2$。

把 $C_h(2D+A_0)$ 看作 $z_u^2\bar z_{j_0}$ 和 $z_v^2\bar z_{i_0}$ 的共轭关联。关于 $x_1=l/2$ 增场至对称后，作反射 Cauchy。近端平方是边长 $l$ 的正方形，由 (8) 至多为 $C B^2 L_l^2 g_l$。远端平方仍是同类六点，两中心轴向间距 $2D_1-l\ge l$，各有一枚在同平面、相距 $l$ 的横向端。再在远端平方上取距其中一端 $l/2$ 的镜面，作同样的对称放大和反射。重复共 $J$ 次，最后的远端平方用 (8) 的粗界。所有间距和对称化损失之和均至多 $C_J n$，事先使 $M>100 C_J$ 即有上述余量。于是
$$
       C_h(2D+A_0)
           \le C_{\delta,J} B^2 L_l^2 g_l(s/n)^{q 2^{-J}} .
$$
此处没有使用非平移不变外场中的镜面范数单调。对 $A_0$ 用双向交换的另一个方向，结合 (9) 与 (6)，得到
$$
     K^h_{uv}/G^h_{uv}
          \le C_{\delta,J} B^2 L_l^2 g_l^{-1} (s/n)^\nu .
$$
将此式用于原先 $A'$ 的交换式，$C_h(D+A')\lesssim g_l^2$，其余两三点的乘积保留 $G(u-v)$，即得 (7)。

## 分格和吸收

在上述子盒中若 $p$ 枚双荷间距至少 $\delta n$，符号任意且总荷零，则
$$
       C_h\left(\sum_{i=1}^p\pm2x_i\right)
              \le C_{p,\delta}\,[B L_n (s/n)^\nu]^p .              \tag{10}
$$
沿用[短偶极递推](../../../ising-to-o-n/work/large-charge/onefar.md#固定倍率和多标记比较)与[保留实际普通腿](../../../ising-to-o-n/work/xy-cft/amplitude/envelope.md#只取一种短偶极宽度)。取统一的辅助宽度 $l=\lfloor c n\rfloor$，$c>0$ 依赖 $p,\delta$，充分小使 $g_l\ge C_*(p+2)^4 g_{\lfloor\delta n/2\rfloor}$。由 (4) 和短偶极内的普通腿下界，每份辅助背景配分至少是 $g_l$ 的相应次幂的一半。每枚普通腿取权 $\sqrt{g_l}$，双荷取权 $B L_n(s/n)^\nu$。单双荷的两名伙伴由 (6) 控制，两枚异号双荷各带反号辅助腿时由 (7) 控制，允许把分离比例换成 $c/2$。辅助点始终用原指定的一个，故一次交换至多在第二份留下这两枚双荷，第一份双荷数下降。新增普通腿的权由背景分母消去。整个递推没有将 $g_l$ 换回 $g_n$。有界 $n$ 可直接用常数。

取 $p\ge4$ 为充分大的固定偶数，使 $p(3-\rho-\nu)>3$。在有限自由穷竭图取从全场到全场的有序实路，$T_i$ 为它在点 $i$ 的绝对时间，$P_k(E)$ 表 $\int(\sum_{i\in E} T_i)^k\,d\mu_{hh,h}$ 的穷竭上极限。这里 $\mu$ 非归一，不用整图总质量有界。由[同一场路交替切口 (5)–(6)](../../../ising-to-o-n/work/xy-cft/amplitude/layer.md#一条场路穿过多个标记)及 (5)，
$$
 \begin{aligned}
       P_1(F)&\le C B e_r r^3 L_r ,\\
       P_p(F)&\le C_p[B r^3 L_r(s/r)^\nu]^p .
 \end{aligned}                                                      \tag{11}
$$
为说明次式，在边长 $n$ 的子格上按 $T_i$ 比例独立抽 $p$ 点。若互距至少 $n/L$ 的概率不小于一半，用 (10) 及交替切口。否则必有边长 $n/L$ 的子格承载固定比例的总时间。对边长为 $L$ 的整数幂的方格，递推因子为 $C_p L^3$，单位 $n^3 L_n(s/n)^\nu$ 到下一层至多乘 $L^{-(3-\rho-\nu)}$，故可先固定 $L$ 使递推收敛。底层用 $T_i^p\le T_i$。一般边长覆盖以有界多个小格，所有计算可在 $F$ 的一个固定倍内进行，预先将 $M$ 放大。恢复 $r$ 为单位只改依赖 $M$ 的常数。

先在有限图插值再取上极限，以 (5) 得
$$
       P_2(F)\le C (B r^3 L_r)^2
        \epsilon^{(p-2)/(p-1)}
        (r/s)^{((p-2)/2-p\nu)/(p-1)}
       \le C (B r^3 L_r)^2 \epsilon^{(p-2)/(p-1)} .                 \tag{12}
$$
最后在两座小盒上平均所引切口式 (5)。两条直配用撤场的 $C_M L_r^2$。一条直配用 $C_M r^{-6} P_2(F)$。无直配用 (5) 的两个 $U$。由移镜比较，(3) 中原二点至多
$$
             C L_r^2[1+B^2\epsilon^{(p-2)/(p-1)}] .
$$
大常数只依赖先固定的参数。取上确界、选 $\epsilon$ 足够小，即得 $B\le C$。这给 (2) 第一式。对 (2) 的 $x$，任取 $l\le s$ 作同轴中垂面放大，余量足够在间距 $l$ 处直接用 (3)。同 (5) 的推导给 (2) 第二式。
