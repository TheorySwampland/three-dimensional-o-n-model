# 两端二荷纪录上的精确融合比较与二荷指数

**研究推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。使用[裂腿](split.md)的 $G,C,a_n,b_n,B(n)$，记 $d_n=b_n/a_n$。固定 $3/2<\rho<3$，$B(n)=\max_{1\le j\le n}(j/n)^\rho b_j$。先只要求两个二进半径 $r\le R/4$ 满足 $B(n)\le C_* b_n$ 于 $n=r,R$。不预设两端荷比可比，也不要求其间任何二荷纪录。记
$$
            a=a_r,\quad b=b_r,\quad A=a_R,\quad B=b_R .
$$
$h$ 是支在 $Q_{3r}$ 的非负概率窗，在 $Q_{5r/2}$ 上至少为 $c_* r^{-3}$。$h'$ 是关于 $x_1=2R$ 的反射。令 $x=4Re_1$，$H_{uv}(x)=C(2x-u-v)$，$Z(h)=\sum h_u z_u$，写
$$
    I=\langle z_x^2\bar Z(h)^2\rangle,\qquad
    M=\langle Z(h)^2\bar Z(h')^2\rangle,\qquad P=G(h,h').
$$

## 结论

在上述两个纪录上有
$$
  \boxed{\quad
     I=\sum_{u,v}h_uh_v H_{uv}(x)\asymp B^2/d_r,\qquad
     \frac{M}{A^2}\asymp 1-\frac{\Lambda(h,h')}{P}
                  \asymp (d_R/d_r)^2 .
          \quad}                                                    \tag{1}
$$
$\Lambda$ 是[首参数](../source.md)。常数只依赖 $\rho,C_*,c_*$ 和模型。第一式特别允许 $Q_{3r}$ 的均匀概率窗。对上界不要求窗密度下界。若 $x$ 在距近团 $R$ 的固定倍率范围内，$u,v$ 在直径 $O(r)$ 的同一近团，与 $x$ 距离可比于 $R$，则逐点仍有 $H_{uv}(x)\lesssim B^2/d_r$，常数允许依赖这些几何界。

假设按非零探针方差归一有[非零全格距磁场极限](../normalization.md)。则存在 $0<\alpha\le3/2-2\Delta<1/2$，使
$$
 \boxed{\quad
   d_R/d_r=(r/R)^{\alpha+o(1)}\quad (R/r\to\infty),\qquad
   \langle z_0^2\bar z_y^2\rangle=|y|^{-2(2\Delta+\alpha)+o(1)}
                                          \quad (|y|\to\infty).
       \quad}                                                       \tag{2}
$$
第一式对所有整数 $1\le r\le R$ 一致。连续场中，按概率归一、半径 $\delta$ 的两个固定形状正反射窗在单位距离的同号四点及相对首参数亏损均与 $\delta^{2\alpha}$ 上下同阶。原格上任一先固定倍率 $R/r$ 再送 $r\to\infty$ 的极限，$d_R/d_r$ 亦与 $(r/R)^\alpha$ 上下同阶，常数不依赖倍率。未从固定倍率收敛推出原格上的全区间常数比较或正规变化。

## 两端的逐点上界

由[二荷纪录的普通比较 (1)](../../non-gaussianity/twoplane/regular.md)和[驻留比较 (3)](../../embedding/association/residence-power.md#结论)，有 $d_R\lesssim d_r$。在 $r,R$ 的各自固定倍率上，普通轴值、真二荷单位、普通盒平均各自可比，且 $t(z)\asymp d_n$ 于 $|z|\asymp n$，$n=r,R$。同一半径的固定倍率仍是常数放宽的近纪录，由 $b$ 轴向对数凸及 $B$ 的定义得到。

取远点 $x$ 和近团内 $u,v$ 如 (1) 后。若 $R/r$ 有界，或 $d_R/d_r$ 不小，则[逐腿反射 (1)](../../large-charge/pointmirror.md)给 $H_{uv}(x)\lesssim AB\lesssim B^2/d_r$。否则用[裂腿单段 (4)](split.md#二荷纪录处的一段)，两锚点均取 $x$，段长上限取 $k\asymp r$ 覆盖整个近团，$t(x-u),t(x-v)$ 均足够小。两个真同点费用各至多 $C B^2$，所以仍有 $H_{uv}(x)\lesssim B^2/d_r$。当远端的两腿也在直径 $O(r)$ 的团内时，再对这两腿用一次同一单段，所得上界是 $C B^2/d_r^2$。若荷比不小，则复 Wick 已足够。这就证明 $I,M$ 的上界。

## 远标之后保留同一远二荷的费用

沿用[奇数次近访](../drift/visits.md)的构造及式号。$u,v$ 独立均匀，分别在 $2re_1+Q_{r/16}$ 和 $Q_{r/16}$。在 $u$ 到 $v$ 的实色开迹上标记远点 $x$ 的一次接合，按接合权计入测度 $\nu_{uv}$，总质量的热力学极限为 $H_{uv}(x)/8$。只读远标以后的接合，$T$ 为 $D_v=\{y:\epsilon r\le |y-v|\le2\epsilon r\}$ 上总接合权，$\epsilon>0$ 充分小且固定。任取奇数 $m\ge3$ 使 $m(3-\rho)>3$，则
$$
        \boxed{\quad \limsup_{\rm vol}\int T^m\,d\nu_{uv}
                        \lesssim (B^2/d_r)(r^3 b)^m .\quad}        \tag{3}
$$
这里及以下可先取 $r$ 充分大。旧估计中 $AB$ 与 $B^2/d_r$ 的差恰是需要保留的 $d_r/d_R$。

具体地，在[辅助远边的交换表 (7)](../drift/visits.md)中，$m$ 枚近标互距至少 $l$，$b[l]=b(r/l)^\rho$，$D=g(\lfloor l/M_0\rfloor)$，$M_0$ 是该证明充分大的固定数，$n=(m+1)/2$。记 $L=B^2/d_r$。交换表第一列的单远腿估计均不变。第二列后两行把 $2x$ 连同两枚伙伴一起抽出，这两枚伙伴始终在同一个 $O(r)$ 团，故其费用可以从 $AB$ 改成 $L$。第二列首行的再次交换中，输出 $K_{xt}$ 仍付 $C B^2$，输出 $H_{tj}(x)$ 改付 $C L$。于是整张表的两列上界变成
$$
 \begin{array}{c|c|c}
 t&\text{单远腿}&\text{远二荷}\\ \hline
 t\in I_{\rm odd}& C A D b[l]^{m-1}
           & C (B^2 D^{n-1}+L b[l]D^{n-2})\\
 t=u& C A b[l]^m & C L D^{n-1}\\
 t=p_y& C A D b[l]^m & C L D^{n-2}.
 \end{array}
$$
$I_{\rm odd}$ 表示奇数位置的标记集。辅助分母 $\gtrsim A D^{n-1}$ 和单远腿递推只用两端近纪录，不用 $d_r\lesssim d_R$。又 $D\lesssim a(r/l)^\rho$，故
$$
                   B^2 D \lesssim L b[l].
$$
逐行相乘除去分母，得所标磁矩至多 $C L b[l]^m$。有界 $l$ 时抽出 $2x$ 及两枚近伙伴，剩余磁矩至多一，用 $b[l]\gtrsim1$ 即可。分格底层有 $\nu_{uv}(1)\lesssim L$，这里读热力学极限。因此[原分格递推](../drift/visits.md#从格胞返回磁矩)的每项均带 $L$，公比仍由 $m(3-\rho)>3$ 选择，得 (3)。

## 回到一端真二荷和双端磁窗

按同一[两尺度反向交换 (4)](../endpoint/fusion.md#一个保留四点代价的两尺度估计)，有
$$
     c a B^2\le C r^{-3}\limsup_{\rm vol}\int T\,d\nu_{uv}
                        + C b\operatorname{av}_{y\in D_v} H_{yu}(x).
$$
式中单远单近的三点费用 $H_{xv}(y)\lesssim A b$ 由[任意近尺度界 (3)](../../non-gaussianity/twoplane/regular.md)给出，$K(x-y)\asymp B^2$，其余只用两个纪录的普通二点比较。对 $u,v$ 平均，$\nu_{uv}$ 的平均质量和末项三点的平均均至多 $C I$。这是因为 $u,v$ 以及 $u,y$ 两对的联合概率质量均被 $C h\otimes h$ 逐项控制。用 (3) 与 Hölder 得
$$
         a B^2\lesssim b\big[ I^{1-1/m} L^{1/m}+I\big].
$$
左边恰为 $b L$，故 $I\gtrsim L$。关于 $x_1=2R$ 作反射 Cauchy，$I^2\le C B^2 M$，即得 $M\gtrsim B^2/d_r^2$。有界 $r$ 在 $I$ 中保留 $u=v=0$ 即足够。最后 $P\asymp A$，由[首参数的一阶矩](split.md#首参数和首根留数)
$$
             \Lambda^2\le P^2-M/2\le \Lambda P ,
$$
得到 $M/(4P^2)\le 1-\Lambda/P\le M/(2P^2)$。这完成 (1)。

## 一个固定倍率序列决定真二荷指数

假设全格距收敛。由[全尺度近纪录与严格上幂](history.md)知 (1) 对全部二进半径成立，且 $c r/R\le d_R/d_r\le C(r/R)^\epsilon$。令 $e_j=-\log_2 d_{2^j}$。固定支于 $Q_3$ 且在 $Q_{5/2}$ 有严格正下界的非负光滑概率密度，按 $r=2^j$ 在格上取样并归一为 $h$，$R=2^{j+m}$，$m\ge2$。固定 $m$ 送 $j\to\infty$，由磁矩收敛，$M/P^2$ 有极限 $p_m$，且由 (1) 下界严格正。写 $s_m=-\tfrac12\log_2 p_m$。于是有同一个 $C$ 使
$$
           \limsup_{j\to\infty}
                   |e_{j+m}-e_j-s_m|\le C\qquad(m\ge2).             \tag{4}
$$
这里也可仅用 $1-\Lambda/P$ 的固定倍率极限代替 $p_m$。因增量可以相加，故 $|s_{m+n}-s_m-s_n|\le 3C$ 对 $m,n\ge2$ 成立。令 $s_1=0$，利用 $e$ 的相邻增量有界，可放宽常数为 $C'$ 使该缺陷界对一切正整数成立。对 $s_m+C'$ 与 $s_m-C'$ 分别用次可加和超可加引理，就有
$$
    \alpha=\lim_{m\to\infty}s_m/m,\qquad |s_m-\alpha m|\le C',
                        \qquad \epsilon\le\alpha\le1 .               \tag{5}
$$
特别 $p_m\asymp 2^{-2\alpha m}$，且 (4) 给出任一固定倍率极限的共同常数比较。一般实倍率可夹在相邻二进倍率之间，用 $a,b$ 的固定倍率比较。连续场反射窗半径不恰为二进数时，(1) 的上界可放大半径一倍，下界在窗中取半径至多小一个固定倍数的二进子窗即可。这里用同号四点逐项非负，反射中心保持不动。固定的其它正光滑形状可在窗中取一座有正下界的小盒，平移中心后反射间距只差固定倍率。

为证 (2)，给定 $\zeta>0$，先选长度 $m$ 使 $(C+C'+1)/m<\zeta$，再取 $j_0(m)$ 使 (4) 中该长度的误差至多 $C+1$ 于全部 $j\ge j_0(m)$。把任意长区间切成这些整段和首尾共至多 $j_0(m)+2m$ 个余项，则
$$
       |e_k-e_i-\alpha(k-i)|\le \zeta(k-i)+C_\zeta
                                     \qquad(0\le i\le k).
$$
用固定倍率比较填入整数半径，再由 $a_R=R^{-2\Delta+o(1)}$ 和[二荷方向比较](../../large-charge/pointmirror.md#反射和链)得 (2)。该论证允许 $e_j-\alpha j$ 有无界的次线性漂移。它未声称 (4) 中起点阈值对 $m$ 一致。

## 二荷维数的上界及取等代价

记 $D_2=2\Delta+\alpha$。由[普通单臂的一访平方和发散 (1)](../../embedding/association/arm-square.md)，
$$
       \sum_x A(x)^2=\infty,\qquad
       A(x)=\lim_{|p|\to\infty} C(2x-0-p)/G_{0p}.
$$
所有半径都是二荷近纪录，故 $A(x)\asymp b_{|x|}$。由 (2) 立即有 $D_2\le3/2$，即 $0<\alpha\le3/2-2\Delta<1/2$，末步用[磁维数严格下界](../../large-charge/magneticpower.md)。

若 $D_2=3/2$，则 $Y_R=\sum_{x\in Q_R}C(2x-2\cdot0)=R^{o(1)}$。令 $k_j(R)=C(j\cdot0-jRe_1)$。根据[三荷边界幂 (1)](../../embedding/association/third-boundary.md)，必有
$$
  \limsup_{R\to\infty}\frac{\log[k_3(R)k_1(R)/k_2(R)^2]}{\log R}=0,
  \qquad
  \liminf_{R\to\infty}\frac{-\log k_3(R)}{2\log R}=3-\Delta .
$$
另有不以取等为前提的发散式
$$
            \sum_{j\ge1}2^{3j}\sqrt{k_3(2^j)k_1(2^j)}=\infty .
$$
事实上 $P_R=R^3 g_R b_R$，$g_R=k_1(R)$，由 (2) 与二点正规变化有
$P_R/P_r=(R/r)^{3-2\Delta-D_2+o(1)}$ 对 $R/r\to\infty$ 一致。因 $2\Delta<D_2\le3/2$，指数为正。故 $P$ 的二进前缀和至多为末项的常数倍，代入[三荷级数 (2)](../../embedding/association/third-series.md)即可。这里尚未排除 $D_2=3/2$。
