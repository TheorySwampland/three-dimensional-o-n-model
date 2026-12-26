# 体窗到确定线的探针和首次入口的分散

**研究推导，待复核。** 在三维 $\beta_\chi$ 自由 XY 中，假设[非零全格距极限](../normalization.md)，故由[严格指数](../endpoint/strict.md)有 $1/2<\Delta<3/4$。取 $G_\infty(i,j)$ 为全格零场单分量二点，$a_s^2=G_\infty(0,se_1)$。下文令
$$
                         \Delta<d<3/2-\Delta .
$$
左端阈值用于[单簇质量](../amplitude/content.md#测度型的单簇高矩)，右端阈值来自探针的两端到同一个小盒的条件预测。严格 $\Delta<3/4$ 保证两者之间有空隙。

## 两种端点的命中界

令 $f$ 为边长 $s$ 的格点盒内的概率，逐点至多 $C_0/s^3$。令 $\ell$ 为[逐层确定线](line.md#图和线)，连续 $s$ 层内每层至多一点、各点权至多 $1/s$，假设两端都在 $Q_{C_0s}(0)$ 内。以 $\mu_{f\ell,0}$ 表从 $f$ 到 $\ell$ 的[实色横向开路](../arm/vacuum.md#记号与抽路)，总质量为零场单分量二点，先在有限自由耗尽图中定义。对任意 $w$，$1\le r\le s$，有
$$
 \boxed{\begin{aligned}
   \limsup_{\rm box}\mu_{f\ell,0}\{\gamma\cap Q_r(w)\ne\varnothing\}
                         &\le C_d a_s^2(r/s)^d,\\
   \limsup_{\rm box}\mu_{ff,0}\{\gamma\cap Q_r(w)\ne\varnothing\}
                         &\le C a_s^2 r/s .
 \end{aligned}}                                                       \tag{1}
$$
两式均无需方差有限的线场极限。实际上第一式可用
$C a_s^2[(r/s)+(r/s)^{3/2}a_r/a_s]$。

为证，取 $B=Q_r(w)$。对任意一端的点 $x$，以 $P_B Y_x$ 表给定 $B$ 上全部自旋后在全格的预测。由[同号预测](../../continuity/predict-ward.md#一任意共同的观测集)及[小盒命中的反射证明](../../non-gaussianity/transport/box.md)，
$$
 \begin{aligned}
    \limsup_{\rm box}\mu_{xy,0}\{\gamma\cap B\ne\varnothing\}
         &\le \|P_B Y_x\|_2\|P_B Y_y\|_2,\\
    \|P_B Y_x\|_2 &\le C a_l (r/l)^{1/2},
                      \qquad l=|x-w|_\infty\ge 16r .
 \end{aligned}                                                       \tag{2}
$$
第二行在 $x$ 的最大位移方向取中间整格面，反射 Cauchy 给一份自旋到其镜像的核和一份 $B$ 到镜像盒的最大相关，后者为 $O(r/l)$。不同端可选不同格面。

先只取距 $w$ 至少 $16r$ 的各端点。按距离 $l$ 分二进档，$f,\ell$ 在一档的权至多为 $C\min(1,(l/s)^3)$、$C\min(1,l/s)$。故
$$
 \begin{aligned}
   \sum_{x\ {m 远}} f_x\|P_B Y_x\|_2 &\le C a_s(r/s)^{1/2},\\
   \sum_{x\ {m 远}} \ell_x\|P_B Y_x\|_2 &\le C a_r r/s .
 \end{aligned}
$$
第一行在 $l\le s$ 时按 $l^{5/2}a_l$ 求和，末档控制。第二行按 $l^{1/2}a_l$ 求和，因 $\Delta>1/2$，首档控制。$l>s$ 的贡献均至多 $C a_s\sqrt{r/s}$。两份相乘即得远端项，$\Delta<3/2-d$ 使其满足 (1)。两枚体窗时相乘给第二式。

线端距 $w$ 小于 $16r$ 时只付 $G_\infty(f,x)\le C a_s^2$ 及这些位置的总权 $Cr/s$。体窗近端则用
$$
   \sup_y\sum_{x\in Q_{16r}(w)} f_x G_\infty(x,y)
                          \le C(r/s)^3 a_r^2\le C(r/s)a_s^2 .
$$
这里对 $y$ 分近远再用二点行和即可。这证明了 (1)。

还需一次外部截断。若 $L\ge 10 C_0$，两种探针离开 $Q_{Ls}(0)$ 的质量上极限至多 $C a_{\lfloor Ls\rfloor}^2$。事实上其边界可用固定多个半径 $\lfloor Ls/100\rfloor$ 量级的小盒覆盖，对每盒两端都用 (2)。因此只要 $L$ 足够大，逃逸质量与 $a_s^2$ 的比就能任意小。

## 在有限柱内保留一份探针

取任意有限子图 $\Lambda$，在 $Q_{Ls}(0)$ 内的点和内部普通边齐全，边强为 $\beta_\chi$，其余边不超过此值。加任意非负纵场 $h$。以 $G,K_h,m(h)$ 为当前图零场二点、横向核及纵磁化。再假定 $\ell$ 是概率，且 $f$ 和 $\ell$ 的支撑上都有 $m_i(h)\le\epsilon a_s$。若 $L$ 充分大且 $\epsilon$ 充分小，则在**当前图的正场开路测度** $\mu_{f\ell,h}$ 内有一个子测度 $\widehat\mu$，满足
$$
 \begin{split}
         \widehat\mu(\text{全部})&\ge c a_s^2,\
         \operatorname{supp}\widehat\mu
             &\subset\{\gamma\text{ 留在 }Q_{Ls}(0)\},\
   \widehat\mu\{\gamma\cap Q_r(w)\ne\varnothing\}
             &\le C_d a_s^2(r/s)^d\qquad(1\le r\le s).
 \end{split}                                                          \tag{3}
$$
常数只需依赖 $C_0,d$ 及全格输入。尤其不需要给定整条探针所经位置的磁化上界。

先在一个足够大的自由耗尽图中取零场测度，限制在留在 $Q_{Ls}$ 的路径上。质量至少为 $c_0a_s^2$，由 $G_\infty(f,\ell)\ge c_1a_s^2$ 和逃逸估计。可在同一耗尽图内把 (1) 的全部有关盒界同时保留至两倍常数，因为固定 $s$ 时只需考虑与 $Q_{Ls}$ 相交的有限多个盒。这份限制测度被 $\Lambda$ 上的 $\mu_{f\ell,0}$ 支配。确实显式步因子相同，而在当前图上删去外部边只会增加振幅削弱后的配分比，见[逐路径改权](potential.md#用另一路作测试)。另一方面，$\mu_{f\ell,h}$ 也被这份 $\mu_{f\ell,0}$ 支配，且质量之差
$$
                     G(f,\ell)-K_h(f,\ell)
                     \le m_f(h)m_\ell(h)/2\le\epsilon^2a_s^2/2
$$
由[正场核夹逼](../arm/vacuum.md#记号与抽路)得到。对两份子测度取密度的较小值，便有 (3)。这里按实际路径和振幅标记作比较，不把有限柱与全格零场路径的总质量大小当作逐路径的支配方向。

## 首次入口与低响应

设 $S$ 是另一条已经抽出的横向路的支撑，$p$ 为它留下的振幅，故 $S$ 外 $p=1$。给定这两项。令 $f_0$ 为边长 $s$ 的均匀体窗，采用[裁剪入口定理 (2)](../amplitude/entrance.md#体窗裁剪后允许任意非负入口)的弱损失和小磁化条件，$f$ 是其 (3) 所用的裁剪概率，故 $f(S)=0$。取一条跨越 $s$ 层的确定线 $\ell$，每层一点，所有点在 $S$ 上。假设 (3) 的几何和磁化条件成立，$h$ 在全部入口邻边的端点上有统一上界。令
$$
       P=\Pr\left\{\sum_{i\in A} f_0(i) r_i\ge c_*a_s\mid S,p\right\},
         \qquad u_j=K_{p,h}(f,j)/a_s^2 ,
$$
$A$ 是原图含路径的簇，$c_*$ 取[外邻覆盖](../amplitude/content.md)的常数。概率在已抽出的路条件下理解，也可先给定完整路径和振幅。令 $U$ 为 $Q_{Ls}$ 中从外部邻接 $S\cap Q_{Ls}$ 的点，邻接边要求留在此盒内。对每个固定 $0<\xi<1$，存在 $U$ 上的非负权 $\nu$，使
$$
 \boxed{\begin{aligned}
  &c\le \nu(U)\le C,\qquad
       \nu(Q_r(w))\le C_d(r/s)^d\qquad(1\le r\le s),\\
  &\nu_j\le C u_j/s,\qquad
       \sum_j\nu_j u_j\le C_\xi P^\xi,\qquad
       \sum_j\nu_j^2\le C_\xi P^\xi/s.
 \end{aligned}}                                                       \tag{4}
$$
特别，若 $P$ 很小，则在很分散的一批真实入口上，$u_j$ 必须同时很小。这比从一条任意未归一的入口表上直接读取数量更能限制入口的空间聚集。

事实上在 $\widehat\mu/a_s^2$ 下，从 $f$ 端出发，记第一次入 $S$ 的前一格为 $j$，取其像测度为 $\nu$。由 (3) 即得第一行。按[首次进入的核](../amplitude/entrance.md#首次进入的核)的证明只取从 $j$ 进入的项，得
$$
        \nu_j\le u_j\sum_{z\in S:\ z\sim j}J_{jz}G(z,\ell)
                       \le C u_j/s .
$$
末步由 $2\Delta>1$ 及每层一点。由第一行，$\nu$ 满足[外邻响应比较 (1)](../amplitude/content.md#大簇罕见时外邻响应集的覆盖)的浓度条件，$d>\Delta$。将该比较中的 $\lambda$ 取成 $\nu$，得到第二行中间式，再用逐点式即得最后一式。故 $|U|\ge c_\xi s P^{-\xi}$，而且若 $U'$ 上 $u_j\ge b$，则 $\nu(U')\le C_\xi P^\xi/b$。

(4) 仍允许 $u_j$ 在大多数入口处衰减。它给出的是**未削弱探针**落在何处的限制，不是余图归一开路与它相同的断言。
