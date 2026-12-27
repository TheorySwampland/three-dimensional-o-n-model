# 三条共表臂以自身质量归一以后的分离占时

**研究推导，待复核。** 采用[混合三荷价格](nativepair.md#在有效图上)的三维最近邻零场三四分量、偶周期磁化率端点同温周期热力学极限、W、$3/2<\rho<2$ 宽二荷纪录、严格向外幂及有效图 $q$。不要求 $b_s/g_s$ 有正底，也不对真实三荷预设下界。所用[分格的有限模板](../rise/cell.md#接点布置与标价)一并列入有效图。

## 结论

令 $X_0,Y_0$ 为第一坐标有固定正间隙的两座内盒，$f$ 为非负光滑磁窗，含 $s^{-3}/\sqrt{g_s}$，其光滑密度在两盒邻域有正底。写 $x\in sX_0,y\in sY_0$，位置按 $d\mu=s^{-3}\#$ 积分。沿用[三臂共表](nativepair.md#两根极点间的比较)的 $\mathbb P_x$，即三条 $x\to f$ 共表桥按其质量 $A_{3,x}(f)$ 归一，$T_y^1$ 是第一条桥的原始时间。记
$$
     \beta_x(y)=\mathbb E_x T_y^1/b_s,\qquad
     p_x(y)=\frac{A_{3,x}(S_y,f,f)}{A_{3,x}(f)},\qquad
                      S_y=z_y/\sqrt{g_s} .
$$
$A_{3,x}$ 的参数写磁腿时指放入对应的窗端。$p_x$ 是同一份共表的一枚终点密度除以 $f$ 的光滑函数值。对任意固定 $h\ge1$ 有
$$
 \boxed{\quad
    \sup_{x\in sX_0} \mathbb E_x
         \left(\frac1{s^3 b_s}\sum_{y\in sY_0}T_y^1\right)^h
                                  \lesssim_h 1 .
     \quad}                                                        \tag{1}
$$
特别地 $\int_{Y_0}\beta_x(y)\,d\mu(y)\lesssim1$。因此[混合价格 (3)](nativepair.md#在有效图上)的 $a_x(f)/\gamma_x$ 在另一点 $y$ 上一次积分一致有界。这里的单位为**当前图上这个真点的实际三荷磁矩除以二荷磁矩**。

证明把第三个 $x$ 当作要转移的一根弱腿，在两表都保留 $2x-2f$。这样分母只需要二荷，而带走第三根的那一表只剩一枚重复标记。它的费用是要估计的一访本身加一份终点行。两种价格只会相加，可以把任意一项固定为树根。

## 一个格胞内的单位

简写 $b=b_s,\ g=g_s,\ m=s^3 b$。固定足够大的奇数 $k$，$J$ 为充分大的固定二次幂。取边长 $r$ 的格胞 $E\subset sY_0$，可先略扩大 $Y_0$。在胞内取 $k$ 个编号位置 $y_j$，彼此间距至少 $r/J$。这一节先设 $r$ 大于依赖 $k,J$ 的固定门槛。令
$$
  X=S_x,\quad Y_j=z_{y_j}/\sqrt{a_r},\quad
     a_r=X_r/r^3,\quad B_r=\max_{u\le r}(u/r)^{11/4} b_u,\quad
     c_r=\min(1,B_r/a_r),\quad d=b/g,\quad
     A=A_{3,x}(f)/g^{3/2} .
$$
$X_r$ 表磁盒和，$X$ 是一根真腿。后文 $C(P)$ 表带号表矩，负号表示共轭，重复标签保留。$F$ 代表磁腿 $f$。在当前点列上置
$$
                 Z=1+\sum_{j=1}^k\big(p_x(y_j)+\beta_x(y_j)\big).
$$
对三个取自 $F,Y_1,\ldots,Y_k$ 的标签 $v,w,u$，有
$$
 \begin{aligned}
    C(3X-v-w-u)&\lesssim A Z,\\
    C(2X-Y_j-F)&\gtrsim (r/s)^{3/2} d,\qquad
                           C(2X-Y_j-v)\lesssim d,\\
    C(3X-2Y_j-v)&\lesssim (s/r)^{3/2} A c_r Z.
 \end{aligned}                                                      \tag{2}
$$

先用分离角词于 $X$ 处二荷，得 $C(2X-2F)\asymp d$，$C(2X-Y_j-F)\asymp d\sqrt{g/a_r}$，其中 $(r/s)^{3/2}\lesssim\sqrt{g/a_r}\lesssim1$。由[一访相对方向](../traceaxis/active.md#只需二荷探针的相对方向)，$C(2X-v-w)\lesssim d$，容许重复。故 $P=F+v+w+u$ 有 $A_{2,x}(P)\lesssim A_{2,x}(f)$。由[相邻商的凹性和非负导数](increment.md#增加一根外腿)，
$$
         \gamma_{3,x}(P)\le\gamma_{3,x}(f)
             \left(1+3\sum_{l=v,w,u}\frac{A_{3,x}(l,f,f)}{A_{3,x}(f)}\right)
                         \lesssim Z\gamma_{3,x}(f).
$$
乘回 $A_{2,x}(P)$，保留三份指定标签即得 (2) 首行。

对末行，$Y=Y_j$，在 $3X-2Y-v$ 与 $2X-Y-F$ 中冻结 $2X-Y$，移动 $-v$。由[单枚交换 (3)](../../xy-cft/endpoint/groups.md#只指定一枚时)并平方，
$$
 \begin{split}
 C(3X-2Y-v)\,C(2X-Y-F)\le 2\big[&
       C(3X-2Y-F)C(2X-Y-v)\\
                   &+C(2X-2Y)C(3X-Y-F-v)\big].
 \end{split}
$$
这里 $C(3X-2Y-F)\lesssim A (b/a_r)\beta_x(y_j)$ 由[混合价格 (3)](nativepair.md#在有效图上)，$C(2X-2Y)\lesssim d\,b/a_r$ 由[分离角词](../frame/chamber.md#结论)，$b/a_r\lesssim c_r$。代入前两行即得。若同用真实三荷的对数导数去比较两个负端，会留下两行的乘积，此处只用二荷作分母。

## 在分母保留真二荷

取任一号表 $\sigma_j=\pm1$，$\sum_j\sigma_j=-1$，$I=\{j:\sigma_j=-1\}$。在每个 $y_j$ 附近、$j\in I$，取边长 $\kappa r$ 的小盒，令 $G_j$ 为该盒的指示除以 $r^3\sqrt{a_r}$。这里 $\kappa$ 足够小，只依赖固定几何和 $k,J$。按[各内尺度的普通腿](../frame/stay.md#各内尺度的普通腿)取向，使
$$
      V_q(G_j,Y_j)\gtrsim\kappa^2,\qquad
      V_q(G_j,Y_l)\lesssim_J\kappa^3\ (l\ne j),\qquad
      V_q(G_j,F)\lesssim\kappa^3 .
$$
末项用每个格点到 $f$ 的行和及 $g/a_r\lesssim1$。写 $D_L=\sum_{j\in L}(G_j-Y_j)$。则
$$
                   C(2X-2F+D_I)\gtrsim_{k,J} d .                   \tag{3}
$$

先令各 $G_j$ 再除以 $V_q(G_j,Y_j)$。这种临时归一使自身的偶极为一，接其它 $Y_l$ 或 $F$ 都付 $O_J(\kappa)$。对任一 $L\subset I$，$t=0,1,2$，有
$$
      C(tX-tF+D_L)\lesssim d^{\max(t-1,0)}.
$$
确实先[剥取](../larger/ordinary.md#背景与普通响应)各 $G$ 及其伙伴，留下的 $X$ 一次或二次配各自的普通腿。对 $X$ 两根时的双荷上界由 $A_{2,x}(v,w)/g\lesssim d$，它用 $v,w$ 到 $F$ 的一访相对方向及分离角词即可。若再加 $G_j-Y_j$ 中的 $G_j$ 而将负腿换成 $-F$，上界还乘 $C_J\kappa$。若多加一份 $X-Y_j$，$t=0,1$，上界改成 $C d^t$。

$t=0$ 时 $C(D_L)$ 有统一正底，见[多个偶极的分母 (10)](../../large-charge/tensorhardy.md#多个辅助偶极的分母)。$L=\varnothing$ 时各 $t$ 也有匹配的下界。现在归纳增加 $j\notin L$。用[四标签三角 (1)](../../large-charge/labelexchange.md#三角不等式)，记 $P=tX-tF+D_L$，$t=0,1$。有
$$
 \left|\sqrt{\frac{C(P+X-F+G_j-Y_j)}{C(P+X-F)}}-
       \sqrt{\frac{C(P+G_j-Y_j)}{C(P)}}\right|
 \le
       \sqrt{\frac{C(P+G_j-F)C(P+X-Y_j)}
                     {C(P+X-F)C(P)}}=O_{k,J}(\sqrt\kappa).
$$
所以按 $L$ 的大小逐层取共同小 $\kappa$ 即有下界。恢复各 $G$ 原来的单位得到 (3)。

## 只留下一个重复位置的输出

记 $D=2X-2F+D_I$。当 $l\in I$，有
$$
 \begin{aligned}
      C(D+X-G_l)&\lesssim A Z,\\
      C(D+X-Y_l)&\lesssim (s/r)^9 A c_r Z .
 \end{aligned}                                                      \tag{4}
$$
隐常数可依赖 $k,J$。首行剥取所有剩余 $G$，用 (2) 首行。第二行有两枚 $-Y_l$，简记 $Y=Y_l,\ G_*=G_l$。先保留一对 $G_*-Y$。逐一将其余 $G_j$ 用[单枚交换](../../xy-cft/endpoint/groups.md#只指定一枚时)移到这对组成的辅助表，两边冻结此对。每一步要么带走一根普通负腿，代价有界，要么带走多出的 $-Y$，代价至多为
$$
             C(G_j+G_*-2Y)/C(G_*-Y)
                        \lesssim (s/r)^6 c_r .
$$
用 $G_j,G_*\le C(s/r)^3 F$ 及 $C(2F-2Y)\lesssim b/a_r$ 即可。后一情形可以将剩下的 $G$ 一概剥取，最后用 (2) 首行。这里交换每次至多付一个只依赖 $k$ 的系数，只有带走第二枚 $-Y$ 才使用两次换窗费用。

若一直未带走 $-Y$，最后余
$$
                    P(v,w)=C(3X+G_*-2Y-v-w)
$$
其中 $v,w$ 或为 $F$，或来自其余编号的普通负腿。若 $v$ 不是 $F$，同 $2X-Y-F$ 交换 $-v$，冻结 $2X-Y$。有
$$
 \begin{split}
 P(v,w) C(2X-Y-F)\lesssim{}&
       P(F,w)\, C(2X-Y-v)\\
       &+C(2X+G_*-2Y-w)\, C(3X-Y-F-v)\\
       &+C(3X-2Y-w)\, C(2X+G_*-Y-F-v).
 \end{split}                                                        \tag{5}
$$
末行后一表剥取 $G_*$ 后至多 $C d$。中间一行首表有
$$
                  C(2X+G_*-2Y-w)\lesssim d c_r(s/r)^{3+\eta},
                             \qquad 0<\eta<1/4 .
$$
为此先将 $G_*$ 放大到 $C(s/r)^3 F$。取 $x$ 一组、$Y$ 和可能的 $w=Y_j$ 一组，分别用 $s,r$ 单位。由[不同中心的指定边计价 (1)](../rise/inner.md#有限图计价)及[有效图输入 (2)](../rise/cell.md#接点布置与标价)，$X^2$ 付 $d$，$Y^2$ 付 $c_r(s/r)^\eta$。这一表中 $Y,w$ 同号，它们之间没有一条指定边，故不付同组的 $D_{ij}$。所有跨组的树边价格为一。这里 $X$ 用 $\sqrt g$ 除与用 $\sqrt{a_s}$ 除可比。

将这些界和 (2) 代入 (5)，第一项只须换掉 $v$，至多再换一次 $w$。只余 $P(F,F)$ 时，将 $G_*$ 放大到 $C(s/r)^3 F$，由[三臂一访 (2)–(3)](nativepair.md#两根极点间的比较)，得
$$
                   P(F,F)\lesssim (s/r)^3 A c_r\beta_x(y_l).
$$
每次除分母至多另付 $(s/r)^{3/2}/d$，分子中的二荷因子 $d$ 恰好抵消。合计的幂小于九，得到 (4)。特别是每个乘积里只有一份 $Z$。

## 把第三根移到辅助表

取原表
$$
           R=3X-2F+F+2\sum_j\sigma_j Y_j .
$$
两根负的 $F$ 和一根正的 $F$ 始终保留物理长度。对主表 $R$ 和辅助表 $D$ 冻结
$2X-2F-\sum_{j\in I}Y_j$，使用同一交换式移出剩下的 $X$。可交换的标签为各 $G_l$ 和 $-Y_l$，$l\in I$。故由 (3)–(4)，
$$
  \frac{C(R)}{A}\lesssim \frac Z d
          \sum_{l\in I}\big[
              C(R-X+G_l)+(s/r)^9 c_r C(R-X+Y_l)\big].             \tag{6}
$$
两张输出表都只有两类真点，一处二荷 $X$ 和 $k$ 枚内标记。第一表的 $G_l$ 先放大至 $C(s/r)^3 F$，每枚标记皆为二荷。第二表第 $l$ 枚只剩单腿。

在这两表的指定配对上用[单条内边的上界](../rise/inner.md#有限图计价)。组间的价格为一，同组内每对至多有两条指定边。由于 $X$ 单独成组，$Y$ 组的最大生成树可先在该组内取，所有树边值至少一，接上 $X$ 不改变任一同组道路的最优瓶颈。因此用[最大生成树 (4)](../fock/bottleneck.md#每两处至多两条边)，得到
$$
        \frac{C(R)}A \lesssim Z\, (s/r)^{9+k\eta} c_r^k
                 \sum_{\mathcal T}\prod_{ij\in\mathcal T}D_{ij}^2,
          \qquad
          \sup_{y_i}\frac1{r^3}\sum_{y_j}^{*} D_{ij}^2
                               \lesssim (s/r)^{2\eta}.              \tag{7}
$$
$\mathcal T$ 遍历 $k$ 枚标记上的标号树。最后的行估计按[短距费用 (2)](../rise/cell.md#接点布置与标价)，$D_{ij}$ 只依赖这一对位置和预定的几何参数。同一证明还允许换用不同的固定 $F$ 包络窗。

## 只固定一枚标记的分格自洽

给定 $x$，置 $U=\mathbb E_x\sum_{sY_0}T_y^1/m$，每个格图上有限。把 $sY_0$ 放在边长 $s$ 的格盒分格中，可只计各子胞与 $sY_0$ 的交。把 $J$ 取充分大的二次幂，在 $r=s/J^j$ 的每一格胞内，按第一条臂的时间取 $k$ 枚标记。先只取间距至少 $r/J$ 的部分。按实际次序在 $x$ 以后交替给负正二荷，$k$ 为奇数，故这条臂的终端取正号。另两臂的终端均取负号。由[真实时间切口](../traceaxis/active.md#普通链的绝对时间)，给定有序标记后质量至多 $a_r^k C(R)/A$，这里只须保留一种有编号的配法。三条臂都从 $x$ 出发，因而分子分母各有三根 $X$，放大系数抵消。

在 (7) 的 $Z$ 中选出一项，以它的位置作树根，若为常数则任选一根。对其它 $k-1$ 个编号只保留树边的间距要求，用行界逐叶积分。再对各胞合计时，根只需用
$$
       \sum_{y\in sY_0}(1+p_x(y)+\beta_x(y))\lesssim s^3(1+U).
$$
确实 $p_x$ 是终点密度，$\beta_x$ 是真实时间的均值密度。故第 $j$ 档所有分离部分的 $k$ 次时间积分，在除以 $m^k$ 后总共至多
$$
 C_{k,J,\eta}(1+U)
          (s/r)^{12+3k\eta}
                  (r^3 B_r/m)^k
    \le C'_{k,J,\eta}(1+U)
                 (r/s)^{k(3-\rho-3\eta)-12} .                      \tag{8}
$$
其中额外三次幂是把固定根的 $r^3$ 换成 $s^3$，使用了 $B_r\lesssim(s/r)^\rho b$。选 $\eta$ 充分小，再取 $k$ 充分大使最后的幂严格正。

记整档各胞定标时间的 $k$ 次矩之和为 $U_j$。按[一枚桥的分格](../frame/stay.md#同一张图上的时间)，在每份桥表上若独立抽取的 $k$ 枚标记分离率低于一半，一座子胞必承载固定比例的时间。故
$$
        U_j\le C_k U_{j+1}
              +C_{k,J,\eta}(1+U)
                 J^{-j[k(3-\rho-3\eta)-12]} .
$$
$C_k$ 与 $J$ 无关，取 $J$ 足够大使迭代可和。底档 $r$ 为有界格距时每个胞的原始占时有绝对上界，故 $U_j\lesssim_{k,J,\eta} s^3/m^k$，由 $m\gtrsim s^{3-\rho}$，迭代至此的余项也有界。起初有限个格胞可以合并，得到
$$
       U^k\le \mathbb E_x
                 \left(\sum_{y\in sY_0}T_y^1/m\right)^k
                       \lesssim_{k,J,\eta}1+U .
$$
先得 $U$ 一致有界再代回，$k$ 可任意大，证毕。

这一费用是三条**已指定**臂共同存在时的相对费用。若用三个独立的二点作分母，会遗失所需的真实单位。未要求读完这些臂后的图还留着空带。
