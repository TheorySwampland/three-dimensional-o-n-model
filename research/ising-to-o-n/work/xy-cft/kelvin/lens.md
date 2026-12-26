# 多项式小概率的指定路径偏置与第二条宏观桥

**研究推导，待复核。** 三维最近邻自由 XY 取 $\beta_\chi$。用[偏置协方差](posterior.md)的任意有限削弱图，任意速率 $V\ge0$，初始平方半径一，末态 $Q$。取 $X_R$ 为全格自由二点在 $Q_R$ 的和，$a_R=X_R/R^3$，$D_R=X_R^2/R^3$。本页只控制另一条桥的两枚平滑外腿。偏置所用的路径可以有任意位置的点腿，特别允许从软墙的一枚指定点发出两臂。

给定 $k,C_0,L<\infty$。按任意非负权 $a(\Gamma)$ 读取不超过 $k$ 条指定配对的普通链，令 $A(Q)=\int a\,d\Pi^Q$。假定 $\mathbb E A(Q)>0$，且将端点表和配对的非负混合权求和，每项再乘路径读数的上界，总和至多
$$
                         R^{C_0}\mathbb E A(Q).                     \tag{1}
$$
$f,g$ 为 $Q_{LR}$ 上逐点绝对值至多 $R^{-3}$ 的实窗。$|b(\gamma)|\le1$ 可读第二条桥的任意步列及实际时间，也可读这条桥的两端位置。记
$$
              m(Q)=\int b(\gamma)\,d\Pi^Q_{fg}(\gamma).
$$
有仅依赖模型的 $\sigma>0$ 使 $D_R\le R^\sigma$ 时
$$
 \boxed{\quad
  \frac{\mathbb E[A(Q)|m(Q)-\mathbb E m(Q)|^2]}
                  {a_R^2\mathbb E A(Q)}
     \lesssim_{k,C_0,L} R^{-2\sigma}D_R .
 \quad}                                                           \tag{2}
$$
$\mathbb E m(Q)$ 等于带 $e^{-V\cdot T(\gamma)}$ 的原图积分。常数对 $b$ 一致，但 (2) 不把对 $b$ 的上确界移到平方号内。固定有限多个该类窗和读数的联合结论由求和得出。

## 指定一份删除量

将 $f,g$ 都改成绝对值，记原图该桥的单访质量 $H_w$。对表 $D\ge0$ 令
$$
             d(D)=\sum_{w:D_w>0} H_w .
$$
对任意 $r\ge0,\ r+D\le\mathbf1$，有
$$
   |m(r+D)-m(r)|\le 2d(D).
$$
确实，读未加 $b$ 且外腿取绝对值的步列和时间测度，避开 $D$ 支撑的记录只在削弱后增重。未筛选总质量却不增，故两个方向的差分别不超过在较强图触及 $D$ 的质量，见[远段比较](posterior.md#远段用独立第二条桥)。这也适用于 $|b|\le1$ 乘附加时间杀死。由此，[两端浓缩 (4)](posterior.md#任意时间杀死下的两端浓缩)的证明可原样用于 $m$，只取相遇和项。确切地说，读作第一条桥的权取绝对值上界，读作第二条桥的每个比较多付因子二。若初值 $r\le\mathbf1$，可把半径吸入原图边强及外腿，速率换成 $V_w r_w$，绝对时间改回原来的份额。故记 $Q^r$ 为初值 $r$ 的末态，有
$$
       \operatorname{Var}_r m(Q^r)
            \lesssim_L a_R^2 R^{-2\alpha}D_R,                      \tag{3}
$$
$\alpha>0$ 取[全阶相遇和](tree.md)的指数。对每份第一组路径，令 $D=T(\Gamma)$，则
$$
 \mathbb E_{\mathbf1-D}\left|m(Q^{\mathbf1-D}+D)-\mathbb E m(Q)\right|^2
       \lesssim_L a_R^2 R^{-2\alpha}D_R+\min\{a_R^2,d(D)^2\}.       \tag{4}
$$
这是因为先去掉 $+D$，再将均值换成初值 $\mathbf1-D$ 的均值，分别至多付 $2d(D)$，第二次用[时间衰减](../../non-gaussianity/interior/damping.md)。两次也都可用 $|m|\lesssim_L a_R$。

## 第一组路径的体积

对任意有限削弱图上任意端点 $x,y$ 的普通桥，$N_l$ 表该桥在 $Q_l$ 中所到不同点的数目。有
$$
                 \int N_l^n\,d\Pi_{xy}\le C_n X_l^n                 \tag{5}
$$
对所有正整数 $n$ 成立。按首次访问次序排开所选点 $w_1,\ldots,w_j$，$j\le n$。每个首次到达处不读新停留，立即切开，余图还是削弱图。从 $u$ 到新点 $w$ 的前段质量至多 $C G(u-w)$，因为在当前图上立即终止有固定的相对下界，见[重启切口](../drift/absorbed.md#隔开远边界的短腿)。用相对时间读余段，前段削弱的整个起点因子留在权中且至多一，因而即使出现重访仍适用。最后从 $w_j$ 到 $y$ 的尾段只用总质量至多一。反向按位置求和，每一步 $\sum_{w\in Q_l}G(u-w)\lesssim X_l$，这是盒平均及轴向单调性的推论。重复标签和次序只需依赖 $n$ 的常数。对固定配对的多条链，逐条用 (5)，其余各链放在该链以后读，各付至多一。故整组路径也有 (5)，常数另依赖 $k$。

按[先取路径](../drift/soft.md#先取路径或先取环境)，(2) 左端去掉 $a_R^2$ 单位前恰为 (4) 左端关于概率
$$
            \frac{a(\Gamma)e^{-V\cdot T(\Gamma)}
                             \,d\Pi^{\mathbf1}(\Gamma)}{\mathbb E A(Q)}
$$
的均值。对任意给定 $\epsilon>0$、$M>0$，由 (1)、(5)，除去 $O_{k,C_0,\epsilon,M}(R^{-M})$ 的概率后，全部 $l=R,2R,4R,\ldots$ 同时满足
$$
                          N_l\le l^\epsilon X_l .
$$
只须取 $n\epsilon>C_0+M+1$，去掉指数衰减后逐半径作 Markov 并求和。

## 空间尾部

减小 $\alpha$ 后，由[同号幂降](tree.md#近一枚腿和远离全部腿)，有
$$
  H_w\lesssim_L
     \begin{cases}
        a_R^2 R^{-\alpha}, & |w|_\infty\le 4(L+1)R,\\
        a_R^2(R/l)^2 l^{-\alpha},
              & l\le |w|_\infty<2l,\quad l\ge 2(L+1)R .
     \end{cases}
$$
第一行用两个窗的行和，第二行用滑动红外。取 $\epsilon=\alpha/4$，结合 $X_l\lesssim (l/R)^2 X_R$，在体积好事件上
$$
              d(D)\lesssim_L a_R^2 X_R R^{-3\alpha/4}
                           =a_R D_R R^{-3\alpha/4}.
$$
因此 (4) 取平均并除以 $a_R^2$，得到
$$
        C_{k,C_0,L,M}\big(R^{-2\alpha}D_R
                    +R^{-3\alpha/2} D_R^2+R^{-M}\big).
$$
取 $M$ 大，$\sigma=\min(\alpha/4,1/4)$，用 $X_R\gtrsim R$，即为 (2)。

例如可取[软墙峰谱](../drift/offset.md)中的 $A_Q(u,v)$，只要端窗非负且该读数期望有固定正下界。它对应原点发出的两条指定链经两种配对求和。归一因子和端点位置数都只有固定的多项式，满足 (1)。故按峰谱偏置以后，任意一条两平滑端的第二桥仍有相同的宏观筛选读数极限。这没有给出两条桥**都**在原点插入标记的相对比较。
