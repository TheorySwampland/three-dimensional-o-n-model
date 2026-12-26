# 普通桥在一个内部时间标记后走远再回来的占据

**研究推导，待复核。** 三维零场临界自由 XY，取 $\beta_\chi$。沿用[单个增长纪录](cell.md)的 $a_s,b_s,X_s$，令 $w_s=s^{3/2}b_s$，$\Gamma_s=s^3 b_s$。不要求全格距收敛或二荷盒和的增长界。固定 $\mathcal E$ 如[非高斯联合纪录](../virial/slope.md)。在其中取仍有正下密度的指标集 $\mathcal D$，使有固定 $c_0>0$ 满足
$$
       \#(\mathcal E\cap(i,j])\ge c_0(j-i)
                             \qquad(0\le i<j,\ j\in\mathcal D),
$$
见[后缀筛选](../drift/departure.md#真实的幂下尾)。取 $R=2^j,\ j\in\mathcal D$。

用最大范数，$U$ 为边长 $\le C R$ 的格胞，$f$ 为非负权，$f_i\le C R^{-3}$，支于距 $U$ 在 $[cR,CR]$ 的点。取 $0<h<c/8$ 固定。令 $\mu_{ff}$ 为按这两枚窗求和的未归一普通桥。沿桥用 $v$ 表示实际时间，位置为 $x_v$。对每个 $x_v\in U$，从此时起首次到达距 $x_v$ 为 $\lceil hR\rceil$ 后，所余时间表记为 $T^+(v)$。前后两个方向均可使用。

有固定 $\epsilon,\epsilon_0,\eta>0$，令
$$
       W_R=\max\left\{1,\ \max_{1\le l\le R}(l/R)^\epsilon w_l\right\}.
$$
则
$$
 \boxed{\quad
   I_s:=\int\!\!\int_{\{x_v\in U\}} T^+(v)(x_v+Q_s)\,dv\,d\mu_{ff}
            \ \lesssim\ a_R W_R^2 (R s)^{3/2}(s/R)^\eta
             \qquad(R^{1-\epsilon_0}\le s\le R).
 \quad}                                                            \tag{1}
$$
相对于 $a_R\Gamma_R\Gamma_s$，系数为 $C[W_R^2/(w_R w_s)](s/R)^\eta$。两端窗若各再除以 $\sqrt{a_R}$，就去掉右边的 $a_R$。在 $s$ 也是联合纪录时 $w_R,w_s\gtrsim1$，$W_R^2\lesssim Y_{4R}=\sum_{Q_{4R}} K$。因此在二荷盒和次幂增长的反设下，达到固定小幂的半径比分离就能支付此处总费用。此处的 $x_v$ 按实际时间在宏观格胞上积分，未在预先指定的一点上取上界。

## 纪录上普通二点的双边比较

取固定 $0<\alpha<1/4$，$0<\tau<1/4$，使
$$
           (R/l)^{1+\tau}\lesssim a_l/a_R
                            \lesssim(R/l)^{2-\alpha}
                              \qquad(1\le l\le R).                  \tag{2}
$$
右式由联合纪录。左式利用[非高斯时的单步谱降 (2)](../../large-charge/magneticpower.md#磁谱与可用尺度)。
在每个充分大的 $i\in\mathcal E$，同胞四阶亏损有固定正下界。换成该文覆盖整胞的固定光滑非负窗也有之，因为 Wick 亏损逐项非负，扩大窗的二点至多相差固定倍数。因此单调谱量 $S_i\asymp X_{2^i}/2^{2i}$ 在每一个这样的指标至少降去固定比例。由 $\mathcal D$ 的定义即得 (2)。

取 $L$ 使
$$
                  L>3/2,\qquad L(1/2-\tau)<3/4 .
$$
以下先定 $L$，再取 $\epsilon$ 充分小。写 $\rho=3/2+\epsilon,\ M=R^{3/2}W_R$，则任意 $l\le R$ 的二荷包络
$$
      B(l)=\max_{1\le i\le l}(i/l)^\rho b_i
                     \le W_R R^{-3/2}(R/l)^\rho .                   \tag{3}
$$
这一项不需要 $R$ 在新指数 $\rho$ 下二荷合格。

## 体窗的停后小集

在 $V=U+Q_{\lceil 2hR\rceil}$ 内，采用非负积分 $\mathbb E_*=a_R^{-1}\int d\mu_{ff}$，其总量有界，因为 $X_{CR}\lesssim_C X_R$。记 $T$ 为整条路时间表，$\mathcal V$ 为访问集。则对固定 $0<\xi<3-\rho,\ 0<\theta<1-\rho/3,\ 1\le p<\infty$，有
$$
 \begin{aligned}
    &\sup_{i\in V}\mathbb E_*
        \mathbf1_{\{\operatorname{dist}(i,\mathcal V)\le dR\}}
                           \lesssim d  &&(1/R\le d\le1),\\
    &\mathbb E_*
          \left(\sup_{i\in V,\ 1\le l\le c_1 R}
               \frac{T(i+Q_l)}{M(l/R)^\xi}\right)^p \lesssim 1,\\
    &\mathbb E_* T^+(E)/M
            \lesssim (R^{-1}+\mathbb E_*|E|/R^3)^\theta .
 \end{aligned}                                                       \tag{4}
$$
$c_1$ 为固定小常数，特别 $\mathbb E_* (T(V)/M)^p\lesssim1$。末行设在 $V$ 中任一到达步停止，$E\subset V$ 在停止时已知，未停取空。

首行直接用[小盒命中](../../non-gaussianity/transport/box.md)。后两行按[单纪录的停后小集 (2)–(5)](cell.md)，列出修改。

* 该页 (3) 对每个 $\rho>3/2$、$\rho<3$ 成立。全部 $D_l$ 用 (3) 右端，$\Gamma_R$ 用 $M$。当前两枚普通端可以接近，但它们距所选标记及辅助点至少 $c'R$。还原前缀或直接估计全程时，若普通端位置为 $a,b$，普通最近距离费用中这两腿至多 $C a_{1\vee|a-b|}$，其余普通腿各自的费用不增。按 $f_a f_b$ 求和，这项至多 $C a_R$，由 (2) 二进分壳即得。故该页所有归一后的上界仍成立。
* 取辅助偶极长度只需 (2) 右边和相应普通小盒下界，与 (3) 取多大指数无关。最窄层的停点已在 $V$，传递权总量至多 $C R^3$，无需走远的例外。对每个给定的原始终点作前缀恢复时，可沿用以此点为参数的规则，最后才对 $f$ 求和。按首行作近前缀分层即得 (4) 末行。

## 标记附近已读区域的贡献

写 $\delta=s/R,\ d=\delta^L,\ r=\lfloor dR\rfloor$。只须考虑足够小的 $\delta$，其余由 (4)。依照[内部标记的两次读路](../amplitude/palm.md#一次迟返的乘积)，改用只在 $U$ 内增长的时钟 $w$ 标出 $v$，再首次距 $x_v$ 达到 $\lceil hR\rceil$ 时作停止。令 $E_w$ 是 $x_v+Q_s$ 内距已读前缀不超过 $C_2 r$ 的点，$C_2$ 为大固定常数。对未达到的 $w$ 置空。逐路有
$$
    \int_0^\infty |E_w|\,dw\le
      \sum_{y\in V}
        \mathbf1_{\{\operatorname{dist}(y,\mathcal V)\le C_2 r\}}
                                         T((y+Q_s)\cap V).
$$
由 (4) 前两行和 Hölder，任取 $\gamma<1$ 有
$$
          \frac1M\int_0^\infty\mathbb E_*(|E_w|/R^3)\,dw
                                  \lesssim d^\gamma\delta^\xi .
$$
在 $0\le w\le M\delta^{-\zeta}$ 用 (4) 末行及 Jensen，余下时钟用 $T(V)/M$ 的任意高固定阶矩。对 (1) 除以 $a_R M^2$，这些点的费用至多
$$
      C\left[
         R^{-\theta}\delta^{-\zeta}
           +\delta^{(\xi+L\gamma)\theta-\zeta(1-\theta)}
           +\delta^3\right].
$$
因 $L>3/2$，可取 $\epsilon$ 足够小，$\xi,\theta,\gamma$ 依次接近 $3/2,1/2,1$，使 $(\xi+L\gamma)\theta>3/2$。再取 $\zeta,\epsilon_0>0$ 足够小，使上式为 $O(\delta^{3/2+\eta})$。

## 远处换端的半径可以进一步向内

在不超过 $r$ 的二进数中选 $t$ 最大化 $X_t/t^{1+\alpha/2}$。由 (2) 及最大性，
$$
     t\gtrsim R(r/R)^{2/\alpha},\qquad
        a_t\gtrsim a_r(r/t)^{2-\alpha/2}.
$$
缩小 $\epsilon_0$ 保证 $t$ 充分大。半径 $t$ 满足指数 $1+\alpha/2$ 的普通历史，故对任意固定 $\rho'>3-\alpha/2$、$\rho'<3$ 有二荷合格性。以 $q_t=b_t/a_t$ 记实际荷比。由 (2)–(3)，
$$
   q_t\lesssim
      \frac{W_R R^{-3/2}}{a_R}
        (R/r)^{1/2+\epsilon-\tau}
        (t/r)^{1/2-\alpha/2-\epsilon}
    \lesssim
      \frac{W_R R^{-3/2}}{a_R}\delta^{-L(1/2+\epsilon-\tau)} .
                                                                  \tag{5}
$$
特别，$t/r$ 无固定正下界也不损失。以预设边长 $t$ 的格网覆盖剩余点，取相交的格胞 $J$。因 $C_2$ 充分大，$J$ 的固定大倍邻域未改动，$5J$ 的重叠次数有界。记停点为 $u$，原终点为 $b$，当前图用星号。则
$$
        \int T(J)\,d\mu^*_{ub}
                    \lesssim a_R q_t\sum_{z\in 5J} G^*(u,z).
                                                                  \tag{6}
$$
这是[远处换终点 (6)](../amplitude/palm.md#距前缀尚远时换终点)。具体地，先按[未动标记的式 (3)](late.md#在未动小盒内更换终点)，利用 $|b-y|\gtrsim R$ 对 $y\in J$ 成立，上界为
$$
        C\frac{a_R}{t^3 a_t}\sum_{z\in5J}\int T(5J)\,d\mu^*_{uz}.
$$
再用[任意弱外端的相对矩 (1)](../../non-gaussianity/interiorbox/envelope.md)，取指数 $\rho'$，给出一阶代价 $C t^3 b_t$ 乘二点总量。局部下界由六面截断，因为 $t$ 本身合格。停点若带余振幅可先取单位读数，最后乘回同一因子。这证明 (6)。

对原始起点 $a$，将 (6) 积回前缀并按 $z$ 重排。由 $t\le r\ll s$，标记落在 $z+Q_{2s}$，其后又到过距 $z$ 至少 $hR/2$ 的点。反读从 $z$ 起的桥，标记已是迟返时间。固定 $w$ 的停止规则无需知道新的终点，故将 $w$ 积分给原标记的总时间。于是此项至多
$$
    C a_R q_t
       \sum_{z\in V}\sum_a f_a
           \int T^{\rm late}(z+Q_{2s})\,d\mu_{za}
       \lesssim a_R q_t R^3 a_R s^3
                      W_R R^{-3/2}\delta^{-\rho/2}.
$$
原终点 $b$ 已按 $f_b$ 求和。最后一步用[近臂迟返 (6)](palm.md#一条臂的迟返)的证明，或[普通桥首达 (2)](../drift/departure.md)的分壳计算。具体到距 $z$ 为 $l\le 2s$ 的一点，费用为 $C a_R\sqrt{B(1\vee l)B(R)}$。镜像求和只需 $B$ 的滑动上界，不要求 $R$ 在 $\rho$ 下合格。按 (3) 二进求和即得。

除以 $a_R M^2$ 再用 (5)，得
$$
               C\delta^{3-\rho/2-L(1/2+\epsilon-\tau)} .
$$
当 $\epsilon$ 足够小时，此指数严格大于 $3/2$，由 $L$ 的选择即知。这与已读区域的估计合并即证 (1)。
