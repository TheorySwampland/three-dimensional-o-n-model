# 双开迹的共同访问及其临界下界

**研究推导，待复核。** 取[带标记闭圈](strand.md)的三维零场自由 XY，$\beta_\chi$，先只要求非零全格距磁场极限 W。记 $x=0,\ b=Re_1$，
$$
    H(i,j)=C(2x-i-j),\qquad T(i,j,k)=C(3x-i-j-k),
    \qquad g_R=k_1(R),\quad b_R=\sqrt{k_2(R)},\quad
    \gamma_R^2=k_3(R)g_R/b_R^4,\quad W_R=R^3 b_R^2 .
$$
本页 $b$ 无下标是点。令 $\mathcal M_R=\{z:\|z-b/2\|_\infty<R/32\}$。取差方向的两条开迹，记 $\mathcal N_R$ 为其中在 $\mathcal M_R$ 共同访问的不同点数。若 $D_2=3/2$，则
$$
                 \boxed{\quad \limsup_{j\to\infty}
                         \mathbb E_*\mathcal N_{2^j}>0 .\quad}       \tag{1}
$$
这里尚未给出正概率的下界。

## 同一点的精确公式

在有限自由图取两份独立有向物理流，源为 $3x-3b,\ x-b$，各按自己的总质量归一。将第二份反向后合并，逐点均匀配对入出半边，外标签在 $x,b$ 分别有两枚，得两条 $x\to b$ 开迹。这就是[两枚标记](strand.md#带两枚标记的闭圈)切开的两段在差方向的读法。对任意 $z\notin\{x,b\}$，
$$
     \boxed{\qquad
       \Pr_*\{\text{两条均访问 }z\}
                =\frac{C(3x-b-2z)\ C(3b-x-2z)}
                             {k_3(R)\,g_R}.
                \qquad}                                            \tag{2}
$$
右侧有限图中分母按实际端点解释。分子也就是[三种次序中](strand.md#三个正项)的同号 $x,b$ 读数取 $z=w$ 时乘回分母。

证明只用拆点。固定无向重数和和方向定向，差向源为 $2x-2b$。除 $z$ 外配齐差向半边，$z$ 不配。两开迹都到 $z$ 等价于四个外端都通到 $z$，因为一条不碰 $z$ 的路仍会把一枚 $x$ 与一枚 $b$ 直接配齐。把从 $z$ 到两枚 $b$ 的段及端头反向，得到差向源 $2x+2b-4z$。新表的四个外端都朝同一方向，必然都到 $z$，故反向是双射。$z$ 的局部配对事先或事后全部求和都为一，其他半度阶乘不变。将和方向源 $4x-4b$ 与新差向源还原两物理副本即得 (2)。无限体积的有限点求和使用自由极限。

## 以三枚普通腿的平均作振幅

固定宏观厚壳 $E_r=\{w:c_* r\le |w|_\infty\le C_*r\}$，$c_*>0$ 足够小，$C_*<\infty$ 足够大。以下出现的固定倍厚壳均包在其中。置
$$
       M_r=\frac{\operatorname{av}_{i,j,k\in E_r} T(i,j,k)}
                          {b_r^2 g_r} .
$$
各槽独立均匀平均。对 $z\in\mathcal M_R$ 有
$$
    \boxed{\qquad
       C(3x-b-2z)\gtrsim b_R^3\max(M_R,\gamma_R^2).
          \qquad}                                                  \tag{3}
$$
两端同时交换后也如此，因厚壳按格点反射不变。

第二项用[经另一端的一访](shell.md#经另一端的一访)，在背景 $2x-2z$ 上从 $x$ 经 $z$ 到 $b$，
$$
      C(3x-2z-b)\ge
        \frac{C(3x-3z)\, C(2x-z-b)}{C(2x-2z)} .
$$
$|x-z|_1\le R$，由[各荷的轴比较 (1)](../../embedding/association/harmonic-array.md#全部谐波的同侧比较)，第一因子至少 $k_3(R)$。另一三点用[有限普通桥](../../embedding/association/harmonic-bridge.md#结论)至少 $c b_R g_R$，分母至多 $C b_R^2$，故得第二项。

为证第一项，在背景 $B=2x-b-z$ 上考虑由 $x$ 到 $z$ 的[开迹一访和双访 (1)](../../switch/background.md#定理)。记 $D_{uv}=C(B+u-v)/C(B)$。对 $w,w'\in E_R$，
$$
 \begin{split}
       D_{wz}&\gtrsim (b_R/g_R)(G(w-b)+G(w-z)),\\
       D_{ww'}&\lesssim G(w-w')+G(w-b)+G(w-z).
 \end{split}                                                       \tag{4}
$$
第二行把 $2x$ 及其两个实际伙伴当一组，代价至多 $C b_R g_R$，余对有三种选择，除以 $C(B)\asymp b_R g_R$ 即得。

第一行的分子是 $C(2x-2z+w-b)$。先设 $w$ 距 $z$ 至少 $\delta R$。由双副本乘积下界作用于 $2x-2z,w-b$，只须控制反号项至多 $C_\delta b_R^2(G(w-b)+g_R)$。这由[六点交换](../pole/interval.md#四个窄团的相对误差)
$$
 \begin{split}
 G(x-z)C(2x-2z+b-w)
 \ \le\ & C(2x-2z) C(x+b-z-w)\\
         &+ C(2x-z-w) C(2z-x-b)
 \end{split}
$$
及普通 Wick、三点上界即得。因 $G(w-b)\gtrsim g_R$，这处理了第一种情形。

若 $h=1\vee|w-z|<\delta R$，则
$$
      C(x+w-2z)\asymp g_R b_h .
$$
这是[经另一端的一访](shell.md#经另一端的一访)中三角两侧的比较，$w=z$ 时直接成立。六点交换的另一个方向给
$$
 \begin{split}
 G(x-z) C(2x-2z+w-b)
  \ \ge\ & C(2x-z-b) C(2z-x-w)\\
         &- C(2x-2z) C(x+w-z-b).
 \end{split}
$$
第一项至少 $c b_R b_h g_R^2$，第二项至多 $C b_R^2 g_R g_h$，因 $b_R/g_R\ll b_h/g_h$ 可吸收。除回 $G(x-z) C(B)$ 给出 $D_{wz}\gtrsim b_h$，比 (4) 要求的还强。

以到达 $w$ 的事件乘 $1/D_{wz}$ 作加权双访，按[双访式 (5)](../pole/split.md#二荷纪录处的一段)，
$$
 \Big(\sum_w D_{xw}\Big)^2
       \le4D_{xz}\sum_{w}\frac{D_{xw}}{D_{wz}}
                                       \sum_{w'}D_{ww'} .
$$
两次求和都限在 $E_R$。由 (4) 及行和 $\sum_{w'}G(w-w')\lesssim |E_R|g_R$，可得
$$
        \operatorname{av}_{w\in E_R}T(b,z,w)
                          \lesssim (g_R/b_R)T(b,z,z) .
$$
最后对任意 $i,j,k\in E_R$ 由[差向开迹交换](../../large-charge/dipole.md#输入和交换)，
$$
       T(i,j,k) H(b,z)
            \le\sum_{\rm cyc} H(i,j) T(b,z,k).
$$
平均三个位置，$H(i,j)\lesssim b_R g_R\lesssim H(b,z)$，故得 (3)。

## 把平均振幅放进峰值和式

设 $D_2=3/2$。写 $t$ 遍满正整数二进半径。有某 $\epsilon>0$ 使每个充分大的二进 $R$ 满足
$$
          1\lesssim\sum_t
              \min(t/R,R/t)^\epsilon\, W_t M_t .                    \tag{5}
$$
证明修改[三荷壳的卷积下界](../pole/peak.md)。对有限异根损失
$$
      G(X-A)G(B-C)\le C(A+B-X-C)
                  +C_0\sum_w G(X-w) C(3w-A-B-C)
$$
取 $X,C$ 分别在 $\pm R e_1$ 的固定小比例盒，$A,B$ 分别在 $0,\delta R e_2$ 的更小比例盒，四者独立均匀。$\delta$ 充分小，故同号裂腿上界把第一项吸收，如原卷积证明。因 $X$ 的平均独立，$|w|\lesssim R$ 时平均 $G(X-w)$ 至多 $C g_R$。以下各项已除以左边单位 $g_R^2$。

若 $|w|\asymp t\ge4R$，先把 $w$ 移作原点。用一对距 $w$ 为 $t$ 固定倍、彼此分离的独立均匀辅助点 $p,q$，则
$$
     T(A,B,C) H(p,q)
                     \le\sum_{\rm cyc} H(A,B) T(C,p,q).
$$
这里及以下 $T,H$ 的所有位置改为相对 $w$ 的位移。三个 $H$ 分子均至多 $C b_t g_t$，分母至少 $c b_t g_t$。先对 $w$ 取均匀平均，给定 $C$ 时 $C-w$ 在厚壳的密度至多 $C_1 t^{-3}$，另两枚相对位移可独立选。这一步即使 $t\gg R$ 也不损失体积幂。取得上界 $C b_t^2 g_t M_t$，整壳至多 $C W_t M_t (g_t/g_R)^2$。

在 $|w|<4R$ 且离三个负端都有固定倍 $R$ 间距时，给定 $w$ 由三枚负端的独立平均，费用即 $C W_R M_R$。余下按离其中一个端的距离加一分为壳 $r\le R$，另两端仍在 $R$ 级。给定 $w$ 时原三个位置的平均可上界为常数乘 $(r/R)^3$ 再乘三枚独立平均，两远腿的相对位移在两个分离的 $R$ 级盒，近腿 $u$ 在 $r$ 级壳。对这三个平均，
$$
     \operatorname{av} T(u,v,z)
                     \lesssim b_r b_R g_R \sum_{r\le t\le R} M_t .  \tag{6}
$$
关键是[一近两远 (3)](../pole/peak.md#一近两远)中的交换可始终带着平均。把当前一对 $t$ 级远腿的 $T$ 平均除以相同两腿的 $H$ 平均。用独立的下一对 $t/2$ 级均匀分离盒作交换，每步的主项恰为下一对的比值，系数为一。误差含一项三枚 $t$ 级端的平均，至多 $C b_t^2 g_t M_t$，另一因子至多 $C b_r g_t$，分母至少 $c(b_t g_t)^2$，故每步至多 $C b_r M_t$。在 $t=r$ 直接用三枚 $r$ 级端的平均。若 $r=1$，近腿可以是 $w$ 本身，终步用 $O(1)$ 代替即可，可由固定的 $M_1>0$ 吸收。平均位移均可从有界密度的盒选取，首对也可先由较大的分离盒覆盖，因所有积分项非负。以上仅在第一步和最后一步取常数，不把它们沿尺度相乘。得到 (6)。

合计近壳至多
$$
       C\sum_{r\le R} r^3 b_R b_r\sum_{r\le t\le R} M_t
                      \lesssim \sum_{t\le R} W_t M_t\, b_R/b_t .
$$
最后用 $g,b$ 的正规变化即为 (5)。由 (5)，$\limsup W_R M_R>0$ 沿二进成立。否则卷积尾与初段各趋零。用 (2) 和 (3) 得每个大二进 $R$ 上
$$
       \mathbb E_*\mathcal N_R
          \gtrsim W_R \frac{\max(M_R,\gamma_R^2)^2}{\gamma_R^2}
          \gtrsim W_R M_R ,
$$
证得 (1)。
