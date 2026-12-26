# 回路占时与给定分段端点的指数衰减

**研究推导，待复核。** 取[回路强度 (3)](bridge.md#标记有向圈的强度)的记号，固定 $0<a<(8\kappa+1)G_*$。选定满足[桥方差 (6)](bridge.md#一段随机游走的条件方差)的有限程 $R$ 及固定奇数 $D$。在充分大的环面上，把每条有根游走从切点开始分成连续的 $D$ 步段，末尾可有一段 $1,\ldots,D-1$ 步的余段。记总步数为 $l$，游走数为 $k$。给定全部分段端点后，按各段独立的均匀游走桥分布取条件平均 $\mathbb E_{\rm br}$。端点记模环面，单段的位移 $z_b$ 唯一提升到长度不超过 $D$ 的实际位移。允许端点重复，也允许整体绕接。

## 结论

有 $c,C>0$、$g_0>0$，且当 $0<g\le g_0$ 时，有一份对称的 $D$ 步位移概率 $p_{D,g}$，使
$$
 \boxed{\quad
       \mathbb E_{\rm br}H(\gamma_1,\ldots,\gamma_k)
   \le e^{C g^2 k-c g^2 l}
            \prod_{b\ {\rm 满段}}
                    \frac{p_{D,g}(z_b)}{p_D(z_b)} .
 \quad}                                                            \tag{1}
$$
$p_D$ 为普通 $D$ 步核，满段指恰有 $D$ 步的段。比值对可达点一致趋于一。所有常数与游走数、总步数、端点和充分大的环面无关。下文的局部截断与计算只用于估计真实积分。

## 两个独立副本的相位差

在 (3) 上引入独立标准实站点高斯 $Z$，以
$$
      e^{-\kappa g^2\sum L_x^2}
             =\mathbb E_Z e^{ig\sqrt{2\kappa}\,(L,Z)}
$$
解开占时交叉项。记 $\mathbb P$ 为 $\mathbb P_R$ 和这份 $Z$ 的乘积。给定 $(\phi,B,Z)$ 后，桥平均因子逐段相乘。每段的因子为
$$
       A_b=\mathbb E_b\exp\big[
         ag^2T-2\kappa g^2(L,\rho^2)
               +i g\{(j,B)+\sqrt{2\kappa}(L,Z)\}\big] ,
$$
$\mathbb E_b$ 同时平均这段的路径与指数时间，此处 $L,j,T$ 均只取本段。段长 $d_b$ 给
$|A_b|\le m_b=(1-ag^2/3)^{-d_b}$。

对满段，取两份独立样本，在路径与时间上用撇号区分，写
$$
    \Delta=(j-j',B)+\sqrt{2\kappa}(L-L',Z),\qquad
    U=2\kappa(L+L',\rho^2).
$$
选 $H_0,T_0\ge1$。取光滑奇函数 $\chi_{H_0}$，在 $[-H_0,H_0]$ 上等于原值，导数介于零和一，在两端 $|s|\ge2H_0$ 为常数，故 $|\chi_{H_0}(s)|\le\min(|s|,2H_0)$。令 $\mathcal B$ 表示两段的全部指数时间均不超过 $T_0$，令
$$
\begin{aligned}
  h_g(v)&=\chi_{H_0}\big(2g^{-1}\sin(gv/2)\big),\\
  U_0&=2\kappa\sum_x(L_x+L'_x)\sum_{i=1}^2\chi_{H_0}(\phi_{x,i})^2,\\
  V_b&=\tfrac12\mathbb E_{b,b'}\left[\mathbf1_\mathcal B
                      \left(U_0+\tfrac12 h_g(\Delta)^2\right)\right] .
\end{aligned}                                                       \tag{2}
$$
$\phi_{x,i}$ 是复标量的两个实分量。$V_b$ 为非负有界的固定范围函数，一二阶导数均有与 $g$ 无关的界，常数可依赖 $D,R,H_0,T_0$。

对任意充分小的 $\delta>0$，选定这两个截断后，所有充分小的 $g$ 满足
$$
                       |A_b|\le m_b e^{-(1-\delta)g^2 V_b}.
\tag{3}
$$
事实上 $m_b^2-|A_b|^2$ 是
$e^{ag^2(T+T')}(1-e^{-g^2 U}\cos(g\Delta))$ 的期望。第一因子至少为一。若 $\cos(g\Delta)\ge0$，可将 $U$ 减到 $U_0$；再用 $1-\cos(g\Delta)\ge g^2 h_g(\Delta)^2/2$。在 $\mathcal B$ 上 $U_0$ 有界，故括号至少为
$(1-O(g^2))g^2(U_0+h_g(\Delta)^2/2)$。若余弦为负，括号至少为一，同一下界成立。取平方根并用 $m_b=1+O(g^2)$，得 (3)。

## 真实背景下的局部下界

每个站至多选 $K$ 枚以此为起点的满段，所得集合为 $\mathcal A$，$K$ 是任意预先固定的正整数。对
$$
  d\mathbb P_s=
     \frac{\exp[-s g^2\sum_{b\in\mathcal A}V_b]}
          {\mathbb E_{\mathbb P}\exp[-s g^2\sum_{b\in\mathcal A}V_b]}
                                d\mathbb P,\qquad 0\le s\le1 ,
$$
有
$$
             \mathbb E_s V_b\ge F_D(z_b)-\delta
                     \qquad(b\in\mathcal A).                       \tag{4}
$$
这里 $F_D$ 是[条件方差 (4)](bridge.md#一段随机游走的条件方差)。先按 $D,R,\delta$ 取 $T_0,H_0$ 足够大，之后可对任意固定 $K$ 取 $g$ 足够小。每一变量涉及至多 $C_D K$ 个选中段，故新增作用的一阶偏导及 Hessian 行和均为 $O_K(g^2)$，这里及以下可省略对固定截断的依赖。

**所需上界。** 记 $S$ 为 $\mathbb P_s$ 在笛卡尔变量下的负对数密度，省略常数。除新增作用外，
$$
 S_0=\tfrac12(B,C^{-1}B)+\tfrac12\|Z\|^2
     +\tfrac12\sum_{xy}|\phi_y-e^{ig B_{xy}}\phi_x|^2
     +g^2\sum_x(\kappa\rho_x^4-a\rho_x^2).
$$
最大二次矩 $m=\max_x\mathbb E_s\rho_x^2$ 所在站，对两个分量作 $\phi_x\cdot\nabla_{\phi_x}$ 分部积分。邻站交叉项至多为 $6m$，由对角项抵消，故
$$
          4\kappa g^2 m^2
                 \le 2+2ag^2m+C_Kg^2\sqrt m .
$$
于是 $m\le C/g$。对任意站重复，给 $\sup_x\mathbb E_s\rho_x^4\le C/g^3$。对 $B_l$ 分部积分，有
$$
 \mathbb E_s B_l^2\le C_{ll}
    +(\mathbb E_s B_l^2)^{1/2}
     \sum_j|C_{lj}|
        \left(g\|\,\rho_{j_-}\rho_{j_+}\,\|_{L^2(\mathbb P_s)}
                                                   + C_K g^2\right).
$$
这里用 $\sum_j C_{lj}\mathbb E_s(B_l\partial_{B_j} S)=C_{ll}$，$j_\pm$ 为端点。故 $\sup_l\mathbb E_s B_l^2\le C/g$。同理 $\sup_x\mathbb E_s Z_x^2\le C$。这些估计只在固定范围、固定 $K$ 后用 $g\downarrow0$。

**下界。** 对任意固定实方向 $v$ 和光滑有界 $X$，分部积分及 Cauchy–Schwarz 给
$$
       \mathbb E_s X^2\,\mathbb E_s\partial_v^2 S
                        \ \ge\ (\mathbb E_s\partial_v X)^2 ,
\tag{5}
$$
因为 $\mathbb E_s(\partial_v S)^2=\mathbb E_s\partial_v^2 S$。四次势及两个高斯保证分部积分合法。

先取 $X=\chi_{H_0}(\phi_{x,i})$。取以 $x$ 为中心的固定大立方盒，方向 $v$ 只动第 $i$ 个标量分量，等于该盒 Dirichlet Green 核的第 $x$ 列，外面补零。记 $v_x=G_{\rm box}(x,x)$。则
$$
      \mathbb E_s\partial_v^2 S\le v_x+O(g).
$$
在 $g=0$ 的跳跃 Hessian 恰为 $\mathcal L$，变化由 $1-\cos(gB)$ 的期望为 $O(g)$ 控制，径向势 Hessian 的期望也为 $O(g)$。若 $\mathbb E_s X^2\le 2G_*+1$，则 $\mathbb P_s(|\phi_{x,i}|>H_0)\le (2G_*+1)/H_0^2$，故 (5) 给 $\mathbb E_s X^2\ge v_x-O(H_0^{-2})-O(g)$。否则下界直接成立。先取大盒使 $v_x$ 任意接近 $G_*$，再取截断及小 $g$，得
$$
                 \mathbb E_s\chi_{H_0}(\phi_{x,i})^2
                                    \ge G_* - o(1).
\tag{6}
$$
这里 $o(1)$ 指按上述次序可任意小，盒子先固定，环面充分大即可。

对 $\mathcal B$ 内固定两段路径与时间，取 $X=h_g(\Delta)$，方向
$v=(C(j-j'),\sqrt{2\kappa}(L-L'))$，只动 $B,Z$。写
$$
          d_v=\partial_v\Delta=(j-j',C(j-j'))+2\kappa\|L-L'\|^2 .
$$
则 $\mathbb E_s\partial_v^2 S\le d_v+O(g)$，因为跳跃项沿键角的二阶导数至多 $g^2\rho_x\rho_y$，方向有固定支撑与范数上界。$d_v$ 有一致上界。若 $\mathbb E_s X^2$ 超过这一上界则无需再证，否则
$$
 \mathbb E_s h_g'(\Delta)\ge
    1-O(H_0^{-2})-O(g).
$$
确实内层正弦读数的绝对值超过 $H_0$ 的概率由 $X^2$ 控制，$\mathbb E_s[1-\cos(g\Delta/2)]\le C g^2\mathbb E_s\Delta^2=O(g)$。代回 (5)，由 $d_v^2/(d_v+\eta)\ge d_v-\eta$ 得
$$
                 \mathbb E_s h_g(\Delta)^2\ge d_v-o(1)
\tag{7}
$$
对整个 $\mathcal B$ 一致，允许 $d_v=0$。

将 (6)–(7) 代入 (2)。截去的时间尾在目标的线性及二次时间矩上任意小，可先取 $T_0$ 固定。两段的期望总时间为 $2D/3$，故模长项贡献 $4\kappa G_* D/3$。两独立段的差平方期望给两倍条件方差，乘 $\tfrac14$ 后其余项为 $\mathcal J_D/2+\kappa\mathcal U_D$。这正是 (4)。

## 过密的起点

记 $n_x$ 为以 $x$ 为起点的满段数，每个站取其中至多 $K$ 段，恰取 $\min(K,n_x)$ 个，作为 $\mathcal A$。先对给定 $(\phi,B,Z)$ 各段平均，再对各复数取模。对所选段用 (3)，其余段用 $m_b$。对 $\log\mathbb E_{\mathbb P}e^{-s g^2\sum_{\mathcal A}V_b}$ 用 (4) 积分，得
$$
 \log\mathbb E_{\rm br} H
   \le (a/3+Cg^2)g^2l
    -(1-\delta)g^2\sum_{b\ {\rm 满段}} F_D(z_b)
    +\delta g^2 l+C_Dg^2\sum_{x:n_x>K}n_x .
\tag{8}
$$
$C_D$ 可取 $\sup_z F_D(z)$。若左侧为负无穷则所有上界自动成立。

另从[原始实占时 (3)](bridge.md#标记有向圈的强度)直接去掉相位及非正的模长交叉项。令 $U_x$ 为在 $x$ 出发的所有满段中各自第一步的指数时间之和，则 $L_x\ge U_x$。在 $n_x>K$ 站用 $U_x^2\ge 2b K U_x-b^2K^2$，取小的固定 $b>0$。将 $e^{ag^2T}$ 并入指数时间密度，$U_x$ 为独立的 Gamma 变量，率为 $3-ag^2$，故每个该站付出至多
$$
  \exp(\kappa g^2 b^2 K^2)
       \left(1+\frac{2\kappa b K g^2}{3-ag^2}\right)^{-n_x}
                \le \exp(-c_\kappa g^2 K n_x)
$$
对固定 $K$ 及充分小的 $g$ 成立。例如 $b=1/10$ 即可。于是
$$
 \log\mathbb E_{\rm br} H
     \le (a/3+Cg^2)g^2 l-c_\kappa g^2K\sum_{x:n_x>K}n_x .
\tag{9}
$$
取 (8)、(9) 的凸组合，第二式用任意小的固定比例 $\theta>0$，随后令 $K$ 足够大，消去过密端点的代价。得到
$$
 \log\mathbb E_{\rm br}H
   \le (a/3+2\delta)g^2l
           -(1-\theta)(1-\delta)g^2\sum_{b\ {\rm 满段}}F_D(z_b).
$$
令 $p_{D,g}(z)$ 正比于
$p_D(z)\exp[-(1-\theta)(1-\delta)g^2 F_D(z)]$。归一和的对数为
$-(1-\theta)(1-\delta)g^2\mathbb E F_D(S_D)+O_D(g^4)$。用[严格余量 (6)](bridge.md#一段随机游走的条件方差)先取 $\theta,\delta$ 充分小，随后固定截断与 $K$，最后取小 $g$。满段的总步数至少 $l-kD$，即得 (1)。所有权重均在给定分段端点时估计，没有把可能强相关的不同空间区域当成独立样本。
