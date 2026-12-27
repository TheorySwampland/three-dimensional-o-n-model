# 接线环的温度响应控制任意一段内壳

研究推导，待复核。模型与 $a_s,g_s,b_s,d_s,m_j^+(s)$ 沿用[闭温带相对幂](inherit.md)。取 $\beta\in[\beta_\chi,\beta_c]$。将 $A=Q_r$、$B=\partial Q_R$ 各自接至一枚自由角，同名 $A,B$ 也表示这两枚角。记此有限环上的零场点积为
$$
             \tau_\beta(r,R)=G(A,B),\qquad
             q_\beta(s)=s\,g_s^2/b_s=s\,g_s/d_s.
$$
接线只需把组内点收缩，保留平行边，去掉自环。外部条件于 $B$ 后给一个常数，故可直接在全格取这份接线读数。

## 结论

有 $L=L_\beta$ 和 $c=c_\beta>0$，使
$$
 \boxed{\begin{aligned}
    \tau_\beta(r,R)&\asymp_\beta a_R/a_r && (1\le r<R),\\
    \partial_\beta\log\tau_\beta(r,R)&\ge
          c \sum_{\substack{s\ {\rm 二进}\\Lr\le s\le R/L}}q_\beta(s).
 \end{aligned}}                                                     \tag{1}
$$
右边全用**未接线**的无限格读数，左边只对一个有限环求导。特别对 $\beta_\chi\le u<v\le\beta_c$，
$$
     \frac{g_R(u)}{g_r(u)}\lesssim_{u,v}\frac{g_R(v)}{g_r(v)},\qquad
     \frac{b_R(u)}{b_r(u)}\lesssim_{u,v}\frac{b_R(v)}{b_r(v)}.         \tag{2}
$$
还存在正的有界可测权 $w$，只随温度变化，满足
$$
 \boxed{\quad
   \int_u^v w(\beta)
      \sum_{\substack{s\ {\rm 二进}\\r\le s\le R}}q_\beta(s)\,d\beta
     \ \le\ C_{u,v}+\frac12\log\frac{g_R(v)g_r(u)}{g_r(v)g_R(u)} .
       \quad}                                                       \tag{3}
$$
所以在任意一个二进半径上，$\int_u^v w q_\beta(s)\,d\beta$ 有与半径无关的上界。若开隙非空，在其每个开子区间内还可取非退化闭子区间，权在上面有正下界。

与[从原点开始的内壳](../../../ising-to-o-n/work/os/temperature.md)及[一访与荷二的温区预算](../../../ising-to-o-n/work/xy-threshold/dormant/budget.md)相比，(3) 能将两个起始尺度一起移到任意远处。其对数项只计两个温度在**这段**的相对增长差。

## 接线的量级

记 $t_k(A,B)$ 为两组独立接线后的 $k$ 荷二点。以下用到两种操作。

* 在不交的分隔壳 $F$ 上另接一枚整角，Ginibre 保证整数荷矩不减。给定此角，两侧独立，按净荷逐侧补齐 $F$ 上的荷后，两个读数相乘。见[一荷串联](../../../ising-to-o-n/work/lee/series.md#串联与分片)。若另一端在壳内已接线，其外侧因子不依赖该端。
* 对半径 $r$ 的一组接线，留有 $Q_{16r}$ 完整邻域，用[硬端替换 (2)](../../../ising-to-o-n/work/xy-cft/winding/replace.md)将 $k$ 枚同号腿换为 $Q_{16r}$ 中独立均匀的 $k$ 枚普通腿，付 $C_k a_r^{-k}$。在这里另一组可已接线。所引证明的 (4)–(5) 允许任意外图，外部只用 Ginibre、给定外圈后的条件核和真实配偶，缩盒时 $6\beta$ 的局部上界只在原完整邻域内用。故外接线先以任意有限强度作出再送极限有效。

$R\ge64r$ 时，第二项用于内端 $A$、$k=1$，替换后每枚普通腿到 $B$ 的读数至多 $m_1^+(\lfloor R/2\rfloor)\lesssim a_R$。反向在全格取 $0$ 与 $3Re_1$，加入 $\partial Q_r,B$ 两张分隔接线，得
$$
          g_{3R}\le m_1^+(r)\,\tau_\beta(r,R)\,m_1^+(R).
$$
内端在壳内的其余点是否接线对外因子没有影响。由[两荷的全正读数](inherit.md#结论)得 (1) 首式。$R<64r$ 时上界用一，下界仍同。

为得 (2) 的二荷式，取 $A=Q_r$ 与 $D=Re_1+Q_r$，$R\ge256r$。则
$$
                    t_2(A,D)\asymp b_R^2/b_r^2.                     \tag{4}
$$
下界在 $b_R^2$ 的两端各加 $\partial Q_r$，付 $m_2^+(r)^2$。上界依次对两端用第二项，每次全部外部明腿同号。此时付 $C a_r^{-4}$，剩余两团四点至多 $C b_R^2/d_r^2$，用[两团点态上界 (1)](../../../ising-to-o-n/work/xy-cft/endpoint/point.md)。其中三处近纪录由 (1) 所依的相对幂在全部半径保证，$N=2$ 所用角内积在当前温度和原图完全相同。也可直接用[两团平均上界](../../../ising-to-o-n/work/xy-cft/endpoint/upper.md)。这给 (4)。两个接线读数均随 $\beta$ 不减，给出 (2)，固定有界倍率由各自的相对幂补齐。

## 两张辅助壳

回到有限环。暂取 $8r\le s\le R/8$，$|x|_\infty=s$，写
$$
                        P_x=G(A,x),\qquad Q_x=G(B,x).
$$
则在该环内
$$
       P_x\asymp g_s/a_r,\qquad Q_x\asymp a_R,\qquad
       C(A+B-2x)\lesssim (a_R/a_r)b_s.                             \tag{5}
$$
前两项的下界分别由全格 $G(0,x)\asymp g_s$ 和 $G(3Re_1,x)\asymp g_R$ 加两端接线，分出不超过 $C a_r$ 和 $C a_R$ 的点腿得到。普通核的一范数下界与最大范数上界保证这里的逐点量级。

在半径 $\lfloor s/2\rfloor,2s$ 各接一张壳。内外环的单位荷转移量由 (1) 首式分别至多为 $C a_s/a_r,C a_R/a_s$。对 $P_x$ 只需第一因子，对 $Q_x$ 只需第二因子，其余中环读数由锁住 $x$ 的半径 $\lfloor s/4\rfloor$ 邻域外全部自旋，上界为 $C a_s$。对末项同时保留两个因子，中环有两枚同号外腿，锁住外部后上界为 $C b_s$。这证明 (5)。特别是两枚同号腿在大、小端各有一枚时，仍能保留整段的 $a_R/a_r$。这一步不把混号表拿去作同号硬端替换。

## 温度导数

令 $e=xy$ 为中环最近邻边，$H_e=\partial_{J_e}G(A,B)$。由[双副本行列式与有界移荷 (1)、(4)](../../../ising-to-o-n/work/infrared/sharpness/charge.md)和 (5)，
$$
     (P_x Q_y-P_y Q_x)^2
          \le 2 H_e C(A+B-x-y)
          \lesssim H_e\,\tau_\beta(r,R)b_s
$$
在 $|x|,|y|\asymp s$ 的一个固定倍率带内成立。现用 $x=t e_1+z$，$z_1=0$，$|z|_\infty\le s/2$，$s\le t\le Ks$，$K$ 是充分大的固定二次幂，且 $Ks\le R/8$。由 (5) 及 $g_{Ks}/g_s\lesssim K^{-1-\epsilon}$，$P_x/Q_x$ 在首尾之差至少为 $c g_s/(a_r a_R)$。此处 (5) 的常数在两个端头分别以实际半径使用，故可在选定常数后再选 $K$。

以 $Q_xQ_y\gtrsim a_R^2$ 化为比值差，逐线 Cauchy，再计至少 $c s^2$ 条线，得到
$$
   \sum_e (P_x Q_y-P_y Q_x)^2\gtrsim
                      s\, g_s^2 (a_R/a_r)^2 .
$$
这里求和只含上述线段。除以 $\tau_\beta(r,R)^2 b_s$，再对 $s$ 求和，各边重数至多 $1+\log_2 K$，其余边导数非负。这给 (1)。

## 移动尺度的积分

为免假定全部常数已在闭温带一致，作如下选择。对整数 $n\ge 8$，令 $E_n$ 为 (1) 第二行取 $L=n,c=1/n$ 对全部 $r<R$ 成立的温度集，$n(\beta)$ 为首次进入的指标。这些集合递增，覆盖闭温带。每个是闭集。确实有限环解析，$g_s,b_s$ 在固定距离连续，后者由[零磁化时平移不变态的唯一性](../../../ising-to-o-n/work/continuity/face.md)和 Gibbs 态的弱紧性直接得到。于是 Baire 给出任一开子区间内有非退化闭子区间属于某个 $E_n$。

具体地，在 $E_n$ 上，给定 $r\le R$，用内半径 $\max(1,\lfloor r/n\rfloor)$、外半径 $2n R$。所有 $s\ge n$ 的目标项均被保留。$s<n$ 的有限段由正紧温区单键下界控制，合计至多 $C_n$。在 $[u,v]\cap(E_n\setminus E_{n-1})$ 上积分，把有限环的非负对数导数扩大到整个 $[u,v]$。由 (1) 首式和固定倍率上界，得
$$
   \frac1n \int_{[u,v]\cap(E_n\setminus E_{n-1})}
           \sum_{r\le s\le R}q_\beta(s)\,d\beta
       \le C_n+C_{u,v}(1+\log n)
                         +\frac12\log\frac{g_R(v)g_r(u)}{g_r(v)g_R(u)} .
$$
求和只取二进半径，$E_7$ 置空。以总和一的严格正数 $\lambda_n$ 加权，取 $\sum\lambda_n(C_n+\log n)<\infty$，则 $w(\beta)=\lambda_{n(\beta)}/n(\beta)$ 给出 (3)。在任一 $E_n$ 上该权都有正下界。

(3) 尚允许 $q_\beta(s)$ 随 $s$ 下降。若仅知两个温度处的普通指数相同，它给整段平均趋零，不能推出全部项可和。
