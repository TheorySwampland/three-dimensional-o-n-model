# 不限外端直径时的普通部分与剩余部分

三维最近邻铁磁 XY 取零场自由极限，$s_n\to\beta$ 在
$[\beta_\chi,\beta_m]$ 内。沿用[任意阶普通端](../order.md)的一荷表和归一有向流的记号。假设在该文归纳中，前一阶的空窗结论已对当前构形成立。准确地说，$B_n$ 有固定数目的标号腿，总荷为 $-1$，各腿离原点均趋于无穷远。取一枚负腿 $-y_n$，令 $D_n=B_n+y_n$，只假设对一切固定中性表 $U$，
$$
              \frac{c_{s_n}(D_n+U)}{c_{s_n}(D_n)}
                          \longrightarrow c_\beta(U).
$$
这包含相应流的局部收敛，由[局部降阶乘](../order.md#在带有背景的流上预留有限条键)即得。若在二阶之后只首次尝试三阶，假设自动满足。**不要求**最远与最近外端有任何尺度关系。

沿子列取极限
$$
          F(P)=\lim_n \frac{c_{s_n}(B_n+P)}{c_{s_n}(B_n+0)},
       \qquad f(x)=F(x),\qquad m=\inf_x f(x),                         \tag{1}
$$
$P$ 遍历总荷一的固定整数表，$0$ 单独用作荷时为原点的一枚正腿。有限处移荷保证对角子列存在且各 $F(P)$ 严格正。记 $G=G_\beta$，$a_P$ 为[普通一荷系数](../separation.md#结论)，$\mathcal Q_P$ 为相应单源流，质量 $a_P$。记 $\mathcal F_P$ 为 $\mathbb Q_{B_n+P}$ 按 (1) 的比值加权后的局部极限，质量为 $F(P)$。存在性同样可用降阶乘及[有界荷矩](../../switch/visit/mark.md#余荷固定时的边占用矩)。以下为研究推导，待复核。

## 结论

令 $A_l=Q_l\setminus Q_{\lfloor l/2\rfloor}$，取[好壳](../separation.md#二点的固定平移和好壳)，即
$\sum_{A_l} G\asymp X_l=\sum_{Q_l}G$ 且壳内 $G\asymp X_l/l^3$。则在**任何**这样的半径列上，
$$
   \boxed{\qquad
       \frac1{|A_l|}\sum_{A_l} f\longrightarrow m,\qquad
       \mathcal F_P=m\mathcal Q_P+\mathcal L_P,\qquad
       \mathcal L_P\ge0,\quad\mathcal L_P\perp\mathcal Q_P .
   \qquad}                                                           \tag{2}
$$
写 $h(x)=f(x)-m$，$L(P)=F(P)-m a_P$。要么 $F(P)=a_P$ 对全部模板成立，要么 $h$ 处处严格正，且
$$
 \boxed{\qquad
     \sum_{u\in x+A_l}G(x-u)h(u)\ \ge\
           \big(l-\lfloor l/2\rfloor\big) h(x)
                    \qquad(l\ge1,\ x\in\mathbb Z^3).
 \qquad}                                                             \tag{3}
$$
这里 (3) 不要求好壳。第二种情形中 $h$ 在好壳上的平均趋零，且在任一固定平移的盒中一条从根到无穷远的开迹都需付出 (3)。特别若 $\beta<\beta_m$，则有
$$
                   \limsup_{|u|\to\infty}h(u)/G(u)=\infty ,
$$
因为[内壳温度估计](../../os/temperature.md)给 $G(x)=o(1/|x|)$。

还有直接的能量检验。固定 $i,j$，$e=i-j$ 不一定是物理边。定义
$$
   b_e(w)=\tfrac12 [F(w+e)+F(w-e)]-G(i-j) f(w) .
$$
则
$$
 \boxed{\quad
    \frac{[h(i)-h(j)]^2}{2[h(i)+h(j)]}
       \ \le\ \liminf_{|w|\to\infty}\frac{b_e(w)}{G(w)}
       \ \le\ \limsup_{|w|\to\infty}\frac{b_e(w)}{G(w)}
       \ \le\ \frac{h(i)+h(j)}2 .
 \quad}                                                              \tag{4}
$$
左式 $0/0$ 约定为零。由此，若每条近邻键上有哪怕一个 $w$ 序列使这里的能量比趋零，就有全部 $F(P)=a_P$。$b_e(w)$ 是极限前的 $\operatorname{Cov}(C_{B_n+w},C_e)$ 除以 $c_{s_n}(B_n+0)$，先送 $n$ 再送 $w$。

## 好壳与一份普通流

记 $K$ 为 $D_n$ 背景的开迹核。$K_{uv}\to G(u-v)$ 对每对固定点成立，而 $K_{uy_n}/K_{0y_n}\to f(u)$。对好壳 $A_l$ 令
$$
                d_l=\sum_{A_l} G,\qquad
                t_l=d_l^{-1}\sum_{u\in A_l}G(u)f(u).
$$
由[好壳二访](../order.md#从空窗到普通端的平移比)有 $t_l\le C$。该文用的是壳中一个盒，这里相同证明直接取整壳，只需
$\sum_{u\in A_l}G(u-v)\le X_{2l}$。
记 $t$ 为任一极限点，在证明中只取 $t_l\to t$ 的半径。

对于只改固定有限条键的正削弱，用撇号表示该图的系数，$F'(P)$ 的分母仍用未改图。在极限前固定改动时权重是受影响箭头重数的乘子幂，除以相应真空期望。因此局部收敛也给出 $F'(P)$ 的存在性。先证明
$$
                             F'(P)\ge t\,a'_P .                        \tag{5}
$$
以下叫作预留的键集取成固定连通集，覆盖 $P,0$、原先要改的全部键，并将该集合上的每条键都严格减弱。记 $U=P-0$，$d=c'_\beta(U)>0$。在撇号图上取 $D_n+U$ 为背景，核为 $T$。由假设及局部降阶乘，
$$
 T_{0v}\longrightarrow c'_\beta(P-v)/d,\quad
 T_{vw}\longrightarrow c'_\beta(U+v-w)/d,\quad
 c'_{s_n}(D_n+U)/c_{s_n}(D_n)\longrightarrow d .                      \tag{6}
$$
对末腿的估计不要求 $f$ 已知为常数。具体地，[局部耦合 (4)](../order.md#一条开迹给出的局部耦合)给出
$$
  \limsup_n d_{\rm TV}(\mathbb Q_{B_n+v}|_W,\mathbb Q_{D_n}|_W)
         \le \frac{1}{f(v)}\sum_{z\in W}G(v-z) f(z)
$$
于任何固定有限窗 $W$。由于预留键上的乘子均严格小于一，乘上实现 $-U$ 的降阶乘后仍是有界的局部读数。把上式乘回 $f(v)$，再用 (6)，得
$$
          \lim_n\frac{c_{s_n}(D_n)}{c_{s_n}(B_n+0)} T_{vy_n}
                         =f(v)+O_{P,J'}(G(v)).
                                                                        \tag{7}
$$
这一步的误差没有除以可能很小的 $f(v)$。

将背景 $0\to y_n$ 开迹的质量乘以 (7) 中 $T$ 前的因子，称为 $\mathcal M$。访问数以 $d_l$ 归一记 $V_l$。先固定壳送 $n$，再沿所选半径送 $l$。由 (6)、(7) 和 $c'_\beta(P-v)/G(v)\to a'_P$，一阶矩趋于 $a'_P t/d$。同壳二阶矩一致有界。事实上中间腿在送 $n$ 后为
$$
                 G(v-w)+O_{P,J'}(G(v)G(w)),
$$
由[固定中性团](../separation.md#固定局部更改下的短程项)得到。用 $\sum_{A_l}G(v-w)\le X_{2l}$ 和 $t_l=O(1)$ 即可，对末腿只需一次 $f$。

对两壳先送外壳 $l'$，后送内壳 $l$，二阶混合矩的上极限至多 $a'_P t/d$。确实，[保序二访](../separation.md#保留顺序的二访界)中正序一项先对外壳求和，用 $G(v-w)/G(w)\to1$（$v$ 固定，$|w|\to\infty$），末腿用 (7)。背景误差多付一个 $G(v)$，送内壳时消失。反序一项的外壳出现 $G(w)^2/d_{l'}$，按外壳求和后趋零，内壳的 $f$ 此时固定。几何平均由 Cauchy 消去。于是取任意多个依次充分远的壳，平均 $V_l$ 后用 $\mathcal M(1)\ge2\mathcal M(V)-\mathcal M(V^2)$，总质量的下极限至少是 $a'_P t/d$。这证明 (5)。若改动没有覆盖全部预留集，把多余的预留量降至零，由固定窗重数读数的连续性即可。

对未改图的 $P=x$ 得 $f(x)\ge t$，所以 $m\ge t$。又逐点 $f\ge m$，故 $t=m$。由好壳两边比较，(2) 的普通平均也成立。

## 精确模式与尾事件

对任意固定有限组底边 $E$ 同时指定双向计数 $n$。删去这些键后精确模式的质量是
$$
           \left(\prod_{a\text{ 有向}}\frac{(\beta/2)^{n_a}}{n_a!}\right)
              \frac{Z_{\setminus E}}Z\,F^{\setminus E}(P-\partial n).
$$
这里删键的上标是把乘子降至零，用局部重数的有界收敛即可，$Z_{\setminus E}/Z$ 也只是一项局部期望。普通流用同一式换成 $a^{\setminus E}$。由 (5) 得每个精确模式上的支配，所以 $\mathcal F_P\ge m\mathcal Q_P$ 作为整份测度成立。

先看 $P=0$。两份流都满足相同的局部重数条件核，由[单源尾平凡](../../embedding/association/source-tail.md#结论)，$\mathcal F_0$ 的绝对连续部分为 $t_0\mathcal Q_0$。确实两份流的条件核相同，绝对连续部分的密度在任一固定窗外可读。用把 $0$ 移到 $x$ 的非负降阶乘读数，这一支配给 $f(x)\ge t_0 a_x=t_0$。所以 $t_0=m$。

任意两张总荷一表 $P,Q$ 的流在尾部有共同的换源公式。固定一份非负有向计数 $n$，$\partial n=P-Q$。在 $\mathcal F_P$ 上乘对应的缩放降阶乘再扣除 $n$，推前恰为 $\mathcal F_Q$，对普通流亦然。这个公式可对固定柱测试在有限图中逐项消去阶乘，再用一致高阶矩和单调类取得。因此存在同一个尾事件 $E_*$，在所有 $\mathcal Q_P$ 下零测，并且每个 $\mathcal F_P$ 限于 $E_*$ 后恰为 $\mathcal L_P$。为此在根 $0$ 的分解中取承载奇异部分的尾事件，再对每张表用上述扣除公式。所取事件可以逐有限修改不变，若起初只有各有限窗外的模零版本，取嵌套穷竭各版本的上极限即可。由反向的有限扣除，若任一 $L(P)=0$，则所有 $L$ 都为零。这给出 (2) 及其二择性。

## 实际配对的传递

给两份独立的有向流 $\mathcal F_x$ 与真空 $\mathcal R$ 在和方向逐点均匀配对。几乎每个样本恰有根处一条无穷射线，其余全是有限圈，且
$$
            (\mathcal F_x\otimes\mathcal R)(I_u)=G(x-u) f(u)
                                                                        \tag{8}
$$
对所有 $u$ 成立。这里 $I_u$ 是根线访问 $u$ 的指示。给出无穷远极限传递的细节。有限端取 $\mathbb Q_{B_n+x},\mathbb Q_{-D_n}$，和方向有唯一 $x\to y_n$ 开迹。[每次访问的前段比较 (2)](../../embedding/association/difference-line.md#每次访问的前段比较)对背景 $D_n$ 仍成立，因为其中常数只需要各行的总标签数有界。在其归一化的右侧，第一项是 $D_n+x-u,-D_n$ 这两份流上 $x\to u$ 的迟到量，另乘只涉及
$$
                 c_{s_n}(D_n+x-u)/c_{s_n}(D_n),\qquad
                 c_{s_n}(B_n+u)/c_{s_n}(B_n+x)
$$
的固定点有界因子。第一项在局部趋于 $\mathcal R_{x-u}/G(x-u)$ 与真空的独立乘积，其中 $x\to u$ 的开迹在有限步内完成，所以迟到量消失。对此先用开迹长度超过截断步数的概率，再用固定点度数的一致高阶矩。故 $x\to y_n$ 的访问无迟到，(8) 由[背景单访](../../switch/background.md#定理)得到。若有额外双向无穷线，按[同一局部接线论证](../../embedding/association/difference-line.md#每次访问的前段比较)把任意长的段接入根线便与无迟到矛盾。有限改动绝对连续性来自上述重数扣除公式。

普通流在 (8) 中对应 $f\equiv1$。两式相减，得到 $\mathcal L_x\otimes\mathcal R$ 上的命中质量恰为 $G(x-u)h(u)$。无穷射线每个壳至少经过其厚度那么多个不同点，即得 (3)。由[红外上界](../../infrared/sharpness/extension.md)，每个壳都有 $\sum G^2\le C l$。若 $\beta<\beta_m$，则由[内壳温度估计](../../os/temperature.md)是 $o(l)$，由此得 (3) 后所述的比值发散。指定的 $\beta_m$ 若未另知该小量，只保留 (3)。

## 剩余部分上的换腿

对任意固定 $i,j,w$，有
$$
 |h(i)G(j-w)-h(j)G(i-w)|
 \le L(i+j-w)
 \le h(i)G(j-w)+h(j)G(i-w).                                         \tag{9}
$$
证明在 $\mathcal L_{i+j-w}\otimes\mathcal R$ 上作差向配对，正端 $i,j$，负端 $w$。$w$ 的入向路径必来自这两枚正端之一。否则它向过去无穷，而两枚正端都走到无穷远。沿一条固定格路在第一份添 $w\to j$ 并在两处相接，即可将该入向路径和 $j$ 的出向路径接成一条双向无穷线，留下 $i$ 根射线。这在 $\mathcal L_i\otimes\mathcal R$ 下由 (8) 不可能。此处差向和向在真空全反号后同律。添边和指定局部配对在目标律下绝对连续，尾事件 $E_*$ 不变，允许标号重合。两端相接后即使经过同一点多次，也只用各次不同的半边。

于是反转配到 $w$ 的有限开迹，得到 $\mathcal L_i\otimes\mathcal R_{j-w}$ 或 $\mathcal L_j\otimes\mathcal R_{i-w}$。$\mathcal R_{A}$ 为固定中性表 $A$ 的流，质量 $c_\beta(A)$。对每条具体的有限开迹只涉及有限边和配对，有限图保权式可先对其同任意局部事件的交集取极限，再按单调类加入 $E_*$。反向恢复也只需识别外腿。放开所到事件给上界。反过来从 $\mathcal L_i\otimes\mathcal R_{j-w}$ 的差向读 $i,w$ 两正端与 $j$ 负端，用同一排除入向尾的论证，按 $j$ 的两种连接反转到另外两项即得下界。此时若有入向尾，可以在第二份添 $w\to j$ 并改配，成为 $\mathcal L_i\otimes\mathcal R$ 中的额外无穷线。

以上移一条开迹时，两份物理流的差方向作全迹反向，和方向不变。等价于沿该迹交换两份的物理箭头，方向由原来的物理箭头保留。每条带号副本的原有无向边与合计重数不变。只对有限开迹作此操作，因而尾事件可以随第一份流保留。

## 能量的上下界

(9) 同样适用于原 $F,f$。特别 $F(i+j-w)\le f(i)G(j-w)+f(j)G(i-w)$。对普通一荷部分，由[零融合](../zero.md#定理)及固定移荷，
$$
                       a_{i+j-w}/G(w)\longrightarrow0 .
$$
确实先把 $j$ 移到 $i$，只需 $A(i-w)=o(G(i-w))$。所以
$$
  \limsup_{|w|\to\infty} F(i+j-w)/G(w)\le h(i)+h(j).
$$
用[任意荷行列式](../rank.md#两对任意一荷)于模板 $-B_n,w,i,j$，送 $n$ 后得
$$
      [f(i)G(j-w)-f(j)G(i-w)]^2
                     \le 2 b_e(w) F(i+j-w).
$$
这给出 (4) 左界。

为证右界，在 (9) 中分别让 $i,w$ 或 $j,w$ 作两个正端，得到
$$
  |L(w+i-j)-h(w)G(i-j)|\le h(i)G(w-j)
$$
及交换 $i,j$ 的式子。普通部分的相应能量误差由[能量比较 (1)](../../embedding/energy.md#精确比较)送一个端点到无穷后至多 $a_{i+j-w}/2=o(G(w))$。两式相加即得 (4) 右界。

这里的剩余部分若存在，仍满足整个格点模型一份单源和一份真空的实际命中及换腿公式；其好壳平均为零。没有排除它通过比普通单源稀疏的命中而存活。
