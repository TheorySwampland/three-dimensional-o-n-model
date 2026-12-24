# 每块先固定一对标签，真点一访的远侧预测不再损失荷比

**研究推导，待复核。** 采用[留在一侧的旧前缀](../positive/front.md)的三维最近邻铁磁单位球面、固定有限整数 $N\ge3$、偶周期磁化率端点和平移不变选态，先送热力学极限。用该页的可积二荷纪录 $r$，$1<\rho<3/2$，$I_i=\delta_i/\sqrt{g_r},\ c=b_r/g_r$。不假设 W。这里允许 $c$ 任意小。

## 结论

对该页的第二个读数 $D=c^{-1}\Re(z_{I_i}^2\bar z_f^2)$，**去掉该页的假设 (2)**，仍有
$$
 \boxed{\quad
    \mathbb E\left[\left(
       |\mathbb E[D\mid\mathcal H_L]-\mathbb E D|-\epsilon
                                 \right)_+^2\right]
                       \lesssim_{\epsilon,M}(r/L)^M .
       \quad}                                                      \tag{1}
$$
这里 $L\ge8r$，$\epsilon,M>0$ 任意固定，$\mathcal H_L$ 是距中心 $L$ 的闭坐标半空间上的全部真自旋。因此该页[旧前缀的稀少选择 (6)](../positive/front.md#真实路径与稀少选择)也无需对 $c$ 加条件。若进一步假设 W，内窗如该页 (7) 有正底，在可积纪录上使用同页 (7)–(8) 也不必有牛顿核。确实其余所需的下界只是[分离磁链 (2)](../tensor/apply.md#结论)的两磁一张量，$\alpha\ge1/2$，普通核为在分离紧集严格正的 Yukawa 混合。可在普通核的任一共同子列上论证，再用子列判据。

下面保留该页的三向消矩和平移。改动之处是在每个稀疏块先放一根真腿和一根窗腿。再插入同一对时，真腿所在块已经带一枚同号标签，故二荷单位可随该腿一同提出。为撤掉先放的这些标签，只选原块中一小批作插入，最后用无放回抽样。

## 稀疏块和第一对标签

设 $k$ 个块，中心两两距离至少 $k^{46}r$。每块可以选
$$
         Z_j=z_{P_j}\bar z_{Q_j},\qquad V(P_j,Q_j)=1 .
$$
$P_j,Q_j$ 中一枚为所在块的 $I_i$，另一枚为同块体积窗 $f$，顺序任意。两者均在距中心 $C r$ 内，普通窗的高度至多 $C/(r^3\sqrt{g_r})$。归一到一只需原来的 $V(I_i,f)$ 有固定正下界，最后会说明怎样安排。记
$$
    c_j^+=
     \begin{cases}c & P_j\text{ 是真腿},\\1&\text{其余},\end{cases}
      \qquad c_j^-=c/c_j^+,\qquad
       \mu_j=\langle Z_j^2\rangle/c .
$$
由[普通窗经过二荷](../offdiagonal/window.md#结论)，$0\le\mu_j\lesssim1$。

给索引集 $I$ 记 $Z_I=\prod_{i\in I}Z_i$，$a_I=\langle Z_I\rangle$。对所有 $I$，有
$$
 \begin{aligned}
        a_I&=1+O(k^{-40}),\\
        G^I_{ij}&=\langle Z_I z_{P_i}\bar z_{Q_j}\rangle/a_I,\\
    \frac{G^I_{ij}}{c_i^+ c_j^-}&\lesssim k^{-45}
                                     \quad(i,j\in I,\ i\ne j),\\
        G^I_{ii}/c&=\mu_i+O(k^{-40})\quad(i\in I).
 \end{aligned}                                                       \tag{2}
$$
为证，暂记 $u_i(I)=c_i^+$ 若 $i\in I$，否则为一，$v_j(I)$ 同理用 $c_j^-$。先看 $i\ne j$，$I\subset\{i,j\}$。在块 $i$，额外正腿与其可能已有的第一对组成净一荷。在距该块固定倍数 $r$ 的六张坐标面上，其反射范数至多 $C u_i(I)$。确实若该腿是已有真点的第二根同号标签，反射平方只涉及两枚分离的二荷和两枚体积窗，直接用上引窗界。其余情形每侧至多一枚真点普通腿，用[普通根式交换](../reconnect/exchange.md#结论)按对抽走，所有可能的二点在给定单位下有界。负腿同理。由[远处预测 (2)](../../continuity/prediction.md#结论)，两块连接额外付 $C k^{-46}$。分母有两块时，用空背景下的[四标签三角式](../../large-charge/labelexchange.md#三角不等式)，$|\sqrt{a_{\{i,j\}}}-1|\le\sqrt{G^\varnothing_{ij}G^\varnothing_{ji}}$。

令 $J=I\setminus\{l\}$，$l\ne i,j$。同一三角式在共有的 $Z_J$ 后给
$$
       |\sqrt{G^I_{ij}}-\sqrt{G^J_{ij}}|
             \le\sqrt{G^J_{il}G^J_{lj}/G^J_{ll}} .                \tag{3}
$$
也可取 $i=j$。按 $|I|$ 归纳，假设较小背景在异块时
$G^J_{ij}\le C_1 k^{-46}u_i(J)v_j(J)$，且 $G^J_{ll}\ge1/2$ 于 $l\notin J$。去掉无关块时，每步的右端至多 $\sqrt2 C_1 k^{-46}\sqrt{u_i(I)v_j(I)}$。累加至多 $k$ 步，取 $C_1$ 足够大，$k$ 再充分大，便保持异块界。对角从 $G^\varnothing_{ii}=1$ 或 $G^{\{i\}}_{ii}=c\mu_i$ 出发，平方根变化至多 $C k^{-45}$ 或 $C k^{-45}\sqrt c$。这也给出所需的正分母，依次添入第一对给 $a_I=1+O(k^{-44})$。这套递推与[各自的辅助偶极 (2)](../slow/tower.md#各中心的辅助偶极)相同，差别在于每个偶极自带一枚体积窗。

## 追加第二枚的生成函数

在任意 $I$，$M=|I|$，考虑
$$
       F(p,q)=\frac1{a_I}\left\langle Z_I
          \exp\sum_{j\in I}
            \left(p_j z_{P_j}/c_j^+ + q_j\bar z_{Q_j}/c_j^-\right)
                         \right\rangle .
$$
用 $F_j$ 表只留下 $p_j,q_j$ 的函数。它们是固定第一对以后的生成函数，正负两类源采用同一图的平面荷。由 (2) 和[稀疏两窗 (1)](../positive/sparse.md#不同的两组窗)，在半径固定的复多盘上
$$
               F\ne0,\qquad
               |\log F-\textstyle\sum_{j\in I}\log F_j|
                       \lesssim M^{-6} .                            \tag{4}
$$
以下只用 $M\to\infty$。说明该证明在这里仍成立。固定已有标签即在两种荷的稳定逼近中先按各自标号作偏导再代零。已有正负数目相同，故常数项归一后仍有总荷平衡、非负系数、单边实稳定性及两表冻结后的四标签三角式。新增两腿响应正是 $G^I_{ij}/(c_i^+c_j^-)$，故稀疏两窗证明中起始的混合二阶导数界和其余实稳定推导都适用。那里并未要求同一枚窗的两种符号同时出现。由 (2)，$\partial_{p_j}\partial_{q_j}F_j(0,0)=\mu_j+O(k^{-40})$。

任取 $|b_j|\le C$。对 $|t|\le a$，$a>0$ 充分小，有
$$
             \left|\left\langle
             \prod_{j\in I}\left(
               Z_j+t b_j(Z_j^2/c-\mu_j Z_j)\right)
                          \right\rangle\right|\lesssim1 .          \tag{5}
$$
事实上这恰是对 $F$ 作用每一块的泛函
$$
      L_j H= (1-t b_j\mu_j)H(0,0)
                         + t b_j\partial_{p_j}\partial_{q_j}H(0,0)
$$
再乘 $a_I$。泛函 $H\mapsto L_j(F_j H)$ 在常数一上为 $1+O(|t|k^{-40})$，在 $p_j q_j$ 上为 $t b_j$，在其它非常数单项式上为零。除以其常数值后，可在小固定半径的两个圆上用概率积分表示，取均匀测度的密度 $1+2\Re(B_j e^{-\mathrm i(\theta+\psi)})$，其中 $B_j$ 为后一个值除以前一个值和半径的平方。小 $a$ 使 $|B_j|\le1/2$。由 (4) 对 $F/\prod F_j$ 积分即得 (5)。

## 小批无放回抽样

在每块独立地按给定概率选取窗对和系数，允许同时以等概率取共轭。令
$$
              A_j=\mathbb E_{\rm 选} Z_j,\qquad
              Y_j=\mathbb E_{\rm 选} b_j(Z_j^2/c-\mu_j Z_j)
$$
为实值。假定在原图
$$
           \|A_j\|_q\le Cq\quad(q\ge2),\qquad
           \|Y_j\|_q\le C_q\quad(q\ge2) .                           \tag{6}
$$
第二式只按固定阶使用。写 $\bar A,\bar Y$ 为 $k$ 块算术平均。将 (5) 对选择取平均，再在 $k$ 块中无放回抽取 $M=\lfloor k^{1/32}\rfloor$ 块。取 $l\ge2$ 固定偶数，按 Cauchy 抽取 $t^l$ 再除以 $\binom Ml$，得到
$$
       |\langle P_l\rangle|\lesssim_l M^{-l},\qquad
       P_l=\frac1{(k)_{\underline M}}
         \sum_{\text{互异 }j_1,\ldots,j_M}
                  \prod_{a\le l}Y_{j_a}\prod_{l<a\le M} A_{j_a} .
                                                                    \tag{7}
$$
分母是下降阶乘。我们证明
$$
                           \|\bar Y\|_l\lesssim_l k^{-1/32}.         \tag{8}
$$

先有 $\|\bar A-1\|_{2q}\lesssim q^2/\sqrt k$，其中 $2q\le k$ 可随 $k$ 增长。由[稀疏两窗的每块一次证明](../positive/sparse.md#每一块只取一次的高矩)，对 $a_j=A_j-1$ 有 $|\langle e_{2q}(a)\rangle|\le C^{2q}$，因为单次正负腿无需除以 $c$，固定半径的生成函数界对所有次数同时成立。所需 Newton 界可取
$$
      |S|^{2q}\le2(2q)!\,e_{2q}(a)+(Cq B)^{2q},
      \qquad S=\sum a_j,\quad B^2=\sum a_j^2 .
$$
确实若 $|S|\ge 8q B$，在 $\prod(1+t a_j)=e^{St}\exp(\sum_{d\ge2}(-1)^{d-1}t^d\sum a_j^d/d)$ 中用 $|\sum a_j^d|\le B^d$，除首项外的相对误差至多 $\exp(\sum_{d\ge2}(2q B/|S|)^d/d)-1<1/2$。否则在 $|t|=1/(2B)$ 上取 Cauchy 即得，$B=0$ 直接处理。用 (6) 上界 $\|B\|_{2q}\lesssim q\sqrt k$ 即证所需高矩。

取好事件
$$
       E=\{|\bar A-1|\le k^{-1/8},\ \max_j|A_j|\le k^{1/8}\}.
$$
由上述界取 $q=\lfloor k^{1/12}\rfloor$，再用 (6) 的一次表高矩，有 $\Pr(E^c)\le C e^{-c_0 k^{1/12}}$。Hölder 给 $\|P_l\|_2\lesssim_l(C M)^M$，其中 $l$ 份 $Y$ 只用 $4l$ 阶。故 (7) 可改在 $E$ 上读，误差比任何固定负幂还小。

在 $E$ 上，用划分格的容斥将互异和改为可重复求和。设 $Y_*=\max_j|Y_j|$，$\eta=M^2k^{-3/4}$，则
$$
        \frac{(k)_{\underline M}}{k^M}P_l
            \ge \tfrac12|\bar Y|^l-C_l\eta^{l/2}Y_*^l .           \tag{9}
$$
具体地，用置换的圈表示划分，权为置换的符号，每个圈中的指标要求相等。对已经给定的指标表，允许的置换分组在等值类中，符号和即互异指标的指示。恒等置换给 $\bar Y^l\bar A^{M-l}$，其中 $\bar A^{M-l}=1+o(1)$。圈数减少 $j$ 的置换至多 $M^{2j}$ 个，因可用 $j$ 次对换生成。非单点圈合计至多含 $2j$ 个槽。若其中含 $u$ 个 $Y$，则计算每圈的一次平均并按绝对值估计，该项除 $k^{-j}$ 外至多为
$$
                     2 k^{2j/8} Y_*^u|\bar Y|^{l-u}.
$$
因此总误差至多 $C_l\sum_{u=0}^l \eta^{\max(1,u/2)}Y_*^u|\bar Y|^{l-u}$。用 Young 吸收至多四分之一的 $|\bar Y|^l$ 得到 (9)。由 (6)，$\langle Y_*^l\rangle\lesssim_l k^{1/8}$，只取 $8l$ 阶即可。于是 (7)、(9) 及坏事件的可略性给 (8)。

## 代回真点读数

沿用[三向消矩](../positive/front.md#三向平移与单块高矩)的 $h,k,w_a,\nu_u$，块数为 $hk$，$h$ 固定，以下仍以 $k$ 表示其量级。块距至少 $c_h\sqrt{rL}/k\gtrsim_h k^{49}r$，充分大时满足前述稀疏性。可先把 $f$ 换成 $f_0+t f$，其中 $t=0,1,2$，$f_0$ 是 $I_i$ 所在盒附近、相隔固定倍数 $r$ 的非零光滑体积窗，保证 $V(I_i,f_0)\asymp1$。这些上、下界来自[普通尺度比较](../twoplane/regular.md#结论)和分离位置的二点。二次差分恢复原窗。因而将窗对归一到一只需有界系数，以下假定已经归一。

在块 $a$ 依 $|\nu_u|/\sum|\nu_u|$ 选平移，再等概率取两种共轭。取 $b_a$ 等于 $kw_a(\sum|\nu_u|)\operatorname{sgn}\nu_u$。此时 $Y_a$ 是平移块中二次读数减去一次读数乘 $\mu_a$ 后再乘 $kw_a$。同块各平移的 $\mu_a$ 相同。条件 (6) 的一次读数界由正展开把全部平移窗放大到同一体积窗，将真点按上界 $C_h r^{-3}$ 平均，再用两份普通磁窗的高斯矩上界及 Hölder。二次读数的固定矩正是[同块高矩 (5)](../positive/front.md#三向平移与单块高矩)的证明，这一步保留可积二荷纪录。由 (8) 及[一次读数的稀疏高矩](../positive/sparse.md#每一块只取一次的高矩)，对该页的 $U$ 有
$$
                   \|U-\mathbb E D\|_{2m}\lesssim_{m,h} k^{-1/32}.
$$
确实补回的只是一次读数减其期望的有界实权和，再除 $k$。这对任意固定阶足够。结合该页 (4)，先取 $h$、再取 $m$ 足够大，用条件 Jensen 及尾概率积分即得 (1)。在 $L/r$ 有界时直接用反射范数即可。这里没有控制 $2\rho\ge3$ 时同块的高矩。
