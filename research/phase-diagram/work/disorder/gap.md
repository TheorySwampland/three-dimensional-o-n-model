# 把转角全部放在弱场带内

研究推导，待复核。三维最近邻球面铁磁，逆温在正紧区间。记 $T(x)$ 为齐次场 $hX$ 下单个横向分量的二点，$h=0$ 时取偶周期极限的点积除以 $N$。令
$$
           s=\sum_x T(x),\qquad L=\log(2+s),\qquad D=s/\sqrt L .
$$
当 $s<\infty$ 时，在下列两个范围有
$$
    \boxed{\qquad
       \sum_x e^{c|x|_\infty/D}T(x)\le C s,\qquad
       \sum_x \sqrt{T(x)}\le C s^2/L^{3/4}.
            \qquad}                                                 \tag{1}
$$
* $N\ge5$，$0\le h\le1$ 任意。
* $N=3,4$，$h=0$。

特别地在**全部** $N\ge3$ 及 $\beta\in\mathcal D_N$，零场点积 $G$ 满足
$$
          \boxed{\qquad
            X_R=\sum_{|x|_\infty\le R}G(x)\ge cR\sqrt{\log R}
                           \qquad(R\ge2).
                    \qquad}                                       \tag{2}
$$
这里消去了[全尺度重叠估计 (1)](overlap.md)对 $N\ge5$ 的双对数损失。$N=3,4$ 的 (2) 已见[逐路相消 (2)](slice.md)。同[整个温区的二次矩](extent.md)相比，(1) 在相应范围将指数尾长度从 $s/L^{1/3}$ 缩至 $s/\sqrt L$。

证明中叠加一个场，方向与原场垂直。令它在转角发生处特别小，则穿过这一带的开路要由两段远处的源供给，两次标记的上界中出现两份尾和。弱场带两侧的转角差只要求支付一份尾和。这就产生了二次递推。

## 目标递推

以下只须处理 $s$ 充分大。置
$$
   F(r)=\sum_{|x|_\infty\ge r} T(x),\qquad
   w=\lceil D\rceil,\qquad \epsilon=s^{-1/100}.
$$
将证对所有整数 $24w\le r\le s$，
$$
      \boxed{\qquad
            F(r)\le \frac C s
               [F(\lfloor r/2\rfloor-5w)+\epsilon s]^2 .
                \qquad}                                           \tag{3}
$$
记方括号为 $A$。以下先固定 $s,h,r$，在边长 $P$ 是 $8r$ 的倍数的充分大周期立方盒中工作。体积记为 $V$，周期距离仍用最大范数。原图横向核写 $K_{ij}$。其行和趋于 $s$，各阶矩均收敛，见[可和处的一致尾](extent.md#在另一个齐次场上估计)。凡只涉及原图的估计，均可先按固定参数送 $P\to\infty$。叠加场后的核不需要识别体极限。

## 场的选择

取 $Y,Z,W$ 三根与原场垂直的正交单位轴。没有原场时，三根轴可在整个自旋空间中选择。令 $q_i$ 是第一空间坐标 $i_1$ 至 $4r\mathbb Z$ 的距离。叠加场取 $v\lambda_i Y_i$，其中
$$
   v=s^{-19/10},\qquad
   \lambda_i=\begin{cases}
       \epsilon,&q_i<\lfloor r/2\rfloor-2w,\\
       1,&\text{其余}.
   \end{cases}
$$
记 $U_{ij}=\langle Z_i Z_j\rangle$，$m_i=\langle Y_i\rangle$，此后未带下标的括号均在加过场的模型。令
$$
   H=\{i:q_i\le2w\},\qquad k_i=\sum_j K_{ij}\lambda_j .
$$
在 $P$ 充分大时，
$$
  k_i\le 2s,\qquad
  k_i\le 2A\quad(i\in H),\qquad
           m_i=v\sum_j U_{ij}\lambda_j\le v k_i.                   \tag{4}
$$
带内的估计因为到任一强场点都至少相隔 $\lfloor r/2\rfloor-4w$。末式用 $Y,Z$ 共同转动及同号二阶导数的符号。下面写
$$
         \delta=s(vs)^{6/5}=s^{-2/25}.
$$

### 核的两项误差

有
$$
 \begin{aligned}
   V^{-1}\sum_{i,j}\lambda_i\lambda_j
                 (\sqrt{U_{ij}}-\sqrt{K_{ij}})^2&\le Cs\delta,\\
   U_{ij}^2\le C K_{ij}^2+E_{ij},\qquad
        V^{-1}\sum_{i,j} E_{ij}&\le C v^2 s^3\delta/\epsilon^2,
                    \qquad E_{ij}\ge0 .
 \end{aligned}                                                      \tag{5}
$$
这是[按行的半圆比较 (2)](../anisotropy/loss.md#在管内收取总损失)与[局部探针 (1)](probe.md)在当前带权表上的形式。核对任意原场和小权值的影响如下。

以 $u\lambda$ 代 $v\lambda$，$0<u\le v$。在 $Y,Z$ 平面写
$$
     D_{ij}=U_{ij}-\operatorname{Cov}(Y_i,Y_j),\qquad
     B_{ij}=2U_{ij}-D_{ij},\qquad d_i=\sum_j \lambda_j D_{ij}.
$$
这些量暂在 $u$ 处计算。由[探针的二阶式 (2)–(3)](probe.md#混合二阶导数的平方根)及[平均微分式 (2)](average.md#有限图的微分式)，
$$
   0\le D_{ij}\le m_i m_j,\qquad
   d_i=-u\partial_u(m_i/u),\qquad
   V^{-1}\sum_i\lambda_i d_i\le C s(us)^{6/5}.
$$
原场是 $Y,Z$ 的实正交补背景，不改变两荷源的稳定逼近。给定这两轴的半径后仍为通常的有场圆周，故角模型微分与全方差公式照用。单点半径的有限能量下界仍统一，因为原场至多一。在半圆式中两组背景为 $hX$ 和 $hX+v\lambda Y$，它们张成的维数至多 $N-3$，或 $h=0$ 时直接用同轴版本。故
$$
        \sum_j\lambda_j\sqrt{K_{ij}U_{ij}}
                    \ge m_i(v)/v=\sum_j\lambda_j U_{ij}.
$$
按 $\lambda_i$ 加权后，积分 $d_i/u$ 即得 (5) 首式。

又由[混合源式 (4)](probe.md#混合二阶导数的平方根)，
$$
  |\sqrt{B_{ij}(v)}-\sqrt{2K_{ij}}|
       \le C\sqrt s\int_0^v\sqrt{d_i(u)}\,du=e_i,\qquad
        V^{-1}\sum_i e_i^2\le C v^2 s^2\delta/\epsilon .
$$
此处把源微分之和改按 $\lambda$ 加权，Cauchy 中 $\sum_j\lambda_j B_{ij}\le 2k_i$。于是可取
$E_{ij}=C[e_i^2 U_{ij}+D_{ij}(v)^2]$。用 $\sum_j U_{ij}\le 2s/\epsilon$ 及
$V^{-1}\sum D_{ij}\le Cs\delta/\epsilon^2$，得到 (5) 次式。

## 转角与远距下界

每段 $[4jr,4(j+1)r)$ 的中部取一个独立的公平零一值，最后一段与第一段按周期衔接。令 $\phi(i_1)$ 是等于这些值的层状函数，仅在距各界面 $4jr$ 至多 $w$ 内作线性插值。记 $b_e$ 为它在正向格边上的离散梯度，故只在第一方向出现，大小至多 $1/w$。记 $P_{YZ},P_{WZ}$ 为[逐路扣常量 (3)](slice.md#两个转动的差)中的两种转角代价，取除以体积后的平均
$$
          \mathcal W= V^{-1}\mathbb E_\phi
                             [P_{YZ}(b)-P_{WZ}(b)] .
$$
由整图的转角恒等式，
$$
          \mathcal W=\frac{v^2}{2V}\sum_{i,j}
            \lambda_i\lambda_j U_{ij}\,
                   \mathbb E_\phi |\phi(i_1)-\phi(j_1)|^2 .
$$
原场方向在两个平面之外，转动时不变。

若第一坐标周期位移的绝对值至少 $r$，按所有起点平移，至少 $cw/r$ 比例的点对同时在强场，并属于不同段。事实上每段的强场区间长度 $b_0\ge3r+4w-1$，两点都在强场的比例至少 $2b_0/(4r)-1$，同在一个强场段的比例至多 $(b_0-r)/(4r)$，取差即可。这些点对的期望平方差为 $1/2$。将 (5) 首式用于 $U\ge K/2-(\sqrt U-\sqrt K)^2$，用原图的立方对称，得到
$$
        \liminf_{P\to\infty}\mathcal W
                 \ge c v^2 (w/r) F(r)- C v^2 s\delta .              \tag{6}
$$

## 时间截断及带内两次标记

第三空间坐标作时间。对任一二进数
$$
                     s^{24/25}\le n\le s^{49/50}
$$
采用[两个时间帽](slice.md#只对一根时间轴开窗) $a,c$，对应时差权 $W_n$ 在 $|j|\le n$ 时等于一、处处介于零一之间。$\lambda,\phi$ 都不依赖时间，故层反射正性仍给 $YZ$ 的层角流自相关非负。去掉 $1-W_n$ 部分的这一项，余下远时差只须上估 $WZ$ 的层自相关。对每一条梯度边，端点在 $H$ 中。由[完全横向四腿比较 (4)](stiff.md#正场下的两类路径)，远处总费用至多
$$
        \frac C{w^2}\left[
               \frac wr\,s^2 n^{-3}
                 + v^2 s^3\delta/\epsilon^2\right]+o_P(1).
                                                                    \tag{7}
$$
这里角流乘积的每一项用两条跨层的 $U$ 的平方和控制。四腿证明使用留一空轴的比较，可在 $X,Y$ 的实背景下于 $W,Z$ 平面照用。也可用两荷源稳定性，取 $W+\mathrm i Z$，只要 $W,Z$ 是空轴即可。对 $K^2$ 部分，每行按[轴值求和 (7)](slice.md#各窗口的总和)在全格有 $\sum_{|x|_\infty>n} T(x)^2\le C s^2 n^{-3}$，原核的周期和收敛。第一端可选总量至多 $C(w/r)V$，误差则直接用 (5) 的全图和。

近时差和接触项合并。按[逐路线积分的极化](slice.md#只对一根时间轴开窗)，给定 $\phi$ 后，这部分除以体积为
$$
  \frac1{P^2\sum_j a(j)}
       \mathbb E\sum_{\gamma}
             \left(\int_\gamma a b\right)
             \left(\int_\gamma c b\right).
$$
此处只算两端都为 $Y$ 场腿的开路。真实 $X$ 场腿间的路在两种转动中完全相同，端色不同的路在转动后仍为零。对 $i,j\in H$，这些 $Y$ 开路普通边端访问数满足
$$
   \mathbb E\sum_\gamma n_i(\gamma)n_j(\gamma)
         \le C v^2 A^2
                   \sum_{|d|_1,|d'|_1\le1} U_{i+d,j+d'}.           \tag{8}
$$
事实上拆开两次标记后，在 $N\ge5$ 时应用[三个未来零向量](../anisotropy/null.md)，三个方向都在 $X,Y$ 的正交补内，故 $X$ 场只作实背景。给定两枚 $Y$ 场腿再求和，仍是两份 $m$，按 (4) 以 $C v A$ 上估。$H$ 的一层近邻在 (4) 中也符合相同上界，因为定义 $A$ 时多留了 $w$。同副本标记由[原来的处理](slice.md#两个转动的差)及有界场下的横向对角下界即可。当 $N=3,4$ 且无原场时只需[两块比较 (3)](stiff.md#正场下的两类路径)，此时在条件圆周中允许不齐次非负场。

## 在带内扣去常量

$u$ 表示 $a,c$ 中任一个。对一条 $Y$ 开路，用 $V_\gamma$ 表示它在 $H\cap\{|i_3|\le5n\}$ 的普通边端点列，保留重数。令 $B_\gamma$ 数同一区域内的两枚场腿。则
$$
   \left|\int_\gamma u b\right|^2
       \le \frac C{w^2}\left[
             n^2 B_\gamma
             +\sum_{i,j\in V_\gamma}
                   \min(1,|i-j|_\infty/n)^2\right].                \tag{9}
$$
这一步要让端点和重访都只在弱场带内计数。取 $j\in V_\gamma$，选择以 $j$ 为中心的半径 $n$ 截断 $\rho_j$，内半径 $n/2$ 上等于一，Lipschitz 常数 $2/n$。在积分中扣去
$$
              \rho_j(i)u(i_3)(\phi(i_1)-\phi(j_1))
$$
的逐边差。被扣势的模至多 $Cn/w$，且仅在 $H$ 和时间窗内可能非零。确实要使势非零，距 $j$ 的 $n$ 邻域必须接触一阶差非零处，故其全支撑的第一坐标距界面至多 $w+2n+2<2w$，取 $s$ 充分大即可。余下每步至多由点列中的端点 $i$ 支付
$C w^{-1}\min(1,|i-j|_\infty/n)$。这是因为在内半径内水平差严格抵消，竖直差只用到时间窗的斜率与 $\phi$ 的 Lipschitz 界。外半径及过渡带可按较远端点收费。按[逐路式 (5)](slice.md#每条路单独扣去常量)对点列作 Cauchy，再对 $j$ 平均，即得 (9)。若点列为空，积分已为零。

现在用两个平方之和的一半上估近时差的乘积。按 (4)，带内每点 $Y$ 场腿均数至多 $C v^2\epsilon A\le C v^2 A^2/s$。按 (8) 上估点列部分，两端时差至多 $10n$，把邻点偏移吸收到 $1+|i-j|_\infty$ 中。时间平移不变，故在归一式里对两端同时要求落在时间窗，只需保留时差限制，再以各起始层的平均代替第一层。由 (5) 首式将 $U$ 上估为 $2K+2(\sqrt U-\sqrt K)^2$，近处总和至多
$$
   \frac{C v^2 A^2}{w^2}\left[
        \frac wr\left(\frac{n^2}s+J_n\right)
                   + s\delta/\epsilon^2\right]+o_P(1),
   \qquad
   J_n=\sum_{|x_3|\le12n}
                 \min(1,(1+|x|_\infty)/n)^2 T(x).                   \tag{10}
$$
这里 $K$ 的首端仍只有 $C(w/r)V$ 个选择，其误差使用全图和。这个估计一致于 $\phi$。

## 求和与闭合

按[时间窗求和](slice.md#各窗口的总和)，$\sum_n J_n\le Cs$，求和取全部二进 $n\ge2$。原场的齐次性保证该文的反射证明适用。对此处所选的至少 $cL$ 个二进 $n$，(6) 与 (7)、(10) 分别给出同一个 $\mathcal W$ 的下界和上界。先送 $P\to\infty$，再对这些 $n$ 取平均，得
$$
 \begin{aligned}
 F(r)\le C\bigg[
  &\frac rw s\delta
   +\frac{A^2}{w^2}
      \left(\frac{s}{L}+\frac rw\frac{s\delta}{\epsilon^2}\right)\\
  &+\frac1{w^2}\left(
            v^{-2}s^2 s^{-72/25}
               +\frac rw\frac{s^3\delta}{\epsilon^2}\right)\bigg].
 \end{aligned}
$$
这里 $\sum_n n^2/s\le C s^{24/25}$。用 $w^2\asymp s^2/L$，$r/w\le\sqrt L$，$A\ge s^{99/100}$。第一行中 $s\delta=s^{23/25}$，括号内第二项至多 $s^{47/50}\sqrt L$。第二行在除以 $w^2$ 之前至多 $C s^{147/50}\sqrt L$。所有项因而都至多 $C A^2/s$。这就证明 (3)。

## 指数尾

增大常数，令 $a(r)=F(r)/s$，(3) 给
$$
       a(r)\le C_0\max\{a(\lfloor r/2\rfloor-5w)^2, s^{-1/50}\}.
$$
取 $r_0=B w$，$B\ge24$ 为充分大的固定整数。由[全温区二次矩 (1)](extent.md)，有 $C_0a(r_0)\le1/2$。递推 $r_{j+1}=2r_j+10w$，直到不超过 $s$ 的最后一项。则
$$
             C_0a(r_j)\le\max\{2^{-2^j},C_0^2 s^{-1/50}\}.
$$
这里 $2^j\le\sqrt L$，故充分大的 $s$ 上第二项更小。由单调性得到
$$
                      F(r)\le C s e^{-c r/w}
                                  \qquad(0\le r\le s).
$$
为延续到全部半径，在 $s/4$ 至 $s/2$ 间选一个立方壳，使[切面式 (3)](overlap.md#正场尺度)中第一步的行和系数至多 $C F(\lfloor s/4\rfloor)/s\le e^{-c' s/w}$。每次出壳改变中心至多 $s$，故可对 $F(r)$ 使用
$$
                 F(r)\le e^{-c' s/w} F(r-s) \qquad (r\ge s),
$$
按实数解释尾和。结合首段得到全部半径的指数尾。对指数率缩小固定倍作求和，再用加权 Cauchy 即得 (1)。有界 $s$ 由[原有尾界](extent.md)直接处理。

## 全尺度盒和

只须证 $N\ge5$ 且 $m_*=0$ 的情形。按[两背景的重叠 (4)](overlap.md#取零场和正场的几何平均)，
$$
           s\le N^{-1/2}\sum_x \sqrt{G(x)T(x)}.
$$
给定大半径 $R$，选正场使 $s=R\sqrt{\log R}$，由正场的连续性与零场不可和，此取法可行。于是 $D\asymp R$。用 (1) 的指数权并在另一边用反向指数权，由零场滑动红外界 $X_{aR}\le C a^2 X_R$ 对 $a\ge1$，得
$$
      s\le C\sqrt s
             \left(\sum_x e^{-c |x|_\infty/D}G(x)\right)^{1/2}
                   \le C'\sqrt{s X_R}.
$$
这给出 (2)。还可将 (1) 用在[任意铁磁外图的证明 (4)](extent.md#任意铁磁外图)中，将该处的 $s$ 改成 $\kappa R/\sqrt{\log R}$。此时 $R/D\asymp\kappa^{-1}\log R$，原来的指数余项仍由足够小的固定 $\kappa$ 吸收。故当 $N\ge5$ 且 $\beta\in\mathcal D_N$ 时，只在 $Q_R$ 内和原模型一致的任意有限铁磁外图仍有
$$
        \sum_{x\in Q_R}\langle s_o\cdot s_x\rangle
                           \ge c R/\sqrt{\log R}.
$$
