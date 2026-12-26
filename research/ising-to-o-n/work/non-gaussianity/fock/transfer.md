# 旋转流中以两根的相对位置分配位移

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，固定整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限。使用[无根圈判据](../duplicate/root.md)及[三点估计](../duplicate/three.md)。本页给出下一个条件门槛，不用 W。它需要对真实角圈上的初图磁核控制二范数，尚未在新增的全部范围证明这一输入。

## 判据

取 $z=s^1+\mathrm i s^2$，$G(i,j)=\langle z_i\bar z_j\rangle$，记 $g_r=G(0,re_1)$，$Q_r$ 是最大范数的格盒。沿用[同号末表根](root.md)的
$$
 \begin{gathered}
   a_r=r^{-3}\sum_{j\in Q_r}G(0,j),\qquad
   b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle,\qquad
   B_r=\max_{1\le l\le r}(l/r)^3 b_l,\qquad\theta_r=B_r/a_r,\\
   p=\limsup_r\log_r(r^3b_r),\qquad \nu=\limsup_r(-\log_r a_r).
 \end{gathered}
$$
按[盒和的取法](../duplicate/lower.md#不要求二荷纪录的尺度)，取 $R\to\infty$ 使 $g_R\asymp a_R=R^{-\nu+o(1)}$。在初始平面表 $q=|z|^2$ 上读至少一步的[未归一无根角圈](../splice/loop.md#以接触列抹去两个根) $P$，去重真迹 $V$，末表 $b=q-T(P)$。用 $G_q,G_b$ 表含实际半径的角二点。下文 $\int$ 含初始 $q$ 的原概率与该圈积分，所有质量上界取体积上极限。若对任给固定 $\epsilon,M>0,L\ge1$，圈触及 $Q_{R/8}$ 且留在 $Q_{R^L}$ 时，除 $O(R^{-M})$ 的联合质量外有
$$
        \|\mathcal A\|_{\rm op}\le R^\epsilon,\qquad
                     \mathcal A=G_q|_{V\times V},
                                                                    \tag{1}
$$
则
$$
                        \boxed{\quad p\ge13/11.\quad}                \tag{2}
$$

反设 $p<13/11$，固定
$$
         \lambda=20/11,\qquad d=(\lambda-\nu)_+,\qquad
              \mu=(25\lambda-30)/12=85/66,\qquad A=\sqrt{a_R}.
$$
由[磁指数与二荷上界](root.md#同号比较补第一档)有 $a_t\lesssim t^{-\mu}$，$B_t\lesssim t^{-\lambda}$，$\theta_t\lesssim_*t^{-d}$，且 $\mu<\nu\le2$。$\lesssim_*$ 允许任给小幂 $R^\epsilon$，各处标记限于固定多项式范围。

取 $w$ 为 $Re_1/2+Q_{R/32}$ 上的均匀概率除以 $A$。记
$$
 \begin{gathered}
   L_i=G_q(i,w),\quad
   C_k=w_k+\sum_{u\sim k}G_b(u,w),\quad U=\sum_{k\in V} C_k^2,\quad
       K_{ij}=\mathbb E[s_i^3 s_j^3\mid q],\\
       \rho(t)=1\wedge (t/R),\qquad
        \int_D=\int_{\{D\le1\vee\operatorname{diam}V<2D\}} .
 \end{gathered}
$$
$D$ 及下文的距离档 $r,t,l$ 都按二进取。积分限于 (1) 的触盒留盒圈，$L$ 取充分大固定值。由[首次接触及旋转流](../duplicate/root.md#从整圈的首次接触到旋转流)与[截断](root.md#允许迹上的损失)，只须证明每档
$$
      E_r:=\rho(r)^2\int
       \sum_{\substack{i,j\in V,\ i\in Q_{R/8}\\r\le|i-j|<2r}}
                             K_{ij}L_i L_j
                       \lesssim R^{-c}                             \tag{3}
$$
有统一的 $c>0$。确实投影流有固定正底，有界距及远尾已用 $\nu+\lambda>3$ 和 $\lambda>9/5$ 消去，真圈上两枚根的时间各可用一。所余档数至多对数。下文一概略去任给负幂的留盒例外，因位置数、全部窗总权及删一步后的总圈质量均只有多项式。

$N=3$ 时要在取圈以前按[可见 Ising 核](../duplicate/three.md#三分量的确定性可见核)用 $C a_r$ 代替 (3) 中的 $K_{ij}$。以下先记录该情形的处理和通用的直径估计。

## 直径和小距离

若 $\nu<35/22$，则[末表根 (1)](root.md#结论)的 $\chi>0$，在 $N\ge4$ 时已有矛盾。$N=3$ 时也一样，因[真迹点数](../duplicate/three.md#三分量的确定性可见核)在各 $r$ 盒内至多 $C_*r^{3-\lambda}$，故换过的可见核每档行和至多 $C_* r^{3-\lambda-\mu}$，$\lambda+\mu>3$。该点数论证只用每个分离真标记的两条外接腿和 $B_r\lesssim r^{-\lambda}$。

所以取 $\nu\ge35/22>3/2$。有
$$
   \rho(D)^2\int_D U\lesssim_*
    \begin{cases}
       R^{1-2\nu/3}D^{4-2\lambda-4d/3}, & D\le R,\\
       R^{1-\nu/3}D^{4-7\lambda/3-d}, &D\ge R .
    \end{cases}                                                     \tag{4}
$$
这是[三点估计 (2)](../duplicate/three.md#末表根和二进距离档)中直接对末表真根的计算。列明本页稍改 $\lambda$ 后的条件。内档用[两枚真标记](../duplicate/root.md#两枚真标记)，近标签按 $\lambda+2d<3$ 求和，外档把远根的 $a_l^{4/3}\theta_l^{7/3}$ 放成 $C_*l^{-4\lambda/3-d}$，按 $3-4\lambda/3-d>0$ 合并根档，均适用。外档 $D$ 的总幂严格负。

在三分量，$L\le C\mathcal A C_\bullet$，故按 (1) 及上述行和，只需把 (4) 乘上
$$
  \rho(D)^{-2}\sum_{r\le2D}\rho(r)^2 r^{3-\lambda} a_r
     \lesssim_*
       \begin{cases}
            \min\{D^{3-\lambda-\mu}, R^{3-\nu}D^{-\lambda}\},&D\le R,\\
            R^{1-\nu}D^{2-\lambda},&D\ge R .
       \end{cases}
$$
第一行两种选择用 $a_r\lesssim r^{-\mu}$ 及 $r^3a_r\lesssim R^3a_R$，第二行用 $a_r\lesssim(R/r)a_R$ 于 $r\ge R$。对 $D\ge R$，积的幂为 $R^{2-4\nu/3}D^{6-10\lambda/3-d}$，两处均严格负。对 $D\le R$，积的 $R$ 次幂至多为
$$
     1-2\nu/3+(7-3\lambda-\mu-4d/3)_+
                             \frac{3-\nu}{3-\mu}<0 .
$$
只须看正部为正时。以 $\nu\ge\lambda-d$ 放大首项，并用 $(3-\lambda+d)/(3-\mu)$ 代替分数。所得二次式在 $d\ge0$ 递减，在零处严格负。故 (3) 对三分量成立。

## 至少四个分量时的可见核

以下 $N\ge4$。令 $T_r$ 为 (3) 内同一批点对的 $K_{ij}^2$ 之和，另写
$$
       \bar r=r\wedge R,\qquad v=\lambda-d=\min(\lambda,\nu),\qquad
       y_*=4-2\lambda-4d/3,\qquad
       z_*=4-7\lambda/3+(4-2\lambda-8d/3)_+ .
$$
则
$$
 \begin{aligned}
    \rho(r)^2\int_{\{\operatorname{diam}V\ge r\}} U
             &\lesssim_* R^{1-2v/3}\bar r^{\,y_*},\\
    \rho(r)^2\int T_r U
             &\lesssim_* R^{1-2v/3}\bar r^{\,z_*},\\
              \int T_r&\lesssim_* R^3 r^{3-10\lambda/3-4d/3}.
 \end{aligned}                                                       \tag{5}
$$
首行在 (4) 对 $D\gtrsim r$ 乘 $(\rho(r)/\rho(D))^2$ 后求和即可。第二行用[三处规定边 (5)](../duplicate/three.md#把三个标记求和)。为明确参数范围，固定 $k$ 是 $U$ 的根，$l$ 是它距 $i,j$ 中较近者的距离档，下截一。该处两个界在 $R$ 因子之外为
$$
 \begin{cases}
       \bar r^{4-7\lambda/3}\bar l^{4-2\lambda-8d/3},&l\le r,\\
       \bar r^{5-7\lambda/3-7d/3}\bar l^{3-2\lambda-d/3},&l\ge r.
 \end{cases}
$$
逐处收费仍用 $\lambda+2d<3$，超出 $R$ 时的倍数界只需 $\lambda>5/3$，第二行 $\bar l$ 幂严格负。按档合计得到 (5) 第二行，这里没有使用该文最后合并直径和三点时的 $42/23$ 门槛。末行在两处删步，得到两条真圈边，再对可见核用[正交平面](../duplicate/orthogonal.md#分离位置)。一、二荷按 $2/3,1/3$ 插值，每份各有 $m=1,2$ 条附加边，费用为
$$
        a_r^{2+m}\theta_r^{2+2m}\lesssim_* r^{-(2+m)\lambda-md}.
$$

由 $\|L\|_2^2\lesssim_* U$ 及 Cauchy，(5) 前两行给
$$
              E_r^2\lesssim_* R^{2-4v/3}\bar r^{\,y_*+z_*}.
                                                                    \tag{6}
$$
当 $\bar r=1$ 时 $R$ 次幂严格负。在 $\bar r=R$ 时，若 $z_*$ 的正部为零，次数为 $10-17\lambda/3<0$；否则为 $2/33-8d/3$。故只需考虑
$$
                 0\le d\le1/44,\qquad
               79/44\le v\le20/11 .
$$
这时 $y_*+z_*=16/33-4d$，在 $\bar r=R^{87/100}$ 时 (6) 的幂至多 $(-14+16\cdot87/100)/33<0$。以下只处理 $r\ge R^{87/100}$。特别
$$
                \rho(r)^2\int T_r U
                   \lesssim_* R^{-1/11-2d}.                        \tag{7}
$$

## 位移给两项

取 $H=\bar r$。使用[游程的总位移 (1)–(2)](jump.md#总位移)，其中
$$
  \mathcal M_{xy}=\mathbf1_{\{x\sim y\}}+
              \sum_{u\sim x,\ v'\sim y}G_b(u,v').
$$
令
$$
 \begin{aligned}
   J_H&=\sum_{\substack{k,l\in V,\ k\in Q_{R/4}\\ |k-l|\ge H/32}}
                                           C_k^2 C_l^2,\\
   S_t&=\sum_{\substack{x,y\in V,\ x\in Q_{R/4}\\t\le |x-y|<2t}}
                                           \mathcal M_{xy}^2.
 \end{aligned}
$$
逐圈有
$$
       \sum_{\substack{i,j\in V,\ i\in Q_{R/8}\\r\le|i-j|<2r}}
                   K_{ij}L_i L_j
        \lesssim_* \sqrt{T_r}
             \left(\sqrt{J_H}
               + U\sum_t \min(1,t/H)\sqrt{S_t}\right).              \tag{8}
$$
具体地在两份首次接触中，若 $|i-k|\ge H/32$，从 $i$ 开始沿角桥累计 $\min(1,|x-y|/H)$，只计至接触列初次距 $i$ 至少 $H/32$，所计游程的起点 $x$ 必在 $Q_{R/4}$。由 (1) 与所引交换子，按 $\mathcal M$ 的分档 Hilbert–Schmidt 范数估计即可。其余 $k$ 当然在 $Q_{R/4}$。若又 $|k-l|<H/32$，则 $|j-l|\ge H/32$，从 $l$ 开始同样处理，所计 $x$ 仍在该盒。最后剩余部分直接用 $J_H$ 和 (1)。这证明 (8)，也解释了为何大于 $R$ 的距离档只要控制一座固定倍率的 $R$ 盒附近的末表核。

## 末表的共同角荷

说明后两节共用的计算规则。给定 $q,P$，记 $\widehat{\cdot}_b$ 为末表含半径的角图均值，$m=1,2$。对点端 $a$，令 $c$ 为窗 $w$ 或另一点端，有
$$
     G_b(a,c)^{m^2}
       \le \widehat{z_a^m\bar z_c^m}_b\,
                               \max(1,G_q(w,w)).
$$
点端时直接用[双角 Gram](../slow/angle.md#有限图)，窗端 $c=w$ 时用 $|z_a|^2\le1$ 及角图单调性。最后的因子可按任给小幂付费，由条件 Jensen、真实窗的一致高矩及删一步后的多项式界。对两份角表用
$$
   \widehat{U_1}_b\,\widehat{U_2}_b
     \le \left(\widehat{U_1U_2}_b
                      \widehat{U_1\overline U_2}_b\right)^{1/2},
      \qquad U_j=z_{a_j}^m\bar z_{c_j}^m .
$$
先固定窗标签，由双角和差得到，再作 Cauchy 求和。两张输出均与真圈共表，在圈和振幅积分中用 Cauchy 分开，按[两枚真标记](../duplicate/root.md#两枚真标记)和[指定搭档移步](../returnpath/offset.md)转成物理估计。这里每个须在圈上访问的点删一次出步，一枚作根；三点时两种循环次序都是三角形。用[逐边逐处](../returnpath/pair.md#结论)保留真圈各边及多腿费用。若两处重合，仅在该处删一步，短边费用取常数，原来两中心都按分离半径一处理，允许两处之间自接。

最后将 $m=1,2$ 两项按 $2/3,1/3$ 取几何平均，得到所需的两平方，费用指数内 $m$ 的平均值为 $4/3$。几种邻点选择只差固定因子，始终先固定选择。

在两节中，设 $s$ 是一处真标记距其它真标记的最近距离。无近窗标签时此处若有 $2+m$ 枚外腿，收 $\theta_s^{1+m}$。若 $s\gtrsim R$，可在求窗标签后收 $R^{-(1+m)d}$；若 $s\gg R$ 且该点远离磁窗至少 $c s$，仍可用 $\theta_s^{1+m}$。去窗边按 $C_* A$，起点距磁窗 $l\gg R$ 时再乘 $R/l$。两窗标签间的边付 $C_*$，均由[两尺度比较](../returnpath/pair.md#两个尺度的比较)及磁盒和。这里用 $\sum_u w_u a_{1\vee |x-u|}\lesssim_* A$，在 $R$ 以内每个距离档用 $h^3a_h\lesssim R^3a_R$，更远用滑动比较。

具体说明标签靠近。最近标签距真标记 $h$ 时，$h$ 下截一，本档窗总权至多 $C(h/R)^3/A$。先取 $s\gtrsim R$，把分离上限取小倍数的 $R$。若这条边接到该标记，按
$$
                a_h\theta_h^{1+m}\lesssim_* h^{-\lambda-md}
$$
求和，因 $\lambda+md<3$ 付 $C_*R^{-\lambda-md}/A$。在 $\nu\le\lambda$ 时正是所需的 $C_* A R^{-(1+m)d}$，其余情形用 $\theta_h\lesssim1$ 及盒和即可。若它接到另一条真腿，此边可用 $C a_R$ 并仍留几何上的 $R/l$ 增益。若接另一枚窗标签，先求和搭档，付 $C_* A$。两者都只须在此档的窗权外另付 $h^{-(1+m)d}$，可和。各段只有远离原点的标记能遇窗，下文若有两个近窗真标记，窗腿只接真腿，两个近区取互离，依次按不同的最近标签处理。

## 两根分离

有
$$
                 \int J_H\lesssim_*
                      R^3 A^{4/3}H^{3-8\lambda/3-2d}.             \tag{9}
$$
先固定 $s\asymp |k-l|$ 小于 $R/64$。两处都离窗 $\asymp R$。真圈两条边付 $a_s^2$。两根的标签同号时去窗的 $2m$ 根全外接，付 $A^{2m}$。异号时可以有直接 $k,l$ 配对及窗内配对，付 $a_s^m$ 已足够，因为 $A^2\lesssim a_s$。两张表中两处各有 $2+m$ 枚外接腿。按上述规则取几何平均，固定二根的费用至多
$$
       C_* A^{4/3}a_s^{8/3}\theta_s^{14/3}
                    \lesssim_* A^{4/3}s^{-8\lambda/3-2d}.
$$
计 $O(R^3 s^3)$ 个位置，按 $s\gtrsim H$ 求和得到 (9) 的此部分。

$s\ge R/64$ 时每张输出的末表外接腿至多付 $C_* A^{2m}(R/s)^m$。若在两根间直接配对，相应两条去窗边改成一条根边和一条窗内边，$a_s\lesssim (R/s)a_R$ 仍可用。此时 $l$ 点可以落入窗内，按上节给两根各收 $R^{-(1+m)d}$，真圈两条边也用 $a_s\lesssim (R/s)a_R$。乘位置数后 $s$ 的幂为 $3-2-4/3<0$，在 $s=R$ 的总费用至多
$$
         C_* R^6 A^{4/3}a_R^{8/3}R^{-14d/3},
$$
已满足 (9)。显式的 $w_l^2$ 只在 $s\asymp R$ 发生，$w_k=0$。用 $C_k^2\lesssim_*1$ 于好集及 $w_l^2\lesssim_* R^{-4}$，两真圈边给 $B_s^2$，本项至多为 $C_*R^{2-2\lambda}$，也服从 (9)。

故 (8) 的首项在 (3) 中由 (5) 末行与 (9) 至多付
$$
             C_* R^{1-v/3} H^{5-3\lambda-5d/3} .
$$
这里 $H\ge R^{87/100}$，故 $R$ 的幂至多 $13/33-(87/100)(5/11)<0$。

## 近根要付一次位移

令 $u=t\wedge R$，将证
$$
          \rho(t)^2\int S_t U
            \lesssim_* R^{1-2v/3}
                    \big(u^{5-7\lambda/3}a_u^{1/3}
                                  +u^{8-13\lambda/3}\big).         \tag{10}
$$

固定 $x,y,k$，其中 $x,y$ 属于 $S_t$，$k$ 属于 $U$。令 $l$ 为 $k$ 到 $x,y$ 中较近者的距离档，下截一。位置数至多 $C R^3t^3 l^3$。先按三点互异、不含 $w_k^2$、不含最近邻显项处理。在末表读 $m$ 条 $x$ 到 $y$ 的腿和 $m$ 条 $k$ 到窗的腿。两份输出中各处都有 $2+m$ 根外腿。写
$$
            W_z=\min\{1,R/(1\vee|z-Re_1/2|)\}.
$$
除了各处的分离费及真圈的三条边，余下两张输出的几何平均至多付
$$
 \boxed{\quad
     C_* A^m
       \left[\max(a_t W_k,a_{|x-k|} W_y)
                         \max(a_t W_k,a_{|y-k|} W_x)\right]^{m/2}.
       \quad}                                                       \tag{11}
$$
确实一支可将 $k$ 接 $x$、$y$ 改去窗，另一支只能将 $k$ 接 $y$、$x$ 改去窗。每支每一对腿或保持原搭档，或作该支所允许的交换。这里不能把两支同时按较短的一对改接。

### 三点在窗尺度内

先取 $t,l\le R$。若 $l\le t$，(11) 至多付 $C_*A^m(a_t a_l)^{m/2}$，真圈有两条 $t$ 边、一条 $l$ 边。用孤立点的 $\theta_t^{1+m}$，两处近点的 $\theta_l^{2+2m}$，得
$$
         C_* A^m a_t^{2+m/2}a_l^{1+m/2}
                          \theta_t^{1+m}\theta_l^{2+2m}
         \lesssim_* A^m t^{-(1+m)\lambda}a_t^{1-m/2}
                                           l^{-(1+m/2)\lambda}.
                                                                    \tag{12}
$$
若 $l\ge t$，(11) 至多付 $C_*A^m a_t^m$，真圈有两条 $l$ 边、一条 $t$ 边。合计至多
$$
         C_* A^m a_l^2 a_t^{1+m}\theta_l^{1+m}\theta_t^{2+2m}
                   \lesssim_* A^m l^{-2\lambda} t^{-(1+m)\lambda}.
                                                                    \tag{13}
$$

说明 (12)–(13) 中真正需要的分离费。距窗为小倍数的 $R$ 的标记只能是 $y$ 或 $k$，因为 $x\in Q_{R/4}$。若其最近分离也是 $R$ 量级，使用前述 $R^{-(1+m)d}$ 即可，$a_R R^{-d}\lesssim_*R^{-\lambda}$。若最近分离远小于 $R$，必为 $t\asymp R$ 且 $y,k$ 互近，只在 (12) 出现。此时两点各至多需要一个 $a_l$ 配一份 $\theta_l$，因为 $1+m/2\le2$。若有窗标签在此点的 $l/32$ 内，最近标签的边至多按 $a_h$ 支付，另一端若在不同的真点则用 $a_l\lesssim a_h$。按前述近窗计算，保留 $A$ 的费用后多付至多
$$
        C_* \frac{l^{3-\lambda-md}}{R^3 a_R}
                        \lesssim_* l^{-\lambda}/a_l
$$
因 $l^3a_l\le R^3a_R$。这足以保住所需的一份比较，同时总可以改按常数一计。窗腿在本节不能互配，两个近区取互离即可。

插值后 (12) 乘位置费，$l$ 的幂为 $3-5\lambda/3<0$，按 $l=1$ 计；(13) 乘位置费，$l$ 的幂为 $3-2\lambda<0$，按 $l=t$ 计。乘 $(t/R)^2$ 正是 (10) 两项。

### 超过窗尺度

取固定倍率的交界不影响估计。以下仍将 $W$ 的增益算在 (11) 内。

* $l\ge R\ge t$。若 $l\gg R$，则 $W_k\lesssim R/l$，且 $a_l\lesssim (R/l)a_t$。故 (11) 相对 (13) 在 $l=R$ 的费用多付 $(R/l)^m$。两条真圈长边再付 $(R/l)^2$，$k$ 收 $R^{-(1+m)d}$ 已足够。插值后 $2+4/3>3$，可以合至 $l=R$。
* $t\ge R\ge l$。若 $t\gg R$ 且 $k$ 近 $x$，则 $W_y\lesssim R/t$；若 $k$ 近 $y$，则 $W_y,W_k\lesssim R/t$。两种情形都用 $a_t\lesssim(R/t)a_R$，与 (12) 在 $t=R$ 比，(11) 多给 $(R/t)^m$，真圈多给 $(R/t)^2$。近点一对或在远区，或有一点是 $x$，若磁窗靠近另一点必有 $l\asymp R$。故原费用仍可用，位置也已足够。
* $l\ge t\ge R$。若 $t\gg R$，则 $y$ 远离窗，$k$ 也远离窗，分别可收 $\theta_t^{1+m},\theta_l^{1+m}$。不必在 $x$ 收费。(13) 的末式仍成立，$l$ 的幂合到 $l=t$ 后，两档合计的幂为 $6-13\lambda/3<0$。若 $t\asymp R$，可并入第一种情形。
* $t\ge l\ge R$。若 $l\gg R$，两点 $y,k$ 均远离窗，均可收 $\theta_l^{1+m}$，即使 $y$ 原可取 $\theta_t$ 也可直接选 $l$ 为分离半径。因 $a_t\lesssim(l/t)a_l$，(11) 至多为 $C_* A^m a_l^m(l/t)^m$。确实 $k$ 近 $x$ 时 $W_y\lesssim R/t$，$k$ 近 $y$ 且 $l\ll t$ 时 $W_k\lesssim R/t$，$l\asymp t$ 时无须此增益。真圈再付两条 $a_t$ 和一条 $a_l$。因 $2+2m\ge3+m$，合计至多
  $$
             C_* A^m l^{-(3+m)\lambda}(l/t)^{2+m}.
  $$
  插值后与位置合计，$t$ 的幂为 $3-2-4/3<0$，合到 $t=l$ 后 $l$ 的幂为 $6-13\lambda/3<0$。$l\asymp R$ 可并入第二种情形。

这给出 (10) 所需的全部外档。

### 显项

$k=x$ 或 $k=y$ 时，真圈只有两条长边，用 $l=1$ 的费用即可，(11) 中距离下截一。最近邻显项只在 $t=1$ 出现，不再有 $x,y$ 的末表腿，仍按 (13) 取 $t=1$，只给 $k$ 一处分离费。若 $l\gg R$，该点远离磁窗，去窗边可照收 $R/l$。

若取 $w_k^2$，则 $k$ 在窗内，$l\lesssim R$，直接按 $x,y$ 的末表边付 $a_t^m$。与没有交换的 (11) 对应。$k$ 上仍有真圈的两枚腿，额外 $m$ 份分离费和 $A^m$ 可由显项承担。确实 $\theta_l\gtrsim l^{-3+\mu}$，由 $B_l\ge l^{-3}b_1$ 及普通衰减而得。故插值后
$$
                 w_k^2\lesssim_* R^{-4}
                       \lesssim A^{4/3}\theta_l^{4/3}.
$$
没有近窗标签需要处理。至此 (10) 得证。

## 收束

对 $u\le R$ 用 $a_u\lesssim_*\min(u^{-\mu},R^{3-v}u^{-3})$。由 (10)，
$$
 \begin{aligned}
      \rho(t)^2\int S_t U
       &\lesssim_* R^{1-2v/3}
            \left[ R^{(5-7\lambda/3-\mu/3)(3-v)/(3-\mu)}
                           + R^{8-13\lambda/3}\right] \\
       &\lesssim_* R^{1/20}.
 \end{aligned}
$$
第一项在两个普通上界相交处最大，因为 $5-7\lambda/3-\mu/3=65/198>0$，$4-7\lambda/3<0$。末行直接代入 $v\ge79/44$ 即得。于是 (8) 的第二项在 (3) 中逐 $t$ 由 Cauchy 及 (7) 至多付
$$
   C_* \frac{\rho(r)}{\rho(t)}\min(1,t/H)
                         R^{(-1/11+1/20)/2}.
$$
前面的比乘积至多一，因 $H=r\wedge R$。故对全部距离档有统一严格余量，得到 (3)。这就证得判据 (2)。
