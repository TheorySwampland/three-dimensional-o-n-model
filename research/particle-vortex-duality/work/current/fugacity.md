# 物理恒源零平台不能超过连续大荷的单位谱底

**研究定理，推导待复核。** 原齐次 GG，按[物理恒源的记号](../insertion/burden.md#结论)写
$$
       G_N(t,H)=\epsilon^{-3}p_{N,t}(\epsilon H),
         \qquad p_{N,t}(h)=
           \lim_{n\to\infty}n^{-3}\log\mathbb E_0 e^{nh\cdot K}.
$$
这里 $\epsilon=d5^{-N}$，$n$ 为最细格步边长，$K$ 为真实整数周期。固定的物理电荷和共同反项、每个格距先送体积的约定都不变。以下只写轴向物理源 $H e_0$，$e_0$ 为任选的时间轴。

## 结论

取 $t_N$ 在实紧段，每层用任一单侧真空。沿一条[逐点定标后联合收敛](puncture.md#同一份原格族)的细化列，令 $S_b(L)$ 为荷 $b,-b$ 相隔正物理时间 $L$ 的连续二点，$m_b$ 为相应[连续点词的谱底](visible.md#点词与谱底)。有
$$
  \boxed{\quad H\ge0,\qquad
        H>\inf_{b\ge1}m_b/b
       \quad\Longrightarrow\quad
          \liminf_N G_N(t_N,H e_0)>0 .
       \quad}                                                       \tag{1}
$$
若沿列 $G_N(t_N,\cdot)$ 有局部一致极限 $G$，令 $h(G)=\max\{H\ge0:G(H e_0)=0\}$，则
$$
  \boxed{\qquad
     \limsup_N \frac{h_{*,N}(t_N)}{\epsilon}
             \le h(G)
             \le \inf_{b\ge1}\frac{m_b}{b}
                   =\lim_{b\to\infty}\frac{m_b}b .
         \qquad}                                                    \tag{2}
$$
第一步由非负压强的局部一致收敛及沿轴凸性，最后一步由[连续谱加法](../mass/addition.md#结论)。中间一步是本页的内容。在[定层公式](chemical.md#两个热端点和全部中间态)里，固定非零压力即足以超出该层平台。这里要排除正压力在去格距时变为零，所以只比较层内谱底还不够。式 (2) 没有断言三个端点相等。

证明先在一张时间片上选正密度的一批相隔足够远的位置。对所选位置的**所有子集**插入相同的单极对，按活度求和。上界来自时间反射，短时间一端用逐点重标后的上界，接近整周的一端只用恒源压强。下界要让每一对在固定物理时距的贡献看得见。为此在原格真空中先对单对所在盒的内部条件平均，去掉指数小概率上的自能损失。

## 一对点荷的内部条件平均

取 $b\ge1$ 固定。$r$ 为格步间隔，$\epsilon r\to L>0$。记 $q=b(\delta_x-\delta_{x+r e_0})$，以 $s$ 表带 $b$ 单位沿时间正向直走 $r$ 步的整数表。用[点乘子](../match/plateau.md#结论)定义原格真空中的局部正函数
$$
        O_q=\mathcal Z_{b,N}^2
             \exp\{-(s,X)/c-\|s\|^2/(2c)\},
              \qquad c=e^2\epsilon/(4\pi^2).
$$
$\partial X=0$，$X=*F/(2\pi)$。期望即 $\mathcal Z_{b,N}^2 z_{N,n}(q)$，$z_{N,n}$ 为同一有限环面的带荷配分比。选取一只固定大小的物理盒 $B$，包含两点、路径及下述外圈。令
$$
              W_B=\mathbb E_0[O_q\mid\text{盒外原格变量}].
$$
按原积分的有限作用范围，$W_B$ 只用胞壁邻域。给定任意 $0<\eta<1$，可将盒取足，再取常数 $M<\infty$，使所有充分细层和各层充分大共同容许偶环面有
$$
            \boxed{\quad
       \mathbb E_0\min(W_B,M)\ge(1-\eta)\mathcal Z_{b,N}^2 z_{N,n}(q).
                \quad}                                             \tag{3}
$$
$M$ 可依赖 $L,b,\eta$；在此处 $L$ 还只是一个固定正数。

**证明。** 对整对 $q$ 取[保留盒外读数的条件比较 (4)](../convex/thermal.md#带保留测试的条件比较)。将连接两点的直线、比较所需的格管、辅助壳及余量放在盒内。对任意 $[0,1]$ 值盒外读数 $A$，原格路径移位不改动 $A$，故
$$
        \mathbb E_0 W_B A=\mathbb E_0 O_q A
           =\mathcal Z_{b,N}^2 z_{N,n}(q)\,\mathbb E_q A .
$$
所引公式的无源乘子与此处的乘子比值在常数之间，因为 $L>0$ 固定，两点始终分离，见[有限部分](../lattice/fusion.md#逐点常数和全表公式)。在固定层先送体积时，周期与无限格 Coulomb 能的区别消失。
在该公式中，固定停止高度 $k$ 以后，$G_k$ 上的 $A_k(q)e^{-D_k^A}$ 一致有界，因[固定高度的常数](../convex/merge.md#固定高度的确定系数)和有限终点小表。正边缘舍去标记后，[保留的外部权](../convex/period.md#在辅助环面上保留边界)的积分至多为 $\mathbb E_0 A$。故有
$$
   \mathbb E_0 W_B A\le C_k \mathbb E_0 A+C\delta_k+o_{n\to\infty}(1),
                             \qquad\delta_k\to0 .
$$
取 $A=\mathbf1_{W_B>C_k}$ 就给 $\mathbb E_0(W_B-C_k)_+$ 的上界。这步只用**一只**盒。$\mathbb E_0 W_B$ 有固定正下界，先令 $k$ 足够大，再取 $M=C_k$ 即得 (3)。并未声称 $O_q$ 本身有一致可积性。

## 在外段保留一份周期截断

取 $n$ 为共同容许边长，取一张对偶时间片，横向以物理格步 $D$ 取正方网，$D$ 为 $d$ 的大整数倍，足以使每个所选位置的盒 $B$ 及有限作用的边带互不相交。取 $n\epsilon$ 为 $D$ 的倍数，网点数为
$$
                       P_n=(n\epsilon/D)^2 .
$$
取格步 $\ell=d/\epsilon=5^N$，令 $r>\ell$ 也为奇数，$\epsilon r\to L>d$。相应每个位置的第一点在初始片上，第二点在 $r$ 步后。取网点的任一子集 $S$，$j=|S|$，总传输荷为 $m=bj$。

对 $0<u<n$，以 $C_{S,n}(u)$ 表这两张相距 $u$ 格步的点荷阵列配分。除无荷无源真空配分，另乘 $\mathcal Z_{b,N}^{2j}$，再限制**外段**的时间截面磁通 $K_{\rm out}$ 满足 $|K_{\rm out}|\le n^{3/2}$。外段从反荷片到第一片，取时间正向。内段的磁通为 $K_{\rm out}+m$。直接由路径移位有
$$
      C_{S,n}(r)=
             \mathbb E_0\left[ \mathbf1_{\mathcal T}
                                        \prod_{i\in S}O_{q_i}\right],
         \qquad \mathcal T=\{|K_0|\le n^{3/2}\}.
                                                                    \tag{4}
$$
各直路不重叠，$K_0$ 在这里是无荷真空的时间周期。由[谐和高斯界](../diagonal/winding.md#有限格结论)，每个固定层 $\Pr_0(\mathcal T)\to1$。该截断只为下一步保留净传输量。

在奇数 $u$ 的网格上，$C_{S,n}(u)$ 对数凸。对 $3\le u\le n-3$ 取原站点时间镜面及其对跖面。一面在内段，另一面在外段。两片点荷离第一面的距离分别取 $u/2-1,u/2+1$，都是正半奇格。复制一侧得 $u-2$，复制另一侧得 $u+2$。每侧只含一片点荷，复制后取反荷。外段的截面磁通就在第二张镜面上读，时间分量反射不变，指标可在共同积分中保留。由[带荷条件分解](../lattice/slice.md#正时间反射空间)，Cauchy–Schwarz 即给所述对数凸性。
取 $n>2r$，置 $\theta=(r-\ell)/(n-2\ell)$，于是
$$
 C_{S,n}(r)\le C_{S,n}(\ell)^{1-\theta}
                            C_{S,n}(n-\ell)^\theta .               \tag{5}
$$

短端直接撤去截断。格步 $\ell$ 为奇数，平移 $d$ 宽的格胞使全部点位于各自胞中心，互不共胞。由[棋盘式 (3)](../bound/chess.md#带实面源的棋盘)及[居中单荷的界 (3)](../bound/sandwich.md#一个格板的反复拼接)，有
$$
                    C_{S,n}(\ell)\le C_b^j ,
                          \qquad C_b\ge1 .                          \tag{6}
$$
$C_b$ 在所用质量紧段一致，与 $L,D,j,n,N$ 无关。确实棋盘的每枚非空胞只需单一居中荷的反射复制根号，故只需一对符号的共同体积门槛。这样即使 $j$ 与环面面积同阶仍可用。

长端改读成外段的负向短路。用 $s'$ 表由反荷片沿外段走 $\ell$ 步，每条带 $-b$ 的整数表。其余的长段磁通正是作路径移位以前的无荷真空周期 $K_0$。故
$$
  C_{S,n}(n-\ell)=
   \mathcal Z_{b,N}^{2j}
     \mathbb E_0\left[
        \mathbf1_{|K_0-m|\le n^{3/2}}
                       e^{-(s',X)/c-\|s'\|^2/(2c)}\right],
                          \qquad\|s'\|^2=b^2j\ell .
$$
固定 $0<\alpha<1$，用 Hölder、[无偏真空次高斯界](../lattice/maxwell.md#定理二分出-coulomb-自能)与指数 Markov。记 $h=\epsilon H$，
$$
  \log C_{S,n}(n-\ell)
      \le C_{N,b,\alpha} j
           +\alpha\left[
                n^3 p_{N,n,t_N}(h e_0)-nh(m-n^{3/2})\right] .       \tag{7}
$$
$p_{N,n,t_N}$ 用有限周期，分母仍为无荷无源配分。式 (7) 的第一项允许随格距发散，因为先固定层送 $n$。将 (6)–(7) 代入 (5)，$j\le P_n$，得
$$
   C_{S,n}(r)e^{\alpha h b(r-\ell)j}
     \le C_b^j \exp\left\{
          \alpha(r-\ell)n^2 p_{N,t_N}(h e_0)+o_N(n^2)\right\}.       \tag{8}
$$
此处 $o_N(n^2)/n^2\to0$ 指固定 $N$ 先送 $n\to\infty$，对 $S$ 一致。确实第一项乘 $\theta$ 仅为 $O_N(n)$，周期截断的损失为 $O_N(n^{3/2})$。截断若只达到面积阶就不能这样舍去。

## 按活度求和

固定 $x>0$，按 $x^j$ 对 (8) 求和。右边至多
$$
         (1+xC_b)^{P_n}
                  \exp\{\alpha(r-\ell)n^2p_{N,t_N}(h e_0)
                                                 +o_N(n^2)\}.
$$
左边由 (4)，令 $a=x e^{\alpha h b(r-\ell)}$，恰为
$$
    \mathbb E_0\mathbf1_{\mathcal T}
                         \prod_{i=1}^{P_n}(1+a O_{q_i})
       =\mathbb E_0\mathbf1_{\mathcal T}
                         \prod_{i=1}^{P_n}(1+a W_{B_i}) .
$$
对于所有充分大的 $n$，$\mathcal T$ 可在远离全部 $B_i$ 的同一张时间片上读取。给定这些盒的共同外部，因边带互离，各盒的原格条件积分严格独立。闭性按三胞逐个检查，保留全部周期，没有加入另外一个约束。故后一等式成立。把 $W_{B_i}$ 截到 $M$ 只减小左边，以条件概率 $\mathbb P_0(\cdot\mid\mathcal T)$ 作 Jensen。取对数除以 $P_n$ 得下界
$$
     P_n^{-1}\log\Pr_0(\mathcal T)
              +\mathbb E_0[\log(1+a\min(W_B,M))\mid\mathcal T] .
$$
这里只用了平移。$\log(1+a v)$ 在 $0\le v\le M$ 上不低于 $v\log(1+aM)/M$，又 $\min(W_B,M)$ 有界，故送 $n$ 后去掉条件。记 $L_N=\epsilon r$，由 (3) 及 $P_n=(n\epsilon/D)^2$ 得
$$
  \begin{aligned}
   &(1-\eta) S_{b,N}(L_N)
            \frac{\log(1+x M e^{\alpha H b(L_N-d)})}{M}\\
   &\qquad\le \log(1+x C_b)
                        +\alpha (L_N-d)D^2 G_N(t_N,H e_0).
  \end{aligned}                                                     \tag{9}
$$
先对固定层取共同容许周期的聚点，$S_{b,N}$ 表该聚点上的定标二点。两份层单侧值可在该层从相应一侧用层唯一点逼近。所有比较常数都可在略放大的质量紧段上选，$G_N$ 对质量连续，故 (9) 对两端也成立。让 $\alpha\uparrow1$，此时已没有 $C_{N,b,\alpha}$。

若 (1) 所述下极限为零，取使 $G_N(t_N,H e_0)\to0$ 的子列。依次在 (9) 中送格距、$x\downarrow0$（两边先除 $x$）、$\eta\downarrow0$。$M,D$ 均可依赖 $L,\eta$，这些常数在取 $x$ 的右导数前都已固定。得到
$$
                       S_b(L)\le C_b e^{-H b (L-d)}
                                    \qquad(L>d).                   \tag{10}
$$
因 $C_b$ 不随 $L$ 变化，送 $L\to\infty$ 即得 $m_b\ge H b$。这对每个固定 $b$ 都成立，证明 (1)–(2)。具体地，若 $m_b<H b$，先取足够大的有限 $L$ 使 (10) 失效，再选足够小但固定的 $\eta,x$，(9) 即给正的压力下界。没有要求 $D$ 或 $M$ 在 $L\to\infty$ 后有任何增长界。

本页只用通常的无限体积分离二点，并未假设存在固定物理边长先去格距的单极环面理论。也未对含恒源的真空假设有适合点乘子的统一估计。
