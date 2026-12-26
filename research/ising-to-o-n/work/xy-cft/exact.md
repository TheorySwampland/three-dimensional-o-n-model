# 两团宽度独立的原格同号四点

**研究推导，待复核。** 三维最近邻零场铁磁 XY 在 $\beta_\chi$ 的全格自由态。沿用[二荷纪录上的融合比较](pole/exponent.md)，写
$$
 C(P)=\langle z^P\rangle,\quad G(v)=C(v-0),\quad
 a_l=l^{-3}\sum_{Q_l}G,\quad b_l=\sqrt{C(2le_1-2\cdot0)},\quad
 d_l=b_l/a_l .
$$
点在荷表中表示一枚正标签。$Q_l$ 为半径 $l$ 的最大范数格盒。设 $r,s,R$ 是二进半径，$64\max(r,s)\le R$。只在这三处要求同一组 $3/2<\rho<3,\ C_*<\infty$ 下
$$
                \max_{1\le j\le l}(j/l)^\rho b_j\le C_* b_l ,
                   \qquad l=r,s,R.                                 \tag{1}
$$
不预设极限唯一性、尺度协变或反演。

## 结论

取 $|w|_\infty=R$。负腿用支在 $Q_{3r}$ 的概率权 $f$，正腿用支在 $w+Q_{3s}$ 的概率权 $g$。两者在同心的 $5/2$ 倍小盒上分别至少为 $c_0r^{-3},c_0s^{-3}$。记 $Z(f)=\sum f_i z_i$，则有
$$
 \boxed{\qquad
      E[Z(g)^2\overline{Z(f)}^2]\asymp\frac{b_R^2}{d_r d_s},
      \qquad
      1-\frac{\Lambda(g,f)}{G(g,f)}
                        \asymp\frac{d_R}{d_r}\frac{d_R}{d_s}.
       \qquad}                                                      \tag{2}
$$
常数只依赖 (1) 的参数、$c_0$ 及模型。上界逐点成立，无须密度下界。两团可在不同方向、用完全不同的宽度收缩。下界用了正窗平均，未断言任意四枚单点都能给此下界。

## 先打开远端

记 $a=a_r,\ b=b_r,\ A=a_R,\ B=b_R$。对 $x,x'$ 在正团、$i,j$ 在负团或其固定小倍增厚内，置
$$
        U(i,j)=C(x+x'-i-j),\qquad K_i=U(i,i),\qquad
        L_0=B^2/d_s,\quad L=L_0/d_r.
$$
横线表示按 $g\otimes g$ 对 $x,x'$ 平均。三项基本界是
$$
          K_i\lesssim L_0,\qquad \overline{K_i}\gtrsim L_0,
                 \qquad U(i,j)\lesssim L.                          \tag{3}
$$
前两项就是[单个远二荷的估计 (1)](pole/exponent.md#结论)。说明第二项对 $i$ 的一致性。其中的远点 $4Re_1$ 只在由 $I$ 下界推等宽反射 $M$ 下界时需用指定反射。在 $I$ 自身的证明中，把正团平移回原点，以 $i-w$ 为远点，所有远近边仍有 $G\asymp A,\ K\asymp B^2$。这是 (1) 的[固定倍率比较](../embedding/association/residence-power.md#结论)。辅助偶极的误差只用该比较及短边界，[远标矩](pole/exponent.md#远标之后保留同一远二荷的费用)的切链和反向交换均不要求远腿方向，故所给下界成立。

第三项若 $d_R/d_r$ 充分小，由[裂腿单段 (4)](pole/split.md#二荷纪录处的一段)和两端 $K$ 的上界得到，段宽取覆盖这两点的 $O(r)$。若所需外部间隙不足，$R/r$ 在固定范围，故 $d_R/d_r\asymp1$。在 $d_R/d_r$ 不小的情形，交换两团用单段，保留的近端三点各至多 $C A B$，得到 $U\lesssim AB/d_s\lesssim L$。若 $d_R/d_s$ 也不小，直接用 Wick 上界。固定倍率处的历史条件允许放大常数。这些界亦适用于下文的近端辅助腿。

## 直接标记通往指定负腿的一条路

取 $u,v$ 分别在 $2re_1+Q_{r/16}$ 和 $Q_{r/16}$，令
$$
             D_v=\{y:\epsilon r\le |y-v|_\infty\le2\epsilon r\}
$$
且 $\epsilon>0$ 充分小，先考虑充分大的 $r$。用有限自由盒中[单层的真实配对](../dimer-hit/chain.md#xy-的单层界)，以 $\mu$ 记荷表 $x+x'-u-v$ 的配对测度，**不归一为概率**，其质量在热力学极限中为 $U(u,v)$。两条开放路中只有一条通往指定的 $v$，沿它从正端读向 $v$。令 $P_y$ 为此路在 $y$ 的接合数除以 $2+2d(y)$，其中 $d(y)$ 是该点的总配对数，$T=\sum_{y\in D_v}P_y$。有
$$
 J_y:=C(x+x'-2y+v-u)
         \ \le\ K_y G(u-v)+4\limsup_{\rm vol}\int P_y\,d\mu .
                                                                    \tag{4}
$$
确实在 $J_y$ 中若 $v$ 接到 $u$，按组抽取给第一项。否则 $v$ 接到一枚 $y$，另一枚 $y$ 接到 $x,x'$ 中的一枚。将这两条路在 $y$ 接回，再把 $v$ 改为负号，得到所选路上的一次接合。反向切开时单点积分由 $1/(2^d d!)$ 改为 $1/(2^{d+1}(d+1)!)$，多一条开放路给因子二，两个 $y$ 标签有两种分派。故得第二项。其余接合不动，$x=x'$ 时仍按标签区分。

令 $F_y=C(x-y+v-u)$。由[差向交换](../large-charge/dipole.md)，将 $K_y F_y$ 的差荷 $x'-y-v+u$ 从 $x'$ 发出，到 $y$ 或 $v$ 的两项给
$$
           K_y F_y\le G(x-y)J_y+H_{xv}(y) U(u,y),
          \qquad H_{xv}(y)=C(2y-x-v).
$$
按[远标后的短偶极](../large-charge/gaussmark.md#尺度准备)，取小固定 $\epsilon$ 使 $F_y\ge 2G(x-y)G(u-v)+c A a$。也可直接用
$F_y\ge G(x-u)G(v-y)-G(x-v)G(u-y)$ 及 $G(v-y)\gtrsim a/\epsilon$。后者由 $g_r\asymp a$ 和[逐点尺度比较](../continuity/prediction.md)得到。由 (1) 的[任意近尺度界](../non-gaussianity/twoplane/regular.md)有 $H_{xv}(y)\lesssim A b$。合并 (4)，对 $y$ 均匀平均，得
$$
    a\operatorname{av}_{y\in D_v} K_y
       \lesssim r^{-3}\limsup_{\rm vol}\int T\,d\mu
                + b\operatorname{av}_{y\in D_v}U(u,y).              \tag{5}
$$

## 不等宽时的标记矩

固定奇数 $m\ge3$ 使 $m(3-\rho)>3$。有
$$
               \limsup_{\rm vol}\int T^m\,d\mu
                                  \lesssim L (r^3 b)^m.             \tag{6}
$$
给出把[单个远标](pole/exponent.md#远标之后保留同一远二荷的费用)改成两条远腿的细节。在指定的路上切开 $m$ 处互距至少 $l$ 的接合，按实际顺序奇位集合 $I$ 放负双荷、偶位集合 $J$ 放正双荷，末端 $v$ 改为正，未选的路原样不动。每段两端仍异号。由接回的唯一性，只需对每个次序上界
$$
              C(P),\quad P=x+x'-2\sum_{i\in I}i
                                      +2\sum_{j\in J}j-u+v .
$$
用[奇数近标的辅助表](drift/visits.md#一条辅助远边和-n-1-枚短偶极)，$n=(m+1)/2,\ b[l]=b(r/l)^\rho$。在 $I$ 中保留一枚 $w_0$，对其余 $i$ 放小偶极 $p_i-i$，$D=G(p_i-i)$，其中位移为 $\lfloor l/M_0\rfloor e_1$，$M_0$ 固定充分大。取
$$
                 Q=x-w_0+\sum_{i\in I\setminus\{w_0\}}(p_i-i).
$$
当 $l$ 充分大，仍有 $C(Q)\gtrsim A D^{n-1}$，$D\lesssim a(r/l)^\rho$。对 $P,Q$ 从 $x'$ 交换到 $t$，两份输出上界如下。
$$
 \begin{array}{c|c|c}
 t&C(P-x'+t)&C(Q+x'-t)\\ \hline
 t\in I& C A D b[l]^{m-1}
                  &C(L_0D^{n-1}+L b[l]D^{n-2})\\
 t=u& C A b[l]^m &C L D^{n-1}\\
 t=p_i& C A D b[l]^m &C L D^{n-2}
 \end{array}
$$
中列只剩 $x$ 一枚远腿，完全是[单远端界 (6)](drift/visits.md)。末列后两行将 $x,x'$ 连同其两枚实际伙伴一起抽为一组，该组按 (3) 至多 $C L$。首行写作 $x+x'-2t+E$，$E$ 有 $n-1$ 对普通腿，与 $x-t$ 再作一次交换。到 $t$ 得 $K_t$ 乘 $C(x-t+E)$，到 $E$ 的负腿 $j$ 得 $U(t,j)$ 乘 $C(x-2t+E+j)$。前一项以 $L_0$ 计，后一项以 $L$ 计，另份用普通配对或单远端界，除回 $G(x-t)\asymp A$ 即得表中首行。

因 $L_0 D\lesssim L b[l]$，各行乘积除以辅助分母均至多 $C_m L b[l]^m$。有界 $l$ 时直接抽出远两腿及其两枚近伙伴，余项至多一，$b[l]\gtrsim1$。总质量按 (3) 至多 $C L$，故按[同一分格](drift/visits.md#从格胞返回磁矩)把标记间距放开即可，递推的小尺度幂仍为 $m(3-\rho)-3$。这证明 (6)。

## 求和与两次分裂

记 $M=E[Z(g)^2\overline{Z(f)}^2]$。对 (5) 在两枚正腿上取横线平均，在 $u,v$ 的两个盒中独立均匀平均。$(u,v)$ 及 $(u,y)$ 的联合质量均被 $C f\otimes f$ 控制。故 $\mu$ 的平均总质量及最后一个 $U$ 的均值至多为 $C M$。由 (3)、(6) 和 Hölder，
$$
              a L_0\lesssim b(M^{1-1/m} L^{1/m}+M).
$$
左侧等于 $bL$，故 $M\gtrsim L$。若 $r$ 有界，只保留 $u=v=0$ 并用 (3) 即可。最后 $G(g,f)\asymp A$，以[参数平方和](pole/split.md#首参数和首根留数)得 (2) 第二项。

还可让同一团的两枚腿用**不同**的正窗，分别在直径 $O(r)$ 团内各含一枚半径 $\asymp r$ 的下界小盒，正团同理用 $s$，两团仍保持上述远距。固定正团位置后，对负团第一只小盒内的两个点 $u,v$ 和第二只小盒内任一点 $z$，用[裂腿三角 (3)](pole/split.md#裂腿三角和短段)及 $G(x-\cdot)\asymp A$，得
$$
                    U(u,v)\lesssim U(u,z)+U(z,v).
$$
在两个盒内分别均匀平均，将第一盒的自配对下界传给两盒互配。正团再用一次。各小盒的尺度若与 $r,s$ 差固定倍数，缩到其内的二进半径即可，(1) 仍在常数放宽下成立。这给出不同四窗的第一项估计。

## 连续场的两个独立碰撞参数

只在此节假设按一枚探针归一有非零全格距弱极限。沿用[二荷指数](pole/exponent.md#一个固定倍率序列决定真二荷指数) $0<\alpha\le 3/2-2\Delta$。用单位距离的两个中心，负团和正团分别按概率将固定非零非负光滑紧支窗收缩到宽度 $u,v$。两团的中心与每枚窗的支撑直径、离本团中心的距离都按各自的宽度换元。对每个充分小的 $u,v>0$，复磁场单位取 $G(x)=|x|^{-2\Delta}$，有
$$
 \boxed{\qquad
      E[Z(g_v)^2\overline{Z(f_u)}^2]\asymp (uv)^\alpha,
       \qquad
      1-\frac{\Lambda(g_v,f_u)}{G(g_v,f_u)}\asymp (uv)^\alpha .
       \qquad}                                                      \tag{7}
$$
第一项允许四窗各自独立选形状。常数对两宽度及其比值一致。

事实上[普通二点的严格增长](pole/history.md)使每个半径均满足 (1)。先固定两个宽度，取中心轴向距离 $R=2^N$，把两团包在常数倍的二进半径内，另在每枚窗的正区域放入宽度同阶的二进内盒。盒中心允许取最近格点，远间距仍在固定倍率内。故 (2) 的上下界都可用，磁场归一只需再除 $A^2$。对 $u\asymp 2^{-i}, v\asymp 2^{-j}$，先固定 $i,j$ 后送 $N\to\infty$，[有界加性误差 (4)–(5)](pole/exponent.md#一个固定倍率序列决定真二荷指数)使两个比值的所有聚值各与 $2^{-\alpha i},2^{-\alpha j}$ 可比，常数不依赖 $i,j$。得 (7) 第一式，第二式也可直接在极限场用首根与平方和。旋转与伸缩处理其它中心方向。此处并未得出除去 $(uv)^\alpha$ 以后的常数极限。
