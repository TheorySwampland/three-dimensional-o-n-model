# 到场路按弱端零场响应计费的相对最大值

**原格推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，取[非零全格距磁极限 W](../normalization.md)、[标准柱曲率界 H](../../os/vector/twist.md)。尺度参数先固定，再送格距。这次读**一端是实际纵场**的横向路。与[两枚普通弱端的最大值门槛](../kelvin/budget-hit.md)相比，另一端换成了外场，右边也改用一份普通二点平均。这个单位在一荷纪录上可远小于路的总质量。

## 结论

有限原格图在 $Q_{16s}$ 中完整，外部可任意删弱格边和振幅。实际非负纵场 $h$ 支在 $Q_s$，$x\notin Q_{12s}$，也可按非负端权求和。记 $G$ 为本图撤场后的点积核，$a_s^2=g_s$ 和 $b_s^2$ 分别为全格普通和二荷二点轴值，$\Gamma_s=s^3 b_s$。置
$$
 \begin{gathered}
  \tau=3-D_2,\quad q=2\Delta,\quad \alpha=D_2-q,\qquad
                  0<\alpha<1/2,\\
  F=\operatorname{unif}(Q_{10s}),\qquad
     X=G(x,F)>0,\qquad Y=X/a_s,\qquad \pi=\mu_{xh,h},\\
  A=Q_{5s}\setminus Q_{3s},\qquad Z=T_A/\Gamma_s .
 \end{gathered}
$$
$\pi$ 是[真实横向路](../wire/field.md)，总质量 $m_h(x)$。$C_h$ 表同一图的复荷矩，读数与场均带各点实际振幅。下文所有上确界遍历上述图、$x,h$。

对任意 $0<\epsilon<1$，有
$$
 \boxed{\begin{aligned}
    \limsup_{s\to\infty}\ \sup
       \frac1Y\int\max_{B} \frac{T_{B\cap A}}{\Gamma_s}\,d\pi
          &\le C_\epsilon K^{-\tau+\epsilon},\\
    \limsup_{s\to\infty}\ \sup
       \frac1Y\int Z\mathbf1_{\{Z\le u\}}\,d\pi
          &\le C_\epsilon u^{1-\epsilon}.
 \end{aligned}}                                                     \tag{1}
$$
第一行 $K\ge2$，$B$ 遍历所有半径 $\lfloor s/K\rfloor$ 的格盒。第二行 $0<u\le1$。不能在 (1) 的上极限以内把 $K$ 或 $1/u$ 随 $s$ 增至无穷。

关键是保留一枚从标记到场的同号腿，因而在高荷磁团上多出一荷。证明中另取更细的一档，要求附加配偶都避开这一小盒。为了让回避的代价低于增一荷的收益，计入一条碰盒附加路后，仍保留删去一根标签的磁矩。

## 各层的局部损失

置 $A^+=Q_{6s}\setminus Q_{2s}$。以固定多座小固定比例格块覆盖 $A^+$，各块的所需保护邻域都在 $Q_{9s}$ 内且避开 $h$。由[实际到场路的双窗 (7)](../wire/field.md#任意弱腿到实际全场)、撤场、全正一臂和密度比较，
$$
         \int (T_{A^+}/\Gamma_s)\,d\pi\lesssim Y .
                                                                    \tag{2}
$$
对固定 $K$、随后充分大的 $s$，用步长 $\lfloor s/K\rfloor$ 的固定倍格盒覆盖 $A$，令 $W_K=\max_B T_{B\cap A}/\Gamma_s$。各格盒的固定倍放大都在 $A^+$ 内时，按[带场双弱端上矩 (6)](../wire/field.md#直接读正场中的一访)在每盒估计再求和，由有界重叠及 (2)，对任意固定 $p>1$ 有
$$
                   \int W_K^p\,d\pi
                        \le C_p K^{-\tau(p-1)}Y .                  \tag{3}
$$
有限个小 $K$ 仍用 (2) 中的固定覆盖和同一上矩。这里及以下的 $K$ 幂直接用固定倍率的正规变化，格距下限可依赖倍率。

用[磁矩检验](quiet.md#图和检验)的 $J_D$，其中指数参数取一。若尺度 $l$ 上步长 $l$ 的盒半径取 $20l$，位置在 $A$ 的 $s/4$ 邻域内，则任给 $\eta>0$，当 $l\le c_\eta s$ 时，坏盒数 $N_l$ 满足
$$
        \int N_l\,d\pi
             \lesssim_\eta \Gamma_s Y/\Gamma_l,\qquad
        D\text{ 坏}\iff J_D(\infty)-J_D(q_0-T)>\eta .              \tag{4}
$$
$q_0$ 是初始平方振幅，$q_0-T$ 的读数一律撤场。确实按[保护后估计磁矩 (3)–(4)](quiet.md#保护后才估计磁矩)取时间剂量零，只留一次场路保护。每盒的坏路质量至多为固定倍的 $\int\min(1,T_D/\Gamma_l)d\pi$，去掉截断后用 (2) 求和。先取局部完整倍数使全格截断误差小于 $\eta/2$，再取 $c_\eta$。这里 $c_\eta$ 不依赖 $s$。

## 一项带任意幂的剔除

设 $P_0>0$ 任意固定。对每个充分大的实数 $L$ 及随后充分大的 $s$，存在只读 $\pi$ 的事件 $\mathcal E$ 使
$$
 \boxed{\qquad
       \pi(\mathcal E^c)\le C_{P_0} L^\tau Y,\qquad
       \int_{\mathcal E} Z\,d\pi\le C_{P_0} L^{-P_0}Y.
       \qquad}                                                      \tag{5}
$$
取[同号团主幂](../multiplication/exponent.md) $p_j$ 及相邻差 $d_j=p_j-p_{j-1}$。$d_j$ 不减且趋于无穷。固定[小接线指数](../smoothing/pin.md) $1/2<\gamma<\lambda_1$，于是 $\alpha<\gamma$。选取固定的大整数 $j$，置
$$
             B=1+d_j/\gamma,\qquad
             d_{j+1}-\Delta-1-\alpha B>P_0 .
                                                                    \tag{6}
$$
可预取 $d_j>2$。所有后续固定几何均可依赖 $j$。写
$$
             d=\lfloor s/L\rfloor,\qquad
             l=\lfloor s/L^B\rfloor,\qquad R=\lfloor c s\rfloor ,
$$
$c$ 取充分小的固定数。用步长 $l$、半径 $l$ 的小盒 $J$ 覆盖 $A$，只留与 $A$ 相交者。对每座中心 $o$，取
$$
   U=\operatorname{unif}(Q_d(o+4d e_1)),\qquad
   V=\operatorname{unif}(Q_R(o+4R e_1)),\qquad
   P=jU-jV .
$$
每枚概率标签均独立求和。$c$ 足够小时，这些窗在 $A^+$ 内，且离 $h$ 固定正倍 $s$。$L$ 取大后各窗和 $J$ 的间隙分别与 $d,R$ 可比。

### 用好盒传递所有分母

存在满足 (5) 第一项的 $\mathcal E$，使每份记录上的余振幅 $p=q_0-T$ 同时对所有 $o$ 满足
$$
          C_h^p(P)\ \ge\ C_0^p(P)
            \ \ge\ c_j (a_d a_R)^j L^{-p_j-1}=:F_* .
                                                                    \tag{7}
$$
第一步是 Ginibre。第二步只用[多尺度链中两端都完好的一步 (4)](chain.md#各段的费用)，明确说明取参。

取充分大的二的幂 $M$。从 $d$ 开始按 $M$ 倍逐档上升，最后一步取倍率在 $[M,M^2]$ 的剩余部分至 $R$。可将中间半径取为 $M^i d$。在每个半径 $t$ 使用 $Q_t(o+4t e_1)$，其本身与下一座较小的窗都在相应 $20t$ 网格盒中。$\mathcal E$ 要求所有这些档的 (4) 所列盒都合格，门槛 $\eta$ 在 $M$ 后固定，再选 $c$ 足够小。各档使用同一个公共网格，不按 $o$ 重复计数。由 (4) 及 $\Gamma$ 的正指数，$s$ 充分大时几何和至多 $C_j L^\tau Y$。

在每座窗裁去任意小固定比例的坏行后，留下满足[中位数传递 (1)](median.md#结论)的集合。相邻档的半径比为 $M$ 时，归一磁矩的中位数下界是 $c'_j M^{-p_j}$，$c'_j>0$ 与 $M$ 无关。正如[局部传递](chain.md#各段的费用)，在全格先把外窗移至标准远模板，再用[固定倍率的磁矩下界 (1)](../multiplication/lower.md#一枚中介窗给全部同号团的统一下界)及逐表上界。两窗在同一好盒，故 $J_D$ 的第 $j$ 项控制平均损失，取 $\eta$ 充分小即能保留至少一半。最后一步只需 $c_{M,j}>0$，可用同一比较。按[中位数传递 (3)](median.md#结论)串联，所有固定的逐步费用合计被 $L$ 的一次幂吸收，只须预先把 $M$ 取足够大。两端将中位数下界放回未裁的平均只付常数。这证明 (7)。

### 只删去一条碰盒的附加路

固定一座 $J$。对 $P$ 的两个同号团作下列估计，此处上标省略表示初图。对 $m=j-1,j$ 及 $n=j-1,j$，
$$
       C_h(mU-nV)\le C_j a_d^m a_R^n L^{-p_m}.
                                                                    \tag{8}
$$
还有 $f_J$ 为 $J$ 的均匀概率时，
$$
       C_h(f_J+jU-jV)\le C_j a_d^{j+1}a_R^j L^{-p_{j+1}} .
                                                                    \tag{9}
$$
两式均只要求 $L$ 固定后 $s$ 充分大。给内团外侧距离 $c' R$ 的完整壳及 $V$ 自己半径 $3R/2$ 的外壳，$c'>0$ 固定充分小，二者彼此分离。先将 $V$ 的 $n$ 个负腿换成条件预测，按[全正一臂和同号次乘性](../crown.md)付 $C_j a_R^n$。内团的预测一阶绝对矩可在完整自由盒估计，边缘支配常数由 H 统一给出，见[分离盒预测 (1)](../twoleg/shell.md#联合响应)及[单镜到壳的固定倍率用法 (2)](../operator/minor.md#普通内窗与任意真外端)。外部纵场可接成共同自由角，内外均同转的读数加上此角处的补偿荷即可。

对 (9) 的内团，所有标签在 $Q_{6d}(o)$ 内。任意一枚指定 $f_J$ 位置时，在镜距 $h'\ge C_*6d$ 处，整组的全格单镜范数由[逐腿换宽 (1)](../twoleg/width.md#一根内腿)在两端各用一次，至多为 $C_j N_{j+1}(h',6d)$。在起始半径为 $12d$ 的壳上，条件均值模按同号配对至多 $C_j a_d^{j+1}$，也不需 $f_J$ 有 $d$ 级的密度。在[单镜到壳 (4)](../twoleg/shell.md#单镜面上的量)可把起始半径直接取到 $C_*6d$，取幂严格大于 $p_{j+1}$，逐个二进档使用[磁团主幂的双向常数](../multiplication/lower.md)。只有固定 $L$ 所需的有限多档，故一阶预测的上极限按 $a_d^{j+1}$ 归一后至多是 $C_j L^{-p_{j+1}}$。这就给出 (9)。(8) 同理，且没有额外窄腿。所用常数可依赖 $c$，不随 $L$ 增大。

固定 $L_0$ 足够大，足以在 $L_0J$ 未受损时使用下文的带场一访。对给定的 $\pi\in\mathcal E$，在其余图上展开 $C_h^p(P)$ 的实际配偶。若某条配偶路触及 $L_0J$，指定它先读。对每种可能的端点标签，这条路的质量上界依次为
$$
 \begin{array}{c|c}
    U\leftrightarrow V & C a_d a_R(l/d)^{2\gamma}\\
    U\to h             & C a_d (l/d)^{2\gamma}\\
    V\to h             & C a_R (l/d)^{2\gamma}.
 \end{array}                                                       \tag{10}
$$
第一行先撤场，另两行按[到共同自由点的首段](../pressure/ghost.md#在共同自由点停下)扩为增广图普通桥。用[两侧小接线加端点一臂](../aperture/factorial.md#多尺度目标)于 $J$，距离单位取 $d$ 的小固定倍，在 $U$ 实际标签处再给半径 $c'd$ 的普通邻域，在 $V$ 实际标签处可用半径 $c'R$，与 $J$ 的小接线及另一端均分离。普通端均用全正一臂上盖，场点只用一。所有估计容许余图删弱。第一行的指定异号直配有因子二，计入常数。

指定的这条读完，其余标签用 Ginibre 放大回初图，仍保留整个剩余词并用 (8)，不逐个拆成普通腿。合计碰到 $L_0J$ 的附加表质量至多
$$
     C_j(a_d a_R)^j (l/d)^{2\gamma} L^{-p_{j-1}}
                  \le C'_j L^{1-d_j}F_* .
$$
这里用了 $p_j-p_{j-1}=d_j$ 与 (6)。取 $L$ 足够大，该量小于 $F_*/2$，所以每份 $\mathcal E$ 记录上全避 $L_0J$ 的附加配偶质量至少为 $F_*/2$。

### 在小盒留下位置到场的一枚腿

按实际时间换序，先给初图上 $P$ 的配偶表 $\rho$，其总质量为 $C_h(P)$，并用 $p'$ 表它留下的平方振幅。限于全避 $L_0J$ 的表，故 $p'$ 在 $L_0J$ 完整。放开根路的 $\mathcal E$ 限制，并用[同一场的双窗 (7)](../wire/field.md#任意弱腿到实际全场)，
$$
 \begin{aligned}
   \frac{F_*}{2\Gamma_l}\int_{\mathcal E} T_J\,d\pi
     &\le \int_{\{\rho\text{ 避 }L_0J\}}d\rho\,
               \frac1{\Gamma_l}\int T_J\,d\mu_{xh,h}^{p'}\\
     &\le \frac{C}{g_l}
          \int K_h^{p'}(x,f_J)m_h^{p'}(f_J)\,d\rho\\
     &\le \frac{C G(x,f_J)}{g_l}\,C_h(f_J+jU-jV).
 \end{aligned}                                                     \tag{11}
$$
最后一行先撤掉 $x\to f_J$ 上的纵场，按零场二点的 Ginibre 回复初图。另一枚 $f_J$ 标签必须保留到 $\rho$ 积完，实际接场的贡献是 $f_J+jU-jV$ 里的一部分配偶，放开指定只会增大。没有假设单独的 $K_h^{p'}$ 对 $p'$ 单调。

各 $f_J$ 的和逐点至多 $C(s/l)^3 F$。用 (7)、(9)、(11) 求和，
$$
      \int_{\mathcal E} Z\,d\pi
         \le C_j \frac{(s/l)^3\Gamma_l}{\Gamma_s}
                  \frac{a_d X}{g_l}\, L^{-d_{j+1}+1}
         \le C'_j Y L^{\alpha B+\Delta-d_{j+1}+1}.
$$
按 (6) 即得 (5) 第二项。

## 返回原时间

对 $0<u\le1$ 在 (5) 取 $L=u^{-\delta}$，先令 $\tau\delta<\epsilon$，再取 $P_0$ 使 $\delta P_0>1$。在 $\mathcal E^c$ 上只用 $Z\le u$，得 (1) 第二行。对第一行取 $L=K^\delta$，$\delta$ 充分小。在 $\mathcal E$ 中用 $W_K\le Z$。在补事件上由 (3) 和 Hölder 得
$$
    \int_{\mathcal E^c} W_K\,d\pi
          \le C_{p,P_0} Y K^{-\tau(1-\delta)(1-1/p)} .
$$
先取 $\delta$ 小，再令 $p,P_0$ 足够大，得到 (1)。有界的 $K,1/u$ 直接由 (2) 调整常数。

上述右侧采用 $Y=G(x,F)/a_s$。若把实际场 $h$ 取为极小的单点权，左边也随之变小，不能除以该权再断言任意两弱端普通桥的相对最大值。直接把 (1) 用在一荷纪录上，命中换成一访仍要交[普通桥常数](../wire/hard.md)，[已知的比较](../pruning/transfer.md)尚未把这项费用降到一荷纪录本身。
