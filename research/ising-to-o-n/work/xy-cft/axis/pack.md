# 两条同图桥在许多分离点近接的代价

**研究推导，待复核。** 取[两桥的近接](../drift/near.md)的三维最近邻自由 XY、$\beta_\chi$ 和记号，$|\,\cdot\,|$ 用最大范数。$D_1,D_2$ 为两条桥 $A,B$ 的顶点访问集。取
$$
   I_v(h)=D_1\cap(D_2+v+Q_h),\qquad J(v)=|I_v(0)|,\qquad
   Y_s=\sum_{Q_s}K.
$$
记 $\operatorname{pack}_r E$ 为 $E$ 内两两距离至少 $r$ 的点数最大值。存在 $\alpha>0$ 与 $C<\infty$，对整数 $\ell\ge1,\ m=2\ell+1,\ h\ge0,\ r\ge 8(h+2),\ L\ge r$，
$$
 \boxed{\quad Q\{\operatorname{pack}_r(I_0(h)\cap Q_L)\ge m^2\}
     \le [C(1+h)^{10}]^m r^{-\alpha\ell}
                   Y_R Y_{4L}^{m-1} .\quad}                              \tag{1}
$$
这里 $Q$ 是**同图指定配对**的未归一测度。$f$ 可统一换成以 $R$ 为尺度的任意固定倍大窗，常数依倍率。

若 $Y_R=R^{o(1)}$，给定 $0<\delta<1,\ M,B>0$，取 $0<\alpha\le1$，$\zeta=\alpha\delta/100$。存在只依赖这几个常数的整数 $n$，使在**独立**两桥乘积测度 $P$ 下，除 $O(R^{-M})$ 的质量外同时有
$$
  \boxed{\quad
     |v|\le R,\quad J(v)\le B\log R
      \ \Longrightarrow\
      \operatorname{pack}_{\lceil R^\delta\rceil}
           I_v(\lfloor R^\zeta\rfloor)\le n .
       \quad}                                                         \tag{2}
$$
特别在差集外的任一此类平移 $v$，附近 $R^\zeta$ 内**全部**平移产生的交点，合起来能用 $n$ 个半径 $\lceil R^\delta\rceil$ 的盒覆盖。

## 一对相邻间隔共付一次四荷损失

对非负窗表 $U=(u_1,\ldots,u_p)$，记
$A_x(U)=\langle z_x^p\prod_{j=1}^p \bar Z_{u_j}\rangle$。记点窗为该点。对非空表 $U,V$ 各任取 $u\in U,\ v\in V$，有
$$
      \frac{A_x(U,V)}{A_x(U)A_x(V)}
                  \le \frac{A_x(u,v)}{A_x(u)A_x(v)} .
$$
确实左端添一枚标签到任一组时只降，用[钉点同号源 (2)](../../non-gaussianity/reconnect/pin.md#钉点后的同号源)即得。于是由[相对幂降 (1)](../drift/cone.md)，
$$
 \frac{C(4x-2a-2c)}{K(x-a)K(x-c)}
     \le \frac{C(2x-a-c)}{G(x-a)G(x-c)}
     \le C(1+\min\{|x-a|,|x-c|\})^{-\alpha}.                       \tag{3}
$$
该式容许 $a=c$。也有
$A_x(a,a,f,f)\le K(x-a)A_x(f,f)A_x(a,f)/[G(x-a)A_x(f)]$。

## 依次断开指定步列

从 $m^2$ 枚分离点中每点选一对到访，首条桥在 $x$，次条在 $y\in x+Q_h$。两边的位置在各自桥上都互异。按首条的次序排列，次条的次序中有长 $m$ 的单调子列。必要时反向第二条桥，由[步列权 (3)](../../large-charge/twotrail.md#一条和两条开迹的权)知权不变。故只需计两边同序的 $m$ 枚标记 $(x_i,y_i)$，乘二。

每个奇数 $i$，在两条桥各删第 $i$ 枚标记之后紧邻的一步，仅在 $i=m$ 改删之前紧邻的一步。所删步都存在且互异。留下左右两对外段，中间有 $\ell$ 对内段，允许外段零长。固定标记位置和所删步的方向，所选分解由全部段和各内段中的偶数标记位置次序唯一确定。删步的权只需另付 $(\beta_\chi/2)^{2(\ell+1)}$，因为其任一端的那次接合仍计在相邻保留段中。

具体地，固定一批步列，用 $W_J$ 表示共用一份真空的指定步列权。把各段任分两组 $\mathcal A,\mathcal B$，相应接合数为 $u_x,v_x$。按第一组的接合数抽[剩余平方半径](../../large-charge/twotrail.md#一条和两条开迹的权) $t$，令 $J(t)_{xy}=J_{xy}\sqrt{t_xt_y}$。则 $W_J(\mathcal A,\mathcal B)$ 等于
$$
    \int W_J(\mathcal A;dt)
        \bigg(\prod_{\mathcal B\text{ 的所有外端 }b}\sqrt{t_b}\bigg)
                         W_{J(t)}(\mathcal B).
$$
这里 $W_J(\mathcal A;dt)$ 为保留 $t$ 的权。在一点按 $u$ 与 $v$ 抽两份独立半径变量 $t,s$，带权 $t^v/(u!v!)$ 的 $ts$ 具有接合数 $u+v$ 的律除以 $(u+v)!$，取各阶矩可见。因此该式在各段有共同访问点时也成立。对每一对段作一组，可由末向前求和。只要每组在任意已削弱图上有统一的求和上界，即可取这些上界的乘积。

两对外段各用全配对相关上界，内段对用[指定配对两处标记 (3)](../drift/near.md#近接的两处切口)，再以 Ginibre 恢复全格。两外段对分别得 $A_{x_1,y_1}(f,f)$ 与 $A_{x_m,y_m}(f,f)$，这里 $A_{x,y}(f,f)=\langle z_x z_y\bar Z_f^2\rangle$。第 $j$ 对内段从 $a,b$ 至 $c,d$，两段分别标 $x=x_{2j}$ 与 $y=y_{2j}$，上界为
$$
                   C\, C(2x+2y-a-b-c-d),                            \tag{4}
$$
其中 $a,b$ 各距 $x_{2j-1},y_{2j-1}$ 至多一步，$c,d$ 对右方奇数标记同理。以上论证可先在有限自由盒对各组求和，直接用全格值作统一上界，依步列紧性取限。

## 合并近点并求和

用[双份荷表乘积界](../../infrared/charged.md#证明)
$C(P)^2 C(S)^2\le C(P+S)C(P-S)$。
在 (4) 中依次用 $S=2x-2y,\ a-b,\ c-d$，得到八个
$C(4X-2U-2V)$ 的几何平均乘
$$
           [K(x-y)G(a-b)G(c-d)]^{-1}
                      \lesssim (1+h)^{12}.
$$
这里 $(X,U,V)\in\{x,y\}\times\{a,b\}\times\{c,d\}$，所用下界为 $K\ge G^4$ 和 $G(v)\gtrsim(1+|v|)^{-2}$，见[近接估计](../drift/near.md)。两腿长度都至少 $r/2$，故可用 (3)。外段对同法并对端权用 Cauchy，得到
$$
        A_{x,y}(f,f)\le G(x-y)^{-1}
               \sqrt{P_2(x;f)P_2(y;f)},\qquad P_2(x;f)=A_x(f,f).
$$

固定各 $y_i-x_i$ 和所删步方向后，对 $x_1,\ldots,x_m$ 求和。用 Hölder 先将所有几何平均各自分开。每一项除去前因子后只剩
$$
   \sum_{x_1,\ldots,x_m\in Q_L}
         P_2(x_1+w;f)\prod_{i<m}K(x_i-x_{i+1}+w_i)\ P_2(x_m+w';f)
        \ \lesssim\ Y_R Y_{4L}^{m-1},
$$
其中每个位移固定且至多 $2h+2$，各 $K$ 核的行、列和至多 $Y_{4L}$，而 $\sum_xP_2(x;f)^2\lesssim Y_R$ 由[真四荷的全格和](../drift/near.md#真四荷的全格和)中二荷估计及位置单调性。选择位移与方向至多损失 $C^m(1+h)^{3m}$，连同并点的 $12\ell+4$ 次幂仍至多 $10m$ 次。每对内段由 (3) 付出 $Cr^{-\alpha}$，得到 (1)。

## 同时平移

在 $P$ 下两桥有一条离开 $Q_{L/2}$ 的质量 $\lesssim R^2/L$，$L\ge 8R$。确实[避面镜差](../drift/image.md)给出每个面的触面质量为镜像二点，对每组端点至多 $C/L$，再用 $\|f\|_1^2\lesssim R^2$。取 $L=\lceil R^{M+5}\rceil$。逐个 $|v|\le R$ 把第二条步列平移 $v$，以 $2R$ 大窗支配两桥的端权。
在 $J(v)\le B\log R$ 上，用[固定访问集的比较 (3)](../drift/multiplicity.md#对两个访问集直接比较)换到同图，至多损失 $R^{CB}$。于是 (2) 的例外质量取 $n=m^2$，总计至多
$$
   O(R^{-M-3}) + C_m
          R^{3+CB+10m\zeta-\alpha\delta\ell+o(1)} .
$$
取 $\ell$ 充分大即得 (2)。此处未控制 $J(v)>B\log R$ 时各簇的数目，也未从平移间的持续相交推出交点个数的正幂增长。
