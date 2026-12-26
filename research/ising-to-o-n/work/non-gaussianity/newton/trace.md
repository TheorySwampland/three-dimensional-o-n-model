# 初始角图的磁核限制在访问点集上的算子下界

**研究推导，待复核。** 在[第二次响应变化](second.md)的三维零场最近邻铁磁球面上，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)的周期热力学极限。沿用[体窗向单点](forward.md)的 $x,p$，假定
$$
              x=2,\qquad 33/25\le p<11/8,\qquad
                \beta=3-p,\quad\delta=\beta-1 .
$$
第一条下界由[截断后的下降](cap.md)已知。取任意满足[逐边界 (1)–(2)](edge.md#结论)至半径 $R^8$ 的一列 $R$，$X_R\asymp R^3 g_R=R^{2-o(1)}$。可按同处证明，从更远的磁历史纪录选取。无需 W。以下 $\lesssim_*$ 表可付任给的 $R$ 小正幂。

在充分大偶周期图先抽第一平面的平方半径 $a$，在对应角图上读一条从 $F$ 到 $F$ 的普通桥 $P$，其中
$$
       y=0,\qquad A=\sqrt{X_R/R^3},\qquad F=\mathbf1_{Q_R}/(R^3 A).
$$
用 $\mathbb E_{\rm br}$ 表联合**未归一**积分。写 $V$ 为去重后的访问点集，$G_a$ 是初始角图上含实际长度的条件磁核，矩阵取通常计数测度。设
$$
        \Gamma=\frac{8\beta-13}{3}>0.
$$
则对于任何 $0\le\gamma<\Gamma$，有
$$
 \boxed{\quad
   \liminf_{\rm vol}\mathbb E_{\rm br}
    \mathbf1_{\{P\subset Q_{R^8},\quad
                      \|G_a|_{V\times V}\|_{\rm op}>R^\gamma\}}
                     \gtrsim R^{-3} A^2 .
       \quad}                                                       \tag{1}
$$
此处取充分大 $R$。用[两张角图的二点差](duhamel.md)一次比较当前图和末图，便只需在整条桥的初图算一个范数。特别地，若该范数在所示事件上除任意负幂例外外至多 $R^\epsilon$，就排除了该 $p$。

## 从当前角图向两侧比较

实际时间为 $t\in[0,\tau]$，$I_t$ 为位置。记 $r_t$ 为 $a$ 扣去前缀占时，$b=r_\tau$。对任意平方半径 $r$ 置
$$
       D_r(i,j)=\frac{G_r(i,j)}{r_i r_j}\quad(i\ne j),
                        \qquad D_r(i,i)=0,\qquad f_i=D_b(i,y).
$$
由[异点的平面分母](volterra.md#从球面分母换到平面分母)有 $0\le D_r\le C$。对充分大固定 $C_0$ 有
$$
 A^2\lesssim\liminf_{\rm vol}\mathbb E_{\rm br}\!
      \left[\mathbf1_{\{P\subset Q_{R^8}\}}
       \int_{\{I_t\in Q_{C_0 R}\}} f_{I_t} D_{r_t}(I_t,y)\,dt\right].
                                                                    \tag{2}
$$
这是[两时刻比较 (2)](second.md#用整条桥保留下一次变化)保留全部内点的版本。为说明这里的指数范围，直接从[体窗向单点的下降 (4)](forward.md#单个尺度)出发。写 $B_D=\max_{1\le l\le D}(l/D)^2 b_l$，$B_D\lesssim_* D^{-\beta}$。起初在从 $F$ 到 $y$ 的留盒桥上积分 $G_a(F,y)$，下界为常数乘 $A^2$。末值、$k=y$ 及显式窗项的合计为 $O(B_R)=o(A^2)$。余下活动点 $k\ne y$，记 $r$ 为前段末端的振幅，积分的是
$$
       \langle z_k^2\bar z_y\bar z_F\rangle_r\,
                                G_r(k,y)/r_k^2 .
$$
按[续段恒等式 (2)](volterra.md#一条路上的时间次序)，第一因子是接续一条 $k\to F$ 后对 $2G_b(k,y)$ 的积分。由 $b_k\le r_k$，把被积函数放大到 $2 f_k D_r(k,y)$ 即得 (2) 的未限整桥版本。原切口只在 $Q_{C_0R}$ 中。总时间在此盒内至多 $O(R^3)$，而整桥出 $Q_{R^8}$ 的[六面质量](../twoplane/cut.md#总代价)至多 $O(R^{-8}/A^2)$，遂得 (2)。

固定 $k=I_t\ne y$。将 $b$ 在 $y$ 恢复到 $r_{t,y}$，得 $b'$。由[端点归一化的导数 (1)](volterra.md#相对半径的导数)，$D_{b'}(j,y)\le f_j$ 对 $j\ne y$ 成立。对 $r_t,b'$ 用[二点差 (2)](duhamel.md#一张确定的平方半径表减去时间)，除以两图共同的 $y$ 半径平方，得
$$
      D_{r_t}(k,y)
        \le C f_k+C\sum_{j\in V\setminus\{k,y\}}
                    D_{r_t}(k,j)(r_{t,j}-b_j) f_j
        \le C f_k+\frac{C}{r_{t,k}}\sum_{j\in V}G_a(k,j) f_j .
                                                                    \tag{3}
$$
首步中 $j=k$ 的对角按所引式的原约定保留，贡献至多 $C(r_{t,k}-b_k) f_k/r_{t,k}\le C f_k$。末步用 $r_{t,j}-b_j\le r_{t,j}$ 及 XY 的余弦 Ginibre。仅有一枚分母仍在当前角图上。

按 $I_t=k$ 积分 $1/r_{t,k}$ 恰得 $\log(a_k/b_k)$。所以 (2) 中路径上的时间积分至多
$$
       C\left(1+\max_{k\in V}\log(a_k/b_k)
                         \,\|G_a|_{V\times V}\|_{\rm op}\right)
                         \sum_{j\in V} f_j^2 .                     \tag{4}
$$
在留盒桥上最大对数至多 $C_M\log R$，例外未归一质量 $O_M(R^{-M})$。确实给定普通物理桥，$q=\mathbf1-T$，末图 $b$ 服从 $q$ 上的[平面振幅律](../traceaxis/color.md#一份公共的底层测度)。固定其它处时 $b_k/q_k$ 的密度与 $\operatorname{Beta}(1,(N-2)/2)$ 相差有界倍数，因为只涉及一颗星。$q_k$ 的任意小固定负矩亦有界，按[各接合的单纯形份额](../replica/recordtime.md#所有段同时的速度)，它至少为参数 $N/2$ 的未用余量，接合数有[统一指数矩](../reconnect/edgecount.md#结论)。对 $Q_{R^8}$ 内点求并即可。

## 去重访问点上的末图平方和

证明
$$
       \limsup_{\rm vol}\mathbb E_{\rm br}
                    \sum_{j\in V\cap Q_{R^8}}f_j^2
                      \lesssim_* R^{(10-8\beta)/3}.                \tag{5}
$$
固定 $j\ne y$，定义原物理图上的矩
$$
       P_n(j)=\langle z_j^{n+2}\bar z_y^n\bar z_F^2\rangle ,
                              \qquad n=1,2 .
$$
有
$$
      \mathbb E_{\rm br} \mathbf1_{\{j\in V\}} f_j^2
                            \lesssim P_1(j)^{2/3} P_2(j)^{1/3}.     \tag{6}
$$
与[带时间的平方和 (3)](second.md#末值与恢复小盒后的末值)相比，要把访问指标换成时间。在 $j\in V$ 上，将 $j,y$ 两处的全部已读停留缩短为一半。在 $j$ 的第一次停留另加 $1/4$。改末图平方振幅为
$$
                   b'_j=b_j/2+1/4,\qquad b'_y=b_y/2+1/2 .
$$
两处横向剩余额度 $q_i-b_i$ 都减半。由[活动点换元 (4)–(5)](../continuation/budget/response.md#消去任意固定次数的逆端点因子)，像集仍在可行域内，联合密度计逆 Jacobian 至多付 $C 2^{n_j+n_y}$，$n_i$ 为已读访问数。且 $f_j\lesssim G_{b'}(j,y)$。事实上 $y$ 的平方振幅升高，若 $j$ 也升高，用提出两枚分母后的非负角级数及配分的有界比。若 $j$ 降低，先在 $j$ 单独用[端点导数 (1)](volterra.md#相对半径的导数)放大归一读数，再升高 $y$。两个新分母有常数下界。

在像集中插入 $4 T'_j\ge1$ 后放开限制。对新的角二点平方在一次和四次之间按 $2/3,1/3$ 插值，四次用[双角比较](../reconnect/cluster.md#固定半径的两窗双角比较)放大到同两点的二荷角矩。在 $T'_j$ 处切开旧桥，两根 $j$ 腿与角荷同号，拼回物理表分别由 $P_1,P_2$ 支付。[指定配对下的局部重数界](../reconnect/edgecount.md#结论)在各表上吸收 $2^{n_j+n_y}$，证明 (6)。

对 $|j-y|_\infty\le 4R$，记 $D=|j-y|_\infty\wedge R$。由[同号点腿与窗腿 (6)](forward.md#物理表上的几种同号腿)，有
$$
       P_1(j)\lesssim B_R B_D,\qquad
       P_2(j)\lesssim B_R B_D^3/G(j,y).
$$
由 $G(j,y)\gtrsim_* D^{-1}$，(6) 至多 $C_* R^{-\beta}D^{(1-5\beta)/3}$，按壳求和得 (5) 的近处部分。

对 $|j-y|_\infty\asymp D>4R$，用[逐边界 (1)](edge.md#结论)，得
$$
           P_n(j)\lesssim_*
             A^{-2} D^{-(n+2)-(n+1)\delta} R^{-(n-1)\delta}.       \tag{7}
$$
确实全部 $n+2$ 条指定边都从 $j$ 伸到距离可比 $D$ 的点，$j$ 的分离半径也可取 $D$ 的固定倍数。另在 $y$ 点有 $n$ 根腿，距离最近的实际窗位置为 $s$，下截到一，两根窗按独立均匀位置平均时 $s^{-(n-1)\delta}$ 至多付 $C R^{-(n-1)\delta}$。重合的点将其分离半径取一。窗的总权积至多 $C/A^2$。由 (6)–(7)，整壳支付
$$
              C_* A^{-2} D^{2-7\beta/3} R^{-\delta/3} .
$$
$D$ 的幂严格负，合计至 $R^8$ 并用 $A^{-2}=R^{1+o(1)}$ 即得 (5)。

最后，对 (2) 中范数至多 $R^\gamma$ 且对数截断成立的部分，用 (4)–(5) 估计得至多 $C_* R^{-1-\Gamma+\gamma}=o(A^2)$。在余下部分用 (2) 中原时间积分的确定上界 $O(R^3)$，去掉对数截断的例外，即得 (1)。

## 与初图算子上界合并

有
$$
                     \boxed{\quad x=2\ \Longrightarrow\
                                     p\ge 4/3 .\quad}            \tag{8}
$$
若 $p<4/3$，由[截断后的下降](cap.md)有 $33/25\le p<11/8$。在经[角荷符号字](../splice/word.md#求和及初图算子)放宽至 $p<4/3$ 的[初始角图算子上界 (1)](../returnpath/initial.md#结论)取留盒次数 $L=8$、点端例外次数 $M=12$、范数次数 $\epsilon=\Gamma/2$。按该处给出的更远历史纪录选 $R$，也具备本页要求的全部磁估计。两端窗的总权积 $O(A^{-2})$ 使例外质量至多为 $O(R^{-12}A^{-2})$。这和 (1) 在 $\gamma=\Gamma/2$ 时的下界 $cR^{-3}A^2$ 矛盾。
