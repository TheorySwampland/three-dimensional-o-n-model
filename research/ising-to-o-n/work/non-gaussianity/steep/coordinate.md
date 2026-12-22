# 占用时间的随机坐标与真实过桥次数

**研究推导，待复核。** 三维临界球面模型，$3\le N<\infty$。在[谱平台](capacity.md)取 $G(x)=|x|_2^{-1}$，假定 W，另取某个 $1<\rho<3/2$ 的[二荷合格半径](../polar/moment.md)，沿[磁链](../tensor/apply.md#结论)的共同子列，记其一访系数为 $\alpha$。这包括上指数二前缀中的共同合格平台。记 $g_R=\langle z_0\bar z_{R e_1}\rangle$，$b_R^2=\langle z_0^2\bar z_{R e_1}^2\rangle$，$m_R=R^3 b_R$。用非负光滑紧支窗 $f$，以 $f(i/R)/(R^3\sqrt{g_R})$ 混合普通桥的每个磁端，未混合时桥的总质量为 $\langle z_i\bar z_j\rangle$。用 $\mathbb E_R$ 表这个正测度的积分。先在固定 $R$ 取充分大偶周期图，所有关于 $R$ 的上极限都含先取热力学上极限。

取两个不交的紧集 $A,B\subset\mathbb R^3$。将实际普通桥的步列限于 $A_R\cup B_R$，其中 $A_R=\{i:i/R\in A\}$，$B_R$ 同理，再将连续的同一侧压为一次。剩下的换侧数记为 $N_{A,B}$，两个方向都计，可以在换侧之间走出任意大盒。则
$$
 \boxed{\qquad
             \mathbb E_R N_{A,B}=o(m_R/R)=o(R).
        \qquad}                                                     \tag{1}
$$
同样可分别取两枚非负光滑紧支端窗，只须以其和作 $f$。用到 $m_R\lesssim R^2$ 时可直接由[预算 (2)](../twoplane/budget.md#包络和磁化率)在纪录上取得，或用 $b_R\lesssim g_R$ 及红外界。

更强地，给桥经过的每条格边按实际经过次数赋电导，忽略方向，保留所有重边。$A_R,B_R$ 间的有效电导 $\mathcal C_R$ 满足
$$
                   \mathbb E_R\mathcal C_R=o(m_R/R^2).              \tag{2}
$$
这里电导指两侧分别给零、一时边差平方和的下确界，未访问一侧时为零。以下通过真实占用时间构造试验电势。全程只需一至三访的渐近和有限图的局部度数界，不需要普通桥已有完整 Brownian 极限。

## 真时间与条件均时

在[球面配对](../tensor/cut.md#原格点恒等式)中保留整份零场边副本、配对与普通桥。点 $i$ 处有 $d_i$ 个配对，桥使用其中 $n_i$ 个。含首尾，零步桥用一个。按单纯形独立给出各点配对时间，写
$$
   T_i=\text{桥在 }i\text{ 的总时间},\qquad
   \bar T_i=\mathbb E[T_i\mid\text{配对图}]
                   =\frac{n_i}{N/2+d_i},\qquad
   \nu_R=\frac1{m_R}\sum_i T_i\delta_{i/R},\quad
   \bar\nu_R=\frac1{m_R}\sum_i\bar T_i\delta_{i/R}.
$$
对任意定阶 $p\ge0$ 有
$$
      \mathbb E_R (1+d_i)^p\bar T_i\le C_p\,\mathbb E_R T_i.        \tag{3}
$$
确实，在 $i$ 的每个桥接合处拆为前后两臂，第一臂染第一实色，第二臂染第二实色。若磁端为 $u,v$，这就是
$4\langle s_u^1 s_i^1 s_i^2 s_v^2\rangle$ 的实配对展开，见[一枚切口 (2)](../tensor/cut.md#原格点恒等式)。因两种标签必须分别接通，接回以后计数恰为 $n_i$，配对权比连同磁端系数恰给 $1/(N/2+d_i)$。插入后局部配对数只多一。给定所有自旋绝对值及每色每边的奇偶后，各色边数为截到指定奇偶的独立 Poisson 数，参数有界，故固定度数矩一致有界，见[移动实标签](../twoplane/current.md#移动单个实标签)。这证明 (3)，也包括 $u,v$ 落在 $i$ 的情形。

在每个定标紧集上，$\nu_R$ 的各固定阶矩一致有界，见[实际时间高阶界](../polar/moment.md)（也可用[分格](../offdiagonal/separate.md)）。由 Jensen，$\bar\nu_R$ 亦然。给定图后各点时间独立且 $T_i\le1$，故对固定紧支连续 $u$，
$$
 \mathbb E_R|\nu_R(u)-\bar\nu_R(u)|^2
            \le m_R^{-1}\mathbb E_R\nu_R(u^2)=o(1).
$$
因而在固定阶联合矩的极限中两份占用可以互换。这也适用于各位置的联合连续紧支测试，由乘积测试一致逼近即可。

## 三访的两层渐近

以下在紧集内读 $\bar\nu_R$ 的任意共同矩聚点，写为 $\mathbb E$ 下的 $\nu$。令 $p(x)=(G*f)(x)$，用 $M_j$ 表 $\mathbb E\nu^{\otimes j}$ 的密度。由[真实顺序 (3)–(5)](../tensor/color.md#保留访问次序)及[磁链 (2)–(3)](../tensor/apply.md#结论)，
$$
 \begin{aligned}
  M_1(x)&=\alpha p(x)^2,\\
  M_2(x,y)&=2\alpha^2 p(x)p(y)G(x-y),\\
  M_3(x,y,z)&=
    \alpha^3\!\!\sum_{(a,b,c)} p(a)G(a-b)G(b-c)p(c)
             +O\big(\operatorname{diam}\{x,y,z\}^{-2}\big).
 \end{aligned}                                                       \tag{4}
$$
和遍历六个排列。末式需要双侧误差。三色时三个中点次序各比磁链多同一数 $\delta$。上侧由所引 (5) 取最远一对，因 $K\le4\alpha^2 G^2$。下侧用真实次序非负，将离最短边的第三点放在次序中间，所连两边长度皆至少为直径的一半。该磁链项本身为 $O(\operatorname{diam}^{-2})$，故 $\delta$ 也有此下界。四色起没有这项误差。端窗可与标记窗交叠，固定阶全矩的积分及去对角可用[平滑张量的矩](../polar/uniform.md#平滑张量的矩)和[任意混色的磁链](../polar/all.md#恢复全部含磁腿的词)。真实时间的正矩用[分格去对角](../offdiagonal/separate.md)；分离标记间另外出现的带余图 $K$ 的正项也受同一张量全矩控制。

特别地，写 $r=|x-y|$，$s=|x-z|$。当 $0<r\le s/2$ 且 $s\le1$ 时，
$$
    M_3(x,y,z)=\frac{4\alpha^3 p(x)^2}{rs}
                          +O(s^{-2}+r^{-1}).                       \tag{5}
$$
这是因为六项中恰有四项使用短边，$p$ 在紧集上 Lipschitz。若 $r\asymp s$，用 $C(s^{-2}+s^{-1}|y-z|^{-1})$ 上界即可。

## 修正坐标

取光滑 $\chi$ 支于 $(1,2)$，非负且 $\int\chi(r)\,dr/r=1$。对 $j=1,\ldots,k$ 定义
$$
   K_j(z)=\frac{z}{|z|^2}\chi(2^j |z|),\qquad
   U_j(x)=\int K_j(x-y)\,d\nu(y),\qquad
   B_j(x)=D U_j(x).
$$
核在零附近置零。分部积分及球平均给
$$
             \int D K_j(z)\frac{dz}{|z|}
                        =\int\frac{zz^{\mathsf T}}{|z|^5}
                                  \chi(2^j|z|)\,dz
                        =\frac{4\pi}{3} I .
$$
令 $a=8\pi\alpha/3$。对任意固定有界盒 $D$ 有
$$
 \begin{aligned}
   \mathbb E\int_D\left|\frac1k\sum_{j=1}^k B_j-a I\right|^2d\nu
                                        &\le C_D/k,\\
   \mathbb E\int_D\left|\frac1k\sum_{j=1}^k U_j\right|^2d\nu
                                        &\le C_D/k^2 .
 \end{aligned}                                                       \tag{6}
$$
矩阵取 Frobenius 范数。逐项说明第一式。$B_j\,d\nu$ 的均值密度由 $M_2$ 给出，为 $a I M_1(x)+O(2^{-j})$。当 $j\ge l+2$，$B_j\otimes B_l\,d\nu$ 的均值密度由 (5) 给
$$
      a^2(I\otimes I)M_1(x)+O(2^{l-j}+2^{-l}).
$$
确实 $D K_j$ 的模为 $O(2^{2j})$，支撑体积为 $O(2^{-3j})$，两重积分的误差只须将 (5) 的误差乘 $O(2^{-j-l})$。当 $|j-l|\le1$，由同阶壳的可积上界，二阶密度为 $O(1)$。对两个下标求和并除以 $k^2$ 即得第一式。第二式中每个 $K_j$ 比导数界多出 $2^{-j}$，直接求绝对值即可。

取 $\phi\in C_c^\infty$ 在 $A$ 邻域为一，在 $B$ 邻域为零。将 $\phi$ 改为
$$
        H_k(x)=\phi(x)-\frac1{ak}\nabla\phi(x)\cdot\sum_{j=1}^k U_j(x).
$$
修正只出现在 $\phi$ 的梯度支撑内，故两侧边值保持不动。由 (6)，
$$
        \mathbb E\int|\nabla H_k|^2\,d\nu\le C_\phi/k .              \tag{7}
$$
在格点直接使用同一公式，将 $\nu$ 换成 $\bar\nu_R$，所得记为 $H_{k,R}$。对每个固定 $k$，(7) 是至多三阶的连续紧支测试，故 $\limsup_R\mathbb E_R\int|\nabla H_{k,R}|^2\,d\bar\nu_R\le C_\phi/k$。这一步不要求单个格点处的近对误差一致小。

## 回到实际格步

在支撑的固定增厚盒 $D$ 上取
$$
   L_{k,R}(x)=\sup_{|y-x|\le1/R}|\nabla H_{k,R}(y)| ,
$$
盒外取零，$R$ 充分大。对固定 $k$，$H_{k,R}$ 的任意定阶导数上确界至多为 $C_k(1+\bar\nu_R(D'))$，其中 $D'$ 再增厚两单位，故将 (7) 的梯度模换为 $L_{k,R}$ 不改变上极限。

换侧一次，实际步列上电势总变差至少一，且每点的出步不超过 $n_i$。于是
$$
 \begin{aligned}
   \frac R{m_R}\mathbb E_R N_{A,B}
    &\le \mathbb E_R\frac1{m_R}\sum_{i/R\in D}
                    (N/2+d_i)\bar T_i L_{k,R}(i/R)\\
    &\le C_D\left(\mathbb E_R\int L_{k,R}^2 d\bar\nu_R\right)^{1/2}.
 \end{aligned}
$$
最后一步用 (3) 和 Cauchy。先送 $R$，再送 $k$ 即得 (1)。同一变差界控制任何一族边副本互不相交的跨越，允许在同一顶点处重接。

为证 (2)，用 $H_{k,R}$ 的格点取值作试验电势。与上式相比，左侧改为 $(R^2/m_R)\mathbb E_R\mathcal C_R$，右侧和式中 $L_{k,R}$ 改为 $L_{k,R}^2$。这里用 (3) 的同一证明，保留截到奇偶的 Poisson 尾，有
$$
     \mathbb E_R(1+d_i)^2\mathbf1_{\{d_i>M\}}\bar T_i
              \le C e^{-c M\log M}\mathbb E_R T_i
                         \qquad (M\ge2).
$$
另一方面，直接用核的一阶导数上界及 $\bar\nu_R(D')$ 的五阶矩，有
$$
        \limsup_R\mathbb E_R\int L_{k,R}^4 d\bar\nu_R
                                                   \le C 2^{8k}.
$$
因此按 $d_i\le M$ 及其补集分开，前者用 (7)，后者用 Cauchy，给
$$
    \limsup_R\frac{R^2}{m_R}\mathbb E_R\mathcal C_R
            \le C(1+M)/k+C 2^{4k}e^{-c M\log M/2}.
$$
取 $M=k/\sqrt{\log k}$ 并送 $k\to\infty$ 得 (2)。

## 极限占用上的向量流

几乎处处，若向量测度 $V=u\nu$ 有局部平方可积的密度 $u$，而其分布散度是局部有限有号测度，则 $V=0$。这里允许看了整份极限占用以后任取这样的 $u$。确实取光滑截断 $\eta$，将 $\phi$ 换成在其支撑附近恰等于 $x_i$ 的光滑紧支函数。由 (6)–(7)，沿 $k=2^n$ 几乎处处，$H_k-\phi\to0$、$\nabla H_k\to0$ 于 $L^2(\nu)$。还需给散度积分使用的局部一致收敛。

这个一致性可由 (4) 得到。任意边长 $r\le1$ 的小格 $C$ 在固定紧集内有 $\mathbb E\nu(C)^3\lesssim r^7$。将三枚标签都放入 $C$，两条牛顿核的积分即有此界，直径负二次方一样可积。取 $0<\epsilon<1/3$，二进格并集界和 Borel–Cantelli 给出几乎处处在每个有界盒内
$$
                      \sup_x\nu(B(x,r))\le C(\nu)r^{1+\epsilon}
                           \qquad(0<r<1).
$$
故 $\|U_j\|_\infty\lesssim_\nu 2^{-j\epsilon}$ 在每个紧集成立，$H_k\to\phi$ 局部一致。由分部积分
$$
     \int \eta\,u_i\,d\nu
       =\lim_{n\to\infty}\int\eta\,u\cdot\nabla(\phi-H_{2^n})\,d\nu=0.
$$
只需在整数盒上各取三份坐标窗和共同满测集，遂得断言。

(1) 在此给的是相对于 $m_R/R$ 的小量。论证中 $k$ 固定后才送格距趋零，未给 $k$ 随 $R$ 增长时的格点误差，也没有由此得到 $R^{1-c}$ 或[切口筛选](../twoplane/cut.md)的严格预算余量。
