# 用远端磁窗的集中消去真腿行列式中的额外协方差

研究推导，待复核。用于[普通增长历史](../enhancement/history.md)在另有被动实场时的第 (5)–(7) 步。原文用两次不同分块，第二次将被动场与强轴放在同一角图后，不能直接沿用零轴的两块比较。这里在真腿 Gram 上留下一个余项，并且只在用到该行列式的几何中消去。

三维三、四分量，有固定非负被动场及非负单点易面。活动平面零场。沿用引文的 $G,g_R,u_R,X_R,b_R,d_R$ 及二荷纪录 $B(s)$，用 $v$ 记真单点势。$\lambda$ 记平方半径表律。假定在一段内有下列输入。

* 真实普通二点、二荷与单链保留引文[带标签和定量旋转的格点输入](../enhancement/history.md#适用于两块不等强的格点输入)，至该文 (4) 为止。特别在 $B(s)\lesssim b_s$ 有壳平均 $H_{UU}(0)\gtrsim b_s g_s$ 和对应的一访逐项上盖。
* 对几乎每个 $v$，有 $g_R\lesssim R^{-1-\epsilon}$、$g_R\gtrsim R^{-3/2}$，$\epsilon>0$，且 $u_R\lesssim g_R$ 时有 $d_R\gtrsim R g_R/\log^3(2R)$。单位条件角二点有[全阶正矩上界](../enhancement/upper.md#全表上倾斜)，普通自由角图在该表上给出真实条件磁词。表的增量按 $v$ 用[单点导数](../track/site.md#参数微分和有限图)。

则对几乎每个这样的参数，若 $s\le R$ 二进、$B(s)\lesssim b_s$ 且 $u_R\lesssim g_R$，有
$$
                       \boxed{\qquad
                   d_R\gtrsim(s/R)d_s .
                       \qquad}                                      \tag{1}
$$
常数可读各纪录常数。故原文的历史结论 (1)–(3) 均可继续使用。无须在同一张真实图上证明两正交分量的负关联。

## 保留表的一项

令 $a,b,c,d$ 表非负磁窗或单点标号。在 $H=E[P_a P_b\bar P_c\bar P_d]$ 中 $P=X+\mathrm iY$。在给定表的零场角图记活动点积为 $G^r$，含实际长度。写
$$
              D=G_{ac}G_{bd}-G_{ad}G_{bc},\qquad
                    L=\operatorname{Cov}_\lambda(G^r_{ab},G^r_{cd}).
$$
有
$$
                         |D|^2\le H(H+2L).                          \tag{2}
$$
[三分组真腿矩阵](../../../ising-to-o-n/work/non-gaussianity/newton/minor.md#三个分组的真腿-gram-阵)仍半正定。排序时被动场作为连接同一正向端的普通边，第二块的两副本和项与符号系数仍非负，见[两场的相同被动端](../stream/modulus.md#两场比较在另一轴有场时的用法)及[符号版](../loading/sign.md#一个符号怎样入球)。$v(a_i+a_i')$ 是公共权。非负窗按四枚独立标号求和，所得矩阵仍半正定，每项中同一标号只在两个因子之一出现。用原矩阵的差向量，平方范数恰为
$$
                         H+2(4E X_aX_b Y_cY_d-G_{ab}G_{cd}).
$$
只在给定表的纯圆周上用异轴负关联，上式至多 $H+2L$。另一向量的平方范数为 $H$，内积正是 $D$，得到 (2)。

## 单侧把两根远腿平均

用引文 (7) 的几何。$W,F$ 是 $10R e_2,\ 2R e_1$ 周围小固定比例盒的均匀概率，$U$ 是距零 $\asymp s$ 的厚壳 $S$ 的均匀概率。对 $i\in S$，以下同时允许任意 $0\le F'\le F$。若 $u_R\lesssim g_R$、$B(s)\lesssim b_s$，则除去 $o(|S|)$ 个 $i$，
$$
       \operatorname{Cov}_\lambda(G^r_{0i},G^r_{WF'})
                          \le C_\alpha R^\alpha g_s g_R^2            \tag{3}
$$
对每个固定 $\alpha>0$ 成立，例外份额随 $s$ 增大趋零。

为此将表按 $G^r_{0i}/G_{0i}$ 倾斜，按[整表改点 (3)–(4)](../enhancement/upper.md#全表上倾斜)作有序耦合。对每个 $s$ 先将 $\partial_v\log G_{0i}$ 在 $S$ 上取算术平均。其在内闭参数段的积分至多 $C\log(2s)$，只用 $G_{0i}\gtrsim s^{-2}$ 和单调性。二进 Markov 及可和性给几乎每个 $v$ 上该平均至多 $C_v\log^3(2s)$。再舍去 $o(|S|)$ 个位置，各自改点数 $N_i$ 的期望至多 $C\log^5(2s)$。只需可数个固定的有理厚壳及几何，必要时在较大固定比例壳内选。

在原表上置 $W_*=\sup_z R^{-3}\sum_{x\in Q_{16R}}C^r(z,x)$，$C^r$ 为单位角二点。有 $\Pr(W_*>R^\eta g_R)=O_A(R^{-A})$ 对任意固定 $\eta,A>0$，由[磁窗的共同改点费用](../enhancement/tail.md#共同的局部改动费用)所用全阶正矩、$u_R\lesssim g_R$ 及远点求和。高表密度至多 $1/G_{0i}\lesssim s^2$，故例外仍任意幂小。由[改一处 (4)](../enhancement/concentration.md#一个改点的效应)在高表读上盖，$G^r_{WF'}$ 降到原表的损失至多
$$
                       C N_i(W_*^2+R^{-3}W_*).
$$
坏事件用有界性。该证明只使用窗权上界，故对 $F'$ 一致。再乘 $G_{0i}\lesssim g_s$，取 $2\eta<\alpha$ 即得 (3)。

## 选取内尺度

若 $s\le R^{1/2-\zeta}$，$\zeta>0$ 固定，则
$$
         (s/R)d_s\lesssim R^{-1/2-\zeta}
                    \lesssim R g_R/\log^3(2R)\lesssim d_R ,
$$
$d_s\lesssim1$ 由普通荷配对。取 $\zeta$ 充分小，使
$$
                (1/2-\zeta)(2+\epsilon)>1 .
$$
其余 $s$ 只要取 $\alpha$ 充分小，便有 $R^\alpha g_s=o(s/R)$。故 (3) 的右边为 $o((s/R)g_R^2)$。

只须考虑 $s/R$ 足够小，固定正比例的情况由 $B(s)\lesssim b_s$ 处二荷的固定倍比较及 $u_R\lesssim g_R$ 处普通比较直接得到。对每个留下的 $i$，由[普通差的厚壳起步](../enhancement/history.md#两点行列式在两块不等强时不平方)在 $F$ 上有
$$
  \operatorname{Av}_{j\in F}
             |G_{0W}G_{ij}-G_{0j}G_{iW}|\gtrsim (s/R)g_R^2 .
$$
这一步只用普通二点的解析极限及一阶差分。按正负分开选择一份 $F'\le F$，使行列式先加后取绝对值仍保留至少一半。用 (2)–(3) 得
$$
        E[P_0P_i\bar P_W\bar P_F]\ge
            E[P_0P_i\bar P_W\bar P_{F'}]\gtrsim(s/R)g_R^2 .
$$
令 $A(i,j)=E[P_0P_i\bar P_W\bar P_j]/G_{0W}$。舍去的少量 $i$ 在 $A(0,U)$ 中也可不读。确实应用[真根弱腿 (6)](../../../ising-to-o-n/work/non-gaussianity/reconnect/product.md#任意两尺度的二荷下界)时，先将 $U$ 限制到留下的集合，$H_{UU}(0)$ 只损 $o(b_s g_s)$，由逐项上盖及舍去比例即得。$G(0,U)$ 的上界不变。最后按[有向约分](../../../ising-to-o-n/work/non-gaussianity/newton/directed.md#用有向反平均值约分)把中间点速率取成留下的点上 $1/A(i,F)$，余点取零。原文用的行上界只会减小。得 $A(0,F)\gtrsim(s/R)g_R b_s/g_s$。反射上盖 $A(0,F)\lesssim b_R$ 未变，得 (1)。这就可以回到原来的二荷历史选择，尤其不用在全部位置列上压低 (2) 的额外项。
