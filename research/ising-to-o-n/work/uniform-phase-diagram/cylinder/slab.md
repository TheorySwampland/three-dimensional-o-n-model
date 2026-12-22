# 从体化学势到平板和中性剩余力

取三维零场最近邻单位球面模型，$\beta>0$ 固定。用一个内部平面记荷。沿用[体荷能量](../../continuity/density-energy.md)的 $E_B(q),g$，横截面 $B$ 的面积为 $M$，令
$$
       g_B(\mu)=M^{-1}\sup_{q\in\mathbb Z}(\mu q-E_B(q)).
$$
对[转移核](junction.md) $K$，$\lambda_0,\psi_0$ 是首值和正的单位首向量。$\boldsymbol e_\theta$ 表示全层沿平面内角 $\theta$ 对齐。定义
$$
 \begin{aligned}
   Z_{n,B}(\theta)&=K^n(\boldsymbol e_0,\boldsymbol e_\theta),&
   t_n(B)&=-(\log Z_{n,B})''(0),\\
   F_{n,B}(a)&=\log\frac{Z_{n,B}(-\mathrm i a)}{Z_{n,B}(0)},&
   D_{n,B}&=\log\frac{Z_{n,B}(0)}{\lambda_0^n\psi_0(\boldsymbol e_0)^2}.
 \end{aligned}
$$
$n$ 数层间步数。取自由或周期侧壁的正方形，固定 $n$ 再送边长趋于无穷。将 $t_n,F_{n,B},D_{n,B}$ 各除以 $M$ 后的极限分别记为 $s_n,F_n,d_n$。以下为研究推导，待复核。

## 结论

对 $2\le N\le4$，上述极限均存在，不依赖所述两种侧壁。令 $\Pi_n=d_n-d_{n+1}$，取 $n\ge2$。有
$$
 \boxed{\begin{aligned}
  \lim_{n\to\infty} n s_n&=\inf_{n\ge1} n s_n=\rho_*,\\
  g(\mu)=O(|\mu|^3)\quad(\mu\to0)
    &\ \Longleftrightarrow\ \sup_n n^2s_n<\infty\\
    &\ \Longleftrightarrow\ \rho_*=0\ \text{且}\ \sup_n n^3\Pi_n<\infty .
 \end{aligned}}                                                       \tag{1}
$$
$\rho_*$ 是[体刚度](../../continuity/pressure-reverse.md)。《[平板刚度](../../large-charge/slab.md)》已处理 $N=2$。这里把中性判据带到三、四分量，并将[有限柱大荷充分条件](../../ising-ii/vector.md#三四分量的大荷充分条件)中的截面上确界换成体极限，所得先是无限平板的结论。[环带逐行比较](row.md)再把它送回有限周期图。并未使用普通边耦合单调性。

## 一　任意有限分量的端角上界

对 $2\le N<\infty$ 和任意有限连通横图，
$$
       \boxed{\quad \tfrac12 a^2 t_n(B)\le F_{n,B}(a)
                   \le (\cosh a-1)t_n(B),\qquad a\in\mathbb R .\quad} \tag{2}
$$
下界给定平面外坐标，用[条件圆周比较](../../continuity/density-energy.md#二与齐次磁场的联合凸性)再用 Jensen。两端取平面内固定值，在圆周图中可接至同一外点，偏移放在端边上。实角零点处每个条件一阶导数均为零，二阶项直接平均。

上界用[两个方向的乘积 (2)](chord.md#二两个球面方向的核)。先以两组有限正源代替固定层，对所有分量一起作稳定逼近，得到
$$
       \frac{Z_{n,B}(-\mathrm i z)}{Z_{n,B}(0)}
         =\lim\prod_j[1+p_j(\cosh z-1)],\qquad
             0\le p_j\le\tfrac12,\quad \sum_j p_j\to t_n(B).
$$
有限场时在复紧集上一致。送场强到无穷前，先对实端角把角差移到内部时间键，所得恒等式整解析，故对复角仍成立。此时单点归一化场集中，内部因子在每个复紧集上一致有界，故可取对角逼近。逐项用 $\log(1+x)\le x$ 得 (2)。这一步避开了对随机条件曲率取指数矩。

固定 $n$ 时，实角的 $\log Z_{n,B}(\theta)/M$ 有与侧壁无关的极限，因横向平铺每条切边至多付 $\beta(n+1)$。均摊角差给 $0\le t_n(B)/M\le\beta/n$。上述乘积在 $|\operatorname{Im}z|<\pi$ 可取零点处为零的对数，每项在紧集上模至多 $C p_j$，在 $|z|\le1$ 上至多 $C p_j|z|^2$。除以面积后由正规族和虚轴上的唯一性得 $F_n,s_n$ 存在，且 $|F_n(z)|\le C s_n|z|^2$ 于单位圆盘。至此仍允许所有有限 $N\ge2$。

## 二　固定中层和真空项

以下取 $2\le N\le4$。由[三、四分量的正源比较 (1)、(2)](../../ising-ii/vector.md)或[圆周比较](../../large-charge/slab.md#固定中间层与极限)，
$$
 \begin{gathered}
    0\le D_{k,B}\le 2\log(2)\,t_k(B),\qquad k\ge2,\\
    t_{n+l}(B)\le u^2 t_n(B)+(1-u)^2 t_l(B),\qquad u\in\mathbb R,\\
    F_{n+l,B}(a+b)\le F_{n,B}(a)+F_{l,B}(b).
 \end{gathered}                                                       \tag{3}
$$
第一式正是真空柱两层全固定的混合压强界。后两式分别给中层加角速度 $u$ 的场，或把两段偏移放在时间键上后加实场，最后使中层全部对齐。更一般地，取时间周期 $jn$ 的环面，每步给纯虚偏移 $-\mathrm i\mu$。把所有 $n$ 的倍数层加场固定，增压只增不减，固定后分成 $j$ 段。除以体积令 $j\to\infty$，再配合[按荷取谱范数](../../ising-ii/vector.md#三四分量的大荷充分条件)，有
$$
 \boxed{\begin{aligned}
      g_B(\mu)&\le F_{n,B}(n\mu)/(nM),\\
      F_{n,B}(a)&\le D_{k,B}-D_{n,B}
               +(n-k)M g_B(a/(n-k)),\qquad 2\le k<n .
 \end{aligned}}                                                       \tag{4}
$$
谱比较只在同一截面上进行。第二行中各荷角系数从 $k$ 到 $n$ 至多乘 $(\lambda_0 e^{-E_B(q)})^{n-k}$。

对固定 $n<l$，$(D_{n,B}-D_{l,B})/M$ 的极限由实角平铺和体压强 $p=\lim M^{-1}\log\lambda_0$ 给出。(3) 界住余项 $D_{l,B}/M\le C\beta/l$，故 $d_n$ 存在且趋零。$D_{n,B}$ 是 $[0,1]$ 上正谱矩的对数，故 $\Pi_n$ 非负递减，
$$
     d_n=\sum_{j\ge n}\Pi_j,\qquad
     \Pi_n=p+\lim_{B}\frac1M\log\frac{Z_{n,B}(0)}{Z_{n+1,B}(0)}.
$$
用角平均后的零荷系数代替 $Z_{n,B}(0)$，该极限不变。实际上乘积式在 $|\theta|\le(1+t_n(B))^{-1/2}$ 给出实角比至少 $1/2$，且全部实角比在 $[0,1]$，故平均损失的对数为 $O(\log(2+M))$。

## 三　体极限和剩余力

取 (2)–(4) 的面积极限。由 $g=\lim_B g_B$ 和[二次系数恒等式 (1)](../../continuity/pressure-reverse.md)，$\rho_*\le n s_n$。反向令 $k=\lfloor\epsilon n\rfloor$，$0<\epsilon<1$，固定 $a>0$，则
$$
       n s_n\le\frac{4\log(2)\beta n}{k a^2}
           +\frac n{n-k}\frac{2g(a/(n-k))}{(a/(n-k))^2}.
$$
依次令 $n\to\infty$、$a\to\infty$、$\epsilon\downarrow0$，得 (1) 首行。若 $g$ 有三次上界，取 $a=8,k=\lfloor n/2\rfloor$，由 (3)–(4) 得 $s_n\le C/n^2+(\log 2)s_k/16$，从 $9\log(2)/16<1$ 得 $n^2s_n$ 有界。反向取 $n\asymp1/|\mu|$ 用 (2)、(4) 首行即可。

若 $n^2s_n$ 有界，则 $d_n=O(n^{-2})$，由 $\Pi_n$ 递减得 $n^3\Pi_n$ 有界。反向可直接用[平板的二进比较 (7)–(10)](../../large-charge/slab.md#二进比较中的常数项)。说明其输入。该处 $H_n(z)=2nF_n(z)/z^2$，$B_n(z)=n[H_n(z)-H_{2n}(2z)]$。实轴上 $B_n\ge0$ 由 (3) 得，圆盘界由第一节得。对固定实 $\mu$，$d_l+F_l(l\mu)$ 关于整数 $l\ge2$ 凸，因取极限前相应分子是正系数乘 $(\lambda_{q,j} e^{q\mu})^l$ 的和，$\lambda_{q,j}$ 是转移在荷 $q$ 中的本征值。故 $Y=\sup_n n^3\Pi_n<\infty$ 时，该处的凸插值、解析估计和望远镜求和原样给出二进 $n$ 上 $0\le n s_n-\rho_*\le C_{\beta,Y}\log^4(2n)/n$。若 $\rho_*=0$，由 (3) 取 $u=1$ 知 $s_n$ 递减，于是全部 $x_n=n^2s_n=O(\log^4(2n))$。最后取 $k=\lfloor n/2\rfloor,\mu=1/(64n)$，在 (4) 次行代 $a=(n-k)\mu$，首行代长度 $64n$。按[中性力 (5)](../../large-charge/force.md#一次跨尺度比较)，$x_n\le C Y+x_{64n}/4$。迭代后余项趋零，完成 (1)。
