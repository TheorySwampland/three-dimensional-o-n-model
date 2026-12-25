# 宽二荷纪录上的逐对真桥时间与三半次幂边界

**研究推导，待复核。** 三维零场最近邻铁磁单位球面模型，任意固定有限整数 $N\ge3$。沿用[续稿的周期磁化率端点、态和场单位](../README.md#阈值态与单位)，不识别自发磁化起点。以下不要求四点满足 Wick 式。记
$$
 z_i=s_i^1+\mathrm i s_i^2,\quad g_r=\nu(z_0\bar z_{re_1}),\quad
 b_r^2=\nu(z_0^2\bar z_{re_1}^2),\quad m_r=r^3 b_r,\quad Y_r=r^3 b_r^2 .
$$
只在当前二进半径 $R$ 要求
$$
       b_l\le C_0 (R/l)^\rho b_R\quad(1\le l\le R),
                    \qquad 1<\rho<3.                              \tag{1}
$$
固定 $\sigma=\max(2,\rho)$，置
$$
        B(r)=\max_{1\le l\le r}(l/r)^\sigma b_l,\quad
        b=b_R,\qquad L(r)=1+\log[B(r)/b]\quad(1\le r\le R).
$$
$B$ 不增，$b\le B(r)\le C_0 b(R/r)^\rho$，且 $B(r)\le (s/r)^\sigma B(s)$ 于 $r\le s$。距离用最大范数。

## 结论

取固定非负非零光滑紧支体窗，在格点采样为 $f$，按 $\mathbb E(s_f^1)^2=1$ 归一。取固定盒 $I$，与窗在同一坐标方向留正宽空带。按[普通桥的绝对时间](../../traceaxis/active.md#普通链的绝对时间)取两端同为 $f$ 的单桥概率，记 $t_i$ 为其在 $i$ 的实际时间，$0\le t_i\le1$。先固定 $R$ 取充分大的偶周期图。以下常数可依赖 $N,\rho,C_0$ 及上述几何。存在常数 $C,a<\infty$ 使对 $i,j\in RI$ 有
$$
       \boxed{\quad M_{ij}=\mathbb E\,t_i t_j
                   \le C b B(r)L(r)^a,\qquad
                  r=R\wedge(1\vee|i-j|).\quad}                        \tag{2}
$$
这是对[二访逐点界](../../symmetric/shell.md#结论)在一条同窗桥上的改进。只付对数幂，允许 $\rho\ge3/2$，并保留点对距离处的实际包络。

按[真桥相遇](../meeting/critical.md)的记号，$P$ 为两份独立桥，第二桥时间为 $u_i$，$K_I$ 为 $RI$ 内两条步列共同访问的格点数。取固定充分大的 $A$，以下对尺度的和只取二进数。令
$$
       \mathcal B_R=\sum_{1\le l\le R}Y_l(1+\log(R/l))^A .
$$
则
$$
      \boxed{\qquad
        \mathbb E_P\big(\sum_{i\in RI}t_i u_i\big)^2
           \le \mathbb E_P K_I^2\ \lesssim\ Y_R\mathcal B_R .
        \qquad}                                                      \tag{3}
$$
在任一无穷 (1) 序列上，可取子列和一对固定窗、盒，使 $\mathbb E_P\sum_{i\in RI}t_i u_i\gtrsim Y_R$，从而
$$
             P(K_I\ge c Y_R)\gtrsim Y_R/\mathcal B_R .                \tag{4}
$$
特别，$\rho<3/2$ 时右侧有固定正下界。$\rho=3/2$ 时至少为 $c(1+\log R)^{-A-1}$。若只知 $m_R$ 的上增长指数等于 $3/2$，即使不假设精确边界纪录存在，仍能取一列使概率至少为 $R^{-o(1)}$，见下文。这些下界在边界情形仍可能趋零。

## 任意阶局部时间与正平均

由[普通增长](../../twoplane/regular.md#结论)取指数 $\sigma$，有 $\sum_{|x|\le R}\nu(z_0\bar z_x)\asymp R^3g_R$，$g_l,b_l$ 在 $R$ 的任何固定倍率处与各自的 $R$ 值可比。故 $f$ 的最大权至多 $C/(R^3\sqrt{g_R})$，归一化前的二矩下界可在窗内两座互离小盒上用轴值邻域下界。由[单时间式 (5)](../../traceaxis/active.md#普通链的绝对时间)和[分离多点界 (1)](../../twoplane/envelope.md#分离多点)，$\mathbb E t_i\lesssim b$，因为标记与窗有固定空带，两普通端 $x,y$ 付 $g_{\lfloor d/4\rfloor}$，$d=R\wedge(1\vee|x-y|)$ 可再下截到空带宽度，按窗求和为 $O(1)$。以上都适用于 $I$ 的固定小加宽。

对加宽盒内边长 $l\le R$ 的格胞 $J$，设 $T_J=\sum_{i\in J}t_i$。以下要用
$$
            \|T_J\|_k\le (C k)^C l^3 B(l)\qquad(k\ge2).             \tag{5}
$$
对固定 $R$，可先取热力学上极限。在有限周期图上只需保留后文用的有限多个阶数。给出[带阶数的时间矩 (9)](../alternative.md#控制阶数增长)在这里的细节。

首先，[带阶数的逐腿界 (3)](../alternative.md#任意距离表的常数)可把二荷费用的指数二改成 $\sigma$。在该文 (4) 中仍取初始辅助距离 $h_{i,0}\asymp d_i/(K n^2)$，$n$ 是总中心数，$K$ 足够大。按[首次倍增](../../twoplane/envelope.md#分离多点)把失败时普通二点向内放大的门槛改到 $16^{2\sigma}$ 以上。末个入选距离 $h_i$ 给
$$
 b_{h_i/64}\sqrt{g_{\lfloor d_i/4\rfloor}/g_{h_i}}
        \ \lesssim_K\ n^{2\sigma} B(d_i) .
$$
因每次失败中分母开根的放大足以消去 $h_i^{-\sigma}$ 的增长。小于 $C_* n^2$ 的中心有 $B(d_i)\ge b_1 d_i^{-\sigma}$，拆成两条普通腿也只付 $C n^{2\sigma}$。该文 (5) 中控制背景及随后平方根交换的各步只用入选距离处的固定倍增常数和 $g_{h_i}\ge K n^2 g_{\lfloor d_i/4\rfloor}$，不变。总系数仍为 $(Cn)^{Cn}$。

对 $k$ 个相距至少 $d$ 的标记，按[对称矩阵切口](../../tensor/cut.md#原格点恒等式)，在第一色桥上插入 $D=(s^1)^2-(s^2)^2$。所有标记都在桥上的项给 $\mathbb E\prod_a t_{i_a}$，其余项非负，因各余圈的矩阵迹非负。展开为同一平面的复标签后，以上逐腿界对每个标记支付 $C B(d)$，$d$ 可先下截到空带的一固定比例，损失吸入常数。外端如一访求和。故
$$
                 \mathbb E\prod_a t_{i_a}\le (Ck)^{Ck} B(d)^k .
$$

可取 $l$ 二进，$k$ 为足够大的整数。取二进 $H\asymp (C_* k)^{C_*/(3-\sigma)}$。$l<H$ 时用 $T_J\le l^3,\ B(l)\ge b_1l^{-\sigma}$。否则按时间权有放回抽 $k$ 点（零质量时无需抽）。若相距均至少 $l/H$ 的概率不到一半，则某个边长 $l/H$ 的子胞 $J'$ 至少有 $cT_J/k^2$ 的时间，因为每点的该半径邻域至多遇 $27$ 个子胞。另一个情形中，用分离点的权和乘二上控 $T_J^k$。因而
$$
 \mathbb E T_J^k
  \le 2(Ck)^{Ck} l^{3k}H^{\sigma k}B(l)^k
       +(C k^2)^k\sum_{J'}\mathbb E T_{J'}^k .
$$
除以 $(l^3B(l))^k$，后项递推系数和至多 $(Ck^2)^kH^{3-(3-\sigma)k}\le1/2$，由归纳得 (5)。小阶数用高阶数支配，格胞边长取整或改为至多固定倍数的 $l$ 只需固定个覆盖。

取 $l\asymp r$ 覆盖 $i,j$ 各自的小邻域。由一阶界与 (5) 插值，令整数 $k=\lceil 4+ L(r)\rceil$，
$$
   \sum_{x,y\in J} M_{xy}=\mathbb E T_J^2
      \le (\mathbb E T_J)^{(k-2)/(k-1)}
                     \|T_J\|_k^{k/(k-1)}
      \lesssim r^6 b B(r) L(r)^C .                                  \tag{6}
$$
最后一步用 $[B(r)/b]^{1/(k-1)}\le e$。若 $r$ 与 $R$ 同阶，亦可用整个加宽盒按固定多个格胞覆盖。

## 同平面反射给随阶数的差分

小 $r$ 时 (6) 本身就能用，以下取 $r\ge2$。由[两色相减 (2)](../../symmetric/intersection.md#远反射给逐对增益)，
$$
        M_{xy}=\langle ((s_f^1)^2-(s_f^3)^2)D_xD_y\rangle
                           \qquad (x\ne y).
$$
对 $(x,y)$ 在 $(i,j)$ 的 $c r$ 邻域，取 $c>0$ 充分小，令 $\Delta$ 为六个坐标中任一个的前向差分。存在 $c_1>0$，使对 $1\le m\le c_1 r$ 有
$$
         |\Delta^m M_{xy}|\le C B(r)^2(Cm/r)^m .                    \tag{7}
$$

选择窗与两点之间空带的中面作反射，磁窗一侧的反射范数有界，由单色四阶上界即可。标记侧的反射范数平方是四个 $D$ 的期望，给被移动的点及其镜像各施 $m$ 阶对应差分，镜后方向可为负。四中心间距至少 $c' r$，包括 $r$ 小于空带宽度很多的情形。这里四个标签属于**同一平面**，不必在格盒里平均张量平方。

具体用[分离解析图 (1)](../../../ward/flux/chart.md#结论)对这四个位置、最小距离 $c' r$ 作格点多项式逼近。该文的证明对本模型用坐标及面对角反射、正转移和平移不变性。说明幅度的替换。该证沿有空带的整组平移，每次取一侧端向量的范数平方是在该侧再加一份镜像，全部中心仍互离至少 $c'' r$，最多八个 $D$。把它们展开成同平面正负二荷，[分离多点界](../../twoplane/envelope.md#分离多点)付每个中心 $C B(r)$。两侧开根后相乘即付 $C B(r)^4$。格点外推、消除投影重合及复盘范数估计均共用这一上界，故可取次数 $O(r)$、在半径 $c_2 r$ 的复多盘上模至多 $C B(r)^4$ 的多项式，格点误差至多 $C B(r)^4 e^{-c_3 r}$。这与[混色差分](../../symmetric/chart.md#保持消矩的逐层平均)末段同理，此处直接有每次端向量的多点估计。

在较小盘中对多项式用 Cauchy 估计，再用导数积分表示单位差分。对误差只用系数绝对值和。总计反射范数平方至多
$$
              C B(r)^4\big[(Cm/r)^{2m}+4^m e^{-c_3r}\big].
$$
取 $c_1$ 充分小，第二项可被第一项吸收，因为 $u\log(1/u)\to0$ 当 $u\downarrow0$。开根即得 (7)。这是固定 $R$ 的热力学极限估计，展开中只有有限多个自旋矩，故回到足够大的有限周期图只需放宽常数。

## 把正平均送回逐点

取整数 $m=\lceil C_4 L(r)\rceil$，$C_4$ 固定充分大。若 $r\le C_5 m^2$，则由非负性和 (6) 已得 (2)，只多付 $C m^{12}$。否则取 $\ell=\lfloor\epsilon r\rfloor$，$\epsilon>0$ 固定充分小，再取 $C_5$ 充分大，保证 $\ell\ge 100m^2$ 且 (7) 可用于整个移动范围。

在整数 $0,\ldots,\ell$ 上存在实权 $\omega$，对一切次数小于 $m$ 的多项式 $P$ 有
$$
      \sum_s\omega_s P(s)=P(0),\qquad
                \max_s|\omega_s|\le C m^2/\ell .
$$
确实以格点计数内积取多项式子空间的正交投影核的第零行。由区间上的 Markov 导数不等式，
$\sup_{[0,\ell]}|P'|\le(2m^2/\ell)\sup_{[0,\ell]}|P|$，
故至少 $c\ell/m^2$ 个格点的模不低于连续上确界的一半。每个格点的评价泛函范数至多 $Cm/\sqrt\ell$，两者相乘给核的上界。

对任一坐标，离散 Newton 展开到次数 $m-1$，在 $s$ 处的余项至多 $\binom{s}{m}\sup|\Delta^m M|$。这是逐次求和的公式，$s<m$ 时余项为零。由 (7)，余项至多 $C B(r)^2(C'\epsilon)^m$。依次在六个坐标用 $\omega$ 平均，已取权的坐标只付其绝对和，总误差至多
$$
             C m^{12} B(r)^2(C'\epsilon)^m .
$$
先取 $C'\epsilon<1/2$，再取 $C_4$ 充分大，便至多 $C b B(r)$。主项以最大权乘 (6) 估计，至多 $C m^{12} b B(r)L(r)^C$。这证明 (2)。其中全程只对固定数目的空间坐标消矩，高阶时间界不需要高阶空间图的统一解析常数。

## 距离求和与真桥相遇

给定单桥的步列，任一被访问点的总时间至少为 $1/2$ 的条件概率有统一正下界，即使给定其它点全部时间，见[单点 Beta 比较](../meeting/pressure.md#先给定步列)。依次用于两个访问点得
$\Pr(i,j\text{ 都被访问})\le C M_{ij}$，对角亦然。独立取两份，按点间二进距离分壳，(2) 因此给出
$$
     \mathbb E_P K_I^2\ \lesssim\
         R^3 b^2\sum_{r\le R} r^3 B(r)^2(1+\log(R/r))^{2a}.
$$
由轴向不增及向下取二次幂，
$$
      r^3 B(r)^2\lesssim
             \sum_{l\le r}(l/r)^{2\sigma-3}Y_l .
$$
因 $2\sigma>3$，交换求和得 (3)，可取 $A=2a$。对 $\rho<3/2$ 的纪录，
$Y_l\le C_0^2(l/R)^{3-2\rho}Y_R$，
故 $\mathcal B_R\lesssim Y_R$。在等号处则多付至多 $(1+\log R)^{A+1}$。

还须给 (4) 所需的一访下界。按[同侧四盒构造](../meeting/critical.md#在同一侧放好两端)取两近对，原文 (3) 只用较宽的二荷纪录，可以直接取本页的 $\sigma$。在该文 (4) 前，需要真实时间总和的三阶矩上界。用 (5) 在两座计时盒上取 $k=3,\ l\asymp R$，仍得 $O((R^3 b)^3)$，因为两座外端盒均与各计时盒有坐标间隙。该文的三点下界遂保持不变。在无穷子列上固定同一种三点关系，用一个光滑窗盖住两普通端，双荷盒取为 $I$，得到
$$
    \mathbb E\sum_{i\in RI}t_i\gtrsim R^3 b,\qquad
    \mathbb E_P\sum_{i\in RI}t_i u_i=\sum_{i\in RI}(\mathbb E t_i)^2
                                             \gtrsim Y_R .
$$
将期望限制到时间积之和至少为 $cY_R$ 后用 Cauchy 和 (3) 得 (4)。

另有直接的同图推论。采用[同图配分差](../meeting/pressure.md)中的 $Q,W,d,K$，$K$ 计全图，$d$ 为此窗单色的四阶亏损。置 $a_R=Y_R/\mathcal B_R\le1$。有常数 $c_*,\lambda>0$ 使
$$
      d+Q\{W>\lambda K+c_* a_R\}\ge c_* a_R.                         \tag{8}
$$
由 (4) 和 $K_I$ 是整数，$P(K\ge1)\gtrsim a_R$。取[独立步列的可行性 (5)](../meeting/pressure.md#先给定步列)中指数常数的一半为 $\lambda$，则
$(1-d)Q(W\le\lambda K+v)\le e^v\mathbb E_P e^{-\lambda K}\le e^v(1-c'a_R)$。
取 $v=c_* a_R$ 且 $c_*$ 充分小即得 (8)。

## 上增长指数恰为三半时

即使没有 (1) 在 $\rho=3/2$ 的无穷列，若
$$
           p=\limsup_{r\to\infty}\frac{\log m_r}{\log r}=\frac32 ,
$$
仍有无穷多个 $\rho=7/4$ 的纪录满足 $Y_R=R^{o(1)}$。确实由轴向不增可只取二进半径。记 $y_j=\log_2 m_{2^j}$，取 $y_n/n\to3/2$，再取 $j\le n$ 最大化 $y_j-5j/4$。由
$$
          n/4+o(n)\le y_j-5j/4\le j/4+o(j)
$$
可知 $j\to\infty,\ j/n\to1$ 且 $y_j/j\to3/2$。由最大化和轴向不增得 (1)，$R=2^j$。同时对任意 $\epsilon>0$ 有 $Y_l\lesssim_\epsilon l^\epsilon$，所以 $\mathcal B_R\le R^{o(1)}$。在该列的上述固定窗子列上，(4)、(8) 的右端至少为 $R^{-o(1)}$。

这些结果没有排除 $p<3/2$。即使在 $p=3/2$ 时也没有给出固定的相遇概率下界或控制配分增益的上界。因此尚不能以这里的逐对界替代[访问集合密度发散证明](../meeting/sets.md)所需的正幂尾。

## 至多分量数减一的多访

再取固定整数 $2\le k\le N-1$，令 $C_k$ 兼表可增大的常数和对数幂。只用宽纪录 (1)，令 $Z_R=\sum_{l\le R}Y_l$，仍取二进和。有
$$
       \boxed{\qquad
       \mathbb E_P K_I^k\lesssim_k
                 (1+\log R)^{C_k} Y_R Z_R^{k-1} .
                    \qquad}                                         \tag{9}
$$
在整个可积范围 $1<\rho<3/2$，可取 $\eta>0$，对 $1\le l\le R$ 有
$$
 \boxed{\begin{aligned}
     \mathbb E_P K_I^k &\lesssim_k Y_R^k ,\\
     \sum_{\substack{\mathbf x\in (RI)^k\\
                 \min_{a<c}|x_a-x_c|\le l}}
       \Pr(\text{单桥访问所有 }x_a)^2
                &\lesssim_{k,\eta} Y_R^k(l/R)^\eta .
 \end{aligned}}                                                       \tag{10}
$$
第二式包含重复点。可取任何 $0<\eta<3-2\rho$。与[三色及任意固定阶的结论](../../symmetric/tree.md)相比，(10) 可用到 $3/2$ 以下的全部指数，但只处理颜色足够多的阶数。

### 无余项的多枚标记

先取互异位置表 $\mathbf x$，记 $M(\mathbf x)=\mathbb E\prod_{a=1}^k t_{x_a}$。设 $D_{ab}(x)=2s_x^a s_x^b$，$a\ne b$。由[原格点矩阵切口 (1)](../../tensor/cut.md#原格点恒等式)，
$$
        M(\mathbf x)=
            \sum_{\pi\in\mathfrak S_k}
              \left\langle s_f^1 s_f^{k+1}
                    \prod_{a=1}^k D_{a,a+1}(x_{\pi(a)})\right\rangle .
                                                                        \tag{11}
$$
这里是**原图无条件零场自旋矩**，无需对给定桥后剩余的图使用反射或空间差分。确实用矩阵 $e_a e_{a+1}^{\mathsf T}+e_{a+1} e_a^{\mathsf T}$，初色 $1$、终色 $k+1$，至多 $k$ 次换色要从头走到尾，必须取尽标记且按 $1,\ldots,k$ 的指定次序各走一步，矩阵元为一。外腿均用实色 $s_f^a$，质量为一，故无额外因子。每组停留选择恰好有一种次序，求和即得。$k+1>N$ 时这里缺少可用颜色。

### 树上逐边付费

写 $r_{ac}=R\wedge|x_a-x_c|$，$r_*=\min_{a<c}r_{ac}$。树均为标号顶点集 $\{1,\ldots,k\}$ 上的生成树。令
$$
              W(\mathbf x)=b\max_{\mathcal T}
                           \prod_{\{a,c\}\in\mathcal T} B(r_{ac}),
                    \qquad W(x_1)=b .
$$
有
$$
      M(\mathbf x)\lesssim_k (1+\log R)^{C_k} W(\mathbf x).
                                                                        \tag{12}
$$
若 $1<\rho<3/2$，还可把右侧换为
$$
      C_k (1+\log(R/r_*))^{C_k} b^k
         \max_{\mathcal T}\prod_{\{a,c\}\in\mathcal T}
                                     (R/r_{ac})^\rho .                \tag{13}
$$

同时归纳两式。用 $\widetilde B(d)=B(d)$、$L_*=1+\log R$ 表 (12)，用 $\widetilde B(d)=b(R/d)^\rho$、$L_*=1+\log(R/r_*)$ 表 (13)。把 $W$ 中的 $B$ 换成 $\widetilde B$，记作 $\widetilde W$。一枚时只用一访界。取一对最近点中的一个为末点 $x_k$。在各点取边长 $h$ 的格盒 $J_a$，以该点为最小坐标角，$h$ 与 $r_*$ 的小固定倍数可比，至少为一，位移均至多 $\epsilon r_*$。各级归纳在略留裕度的空带中进行，允许先把 $I$ 加宽，$k$ 固定，$\epsilon$ 可使所有加宽量之和小于原空带的一半。

令 $U_a=T_{J_a}/h^3$，$V=\prod_{a<k}U_a$。对前 $k-1$ 点使用归纳界再平均，有
$$
        \mathbb E V\le C L_*^{C_{k-1}}
                           \widetilde W(x_1,\ldots,x_{k-1})=:D_* ,
$$
因为每条边距离至多改变固定倍数，且删去一点不会缩短最小距离。固定放大常数使 $D_*\ge b^{k-1}$。由 (5) 及 Hölder，
$$
       \|U_k\|_q\lesssim_k q^C\widetilde B(r_*),\qquad
       \|V\|_2\lesssim_k \widetilde B(r_*)^{k-1}.
$$
对 $q=\lceil 4+ L_*\rceil$，$\log(\widetilde B(r_*)/b)\lesssim L_*$，于是
$$
 \begin{aligned}
    \mathbb E[VU_k]
       &\le \|U_k\|_q
              (\mathbb E V)^{1-2/q}\|V\|_2^{2/q} \\
       &\lesssim_k L_*^C\widetilde B(r_*)D_*
        \lesssim_k L_*^{C+C_{k-1}}\widetilde W(\mathbf x).
 \end{aligned}                                                        \tag{14}
$$
最后一步把新点接到最近点，得到一棵允许的树。

现将正平均 (14) 送回原位置。对 (11) 每一项，在磁窗空带作反射，磁窗端范数有界。另一侧的反射平方只涉及 $2k$ 个互离至少 $c r_*$ 的张量。在 (12) 中直接用各张量模至多一，用[局部插入的分离解析图](../../../ward/flux/chart.md#结论)。在 (13) 中用[混色点的解析图估计](../../symmetric/chart.md#保持消矩的逐层平均)末段，每个张量付 $b(R/r_*)^\rho$。将 (7) 的差分证明用于每个标记的每一坐标，得到 $1\le m\le c_k r_*$ 时
$$
             |\Delta^m M|\le C_k (C_k m/r_*)^m
                \begin{cases}
                   1 &\text{用于 (12)},\\
                   b^k(R/r_*)^{k\rho} &\text{用于 (13)} .
                \end{cases}
$$
两种右端幅度除以 $\widetilde W(\mathbf x)$ 均至多 $e^{C_k L_*}$，第一种用 (1) 给 $b\gtrsim R^{-\rho}$。取 $m=\lceil C'_k L_*\rceil$，在 $3k$ 个坐标用[同样的消矩权](border.md#把正平均送回逐点)。$h\lesssim m^2$ 时用 (14) 乘 $h^{3k}$ 即可。其余情形主项至多为 (14) 乘 $C_k m^{6k}$，差分误差相对 $\widetilde W$ 至多 $C_k m^{6k}e^{C_k L_*}(C_k\epsilon)^m$。先取 $\epsilon$ 充分小，再取 $C'_k$ 充分大即完成归纳。

### 两份独立表

对互异位置，给定步列后的单点 Beta 比较逐点用 $k$ 次，把全访概率上控为 $C_k M(\mathbf x)$。平方后用树的平方和放大最大值。在 (12) 中，每去掉一枚叶子，固定父点，对叶点求和至多付
$$
      C\sum_{r\le R} r^3 B(r)^2\lesssim Z_R .
$$
只剩一根时付 $C R^3 b^2=C Y_R$，得 (9) 的互异部分。

在 (13) 中可将最大树选成含一条最短边。将最短边加入任一最优树，在所成圈上去掉一条其它边，乘积不会减小。因此以树和一条指定边求和放大，要求该边长为 $r_*$。去叶时其余边各付 $C R^3$，因为 $2\rho<3$。指定边再付全部对数幂，限制到长至多 $l$ 时支付
$$
    C_k\sum_{r\le l} r^3(R/r)^{2\rho}(1+\log(R/r))^{2C_k}
                  \lesssim_{k,\eta} R^3(l/R)^\eta .
$$
根处再付 $C R^3$，乘入 $b^{2k}$ 得 (10) 的互异部分。

重复点合并成 $j<k$ 个点，概率不变。对 (9) 用 $Z_R\ge Y_1>0$ 吸收降阶，对 (10) 用 $Y_R\gtrsim R^{3-2\rho}$ 支付至少一次 $(l/R)^\eta$。只余一个点时直接用一访界。
