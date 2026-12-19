# 移位后的两份计数与串接的圈

沿用[双层图](README.md)的 $u,v,D$。给每个竖边的 Boltzmann 权乘上 $e^{h_i}$，所得配分函数记为 $\widetilde Z$，这不改变任何归一化读数。把水平耦合和竖边耦合视为独立形式变量，两层水平镜像边仍共用同一变量。以 $[G]_{M,l}$ 表示 $\widetilde Z^2 G$ 中的指定系数，$M$ 是水平带标号副本的折叠多重图，$l$ 是逐点竖次数。系数基底可以取[奇 Walsh 和](README.md#竖次数四的反例)所用的基底，也可逐项乘所有读数共用的正常数。记
$$
 \mathcal U=[(u+v)^2]_{M,l},\qquad
 \mathcal T=[u^2-v^2]_{M,l},\qquad
 \mathcal D=[D]_{M,l}.
$$

## 判据和结论

三个系数非负。以下是一个充分条件
$$
 \boxed{\quad \mathcal D^2\le\mathcal U\mathcal T .\quad}                    \tag{1}
$$
若对所有 $M,l$ 成立，则逐项开根再求和用 Cauchy–Schwarz，得到
$$
 D^2\le (u+v)^3(u-v)\le2(u^4-v^4).
$$
这是[长接线放大](../../ising-i/injection/amplification.md)中的常数一判据。

本页证明 (1) 对如下 $M$ 和任意 $l$ 成立。存在 $s_0=a,s_1,\ldots,s_n=c$，每一对 $s_{j-1},s_j$ 之间有两条内部不交的简单路径，所有路径除规定的端点外互不相交。每节可以是恰两条平行的带标号边。删除所有这些路径的边后，余图每个连通分量至多经过路径并集的一个点。余图允许任意重数与圈。另有与路径并集不交的连通分量也无妨。

这个结论适用于**带标号的实际重图**。普通底图上的一个圈，展开成任意多个副本后未必仍在此类中。因此本页并未对整个底图的 Gibbs 和证明充分条件。

## 双份折叠与悬挂图

取两个独立的双层系统，编号 $\nu=1,2$。各自在每个顶点用角 $\psi_\nu+\varphi_\nu,\psi_\nu-\varphi_\nu$ 表示左右两层，两个角变量 $\psi_\nu,\varphi_\nu$ 独立取均匀 Haar 概率。写
$$
 n_\nu=(\cos\psi_\nu,\sin\psi_\nu),\quad
 X_\nu=\cos\varphi_\nu\, n_\nu,\quad Y_\nu=\sin\varphi_\nu\,n_\nu,\quad
 x=\cos^2\varphi_1,\quad y=\cos^2\varphi_2 .
$$
每个带标号水平边 $i,j$ 贡献
$$
 \sum_{\nu=1,2}\big(X_\nu(i)\cdot X_\nu(j)+Y_\nu(i)\cdot Y_\nu(j)\big),
$$
每次竖标记在所在点贡献 $x+y$。省略的常数均相同，因原来两层水平边指数之和是上述内积乘 $2J_{ij}$，竖边移位后的两份指数之和为 $2h_i(x+y)$。

三个系数的额外因子分别为
$$
\begin{aligned}
 &4(X_1(a)\cdot X_1(c))(X_2(a)\cdot X_2(c)),\\
 &4(X_1(a)\cdot X_1(c))(Y_2(a)\cdot Y_2(c)),\\
 &8(\cos\varphi_1\sin\varphi_1)(a)(\cos\varphi_1\sin\varphi_1)(c).
\end{aligned}                                                               \tag{2}
$$
第一、二行用 $u+v=2\langle X_1(a)\cdot X_1(c)\rangle$，$u-v=2\langle Y_1(a)\cdot Y_1(c)\rangle$。第三行用 $D=2\langle\sin(2\varphi_1(a))\sin(2\varphi_1(c))\rangle$。展开实坐标后，各角上正余弦幂乘积的积分非负，故所述非负性一般成立。

只在一点 $w$ 接入路径并集的余图，积掉内部点后，在 $w$ 给出一个关于 $x,y$ 的对称多项式 $P_w$，各系数非负。确实固定每份水平副本所选的 $\nu$，它分别在 $\psi_\nu$ 与 $\varphi_\nu$ 贡献普通二维内积。竖标记展开给某一 $\varphi_\nu$ 添两根余弦腿，即两根对固定单位向量 $(1,0)$ 的内积。除 $w$ 外逐个点作球面矩配对，度数 $2k$ 的每种配对权均为 $1/(2^k k!)$。每个闭圈给二，每条链的两端给内积。$\psi_\nu$ 只有回到 $w$ 的链，贡献一。$\varphi_\nu$ 的非平凡项都来自 $w$ 到固定向量的链，条数必为偶数，因为固定腿总数偶数。故角度剩下的量是 $x,y$ 的非负系数单项式，最后求和对交换两个编号对称。把 $w$ 本身的 $(x+y)^{l_w}$ 一同计入 $P_w$ 即可。未触及路径并集的分量只给共同非负因子。

## 单条路径与关节点

先积去两条简单路径的内部二价点。对每个这样的点 $w$，由 $n_\nu$ 对称性及 $\varphi_\nu$ 奇偶性，只能让两条边使用相同的编号及相同的 $X$ 或 $Y$。收缩后给 $X$ 的权为 $\frac12 E[xP_w(x,y)]$，给 $Y$ 的权为 $\frac12 E[(1-x)P_w(x,y)]$，其中 $E$ 表示 $x,y$ 独立反正弦律。后者至多为前者，因为对固定 $y$，$P_w$ 关于 $x$ 不减且 $E x=1/2$。故删去路径内部点后，该路径连接的两端 $s,s'$ 上，忽略共同正因子所得核为
$$
 \sum_\nu \big(X_\nu(s)\cdot X_\nu(s')+
      t Y_\nu(s)\cdot Y_\nu(s')\big),\qquad 0\le t\le1 .
$$
若共同因子为零，则三系数均为零。记第 $j$ 节两路的参数为 $t_j,t'_j$，置 $r_j=(t_j+t'_j)/2$。

在任意一节上，按左边所有点乘积中的 $X_\nu,Y_\nu$ 分别作奇偶计数。对每个角 $\varphi_\nu$，其余的 $P$ 全为偶次，故 (2) 的外腿确定两条路径应有的标记。第一项必须分别为 $X_1,X_2$，第二项必须为 $X_1,Y_2$，第三项必须为 $X_1,Y_1$。因此第一项每节有两种选择，后两项每节给 $2r_j$。

关节点 $s$ 记
$$
 A_s=E[xyP_s],\quad B_s=E[x(1-y)P_s],\quad C_s=E[x(1-x)P_s].
$$
在 $\mathcal U,\mathcal T$ 中，两个编号的 $n_\nu$ 各沿 $n$ 节作内积，再以 (2) 的端点内积闭合，各给 $2^{-n}$。在 $\mathcal D$ 中是同一编号每节的内积平方，从首点依次向后积分共给 $2^{-n}$。故除去同一个正因子，有
$$
\begin{aligned}
 \mathcal U&=4\, 2^n4^{-n}\prod_s A_s,\\
 \mathcal T&=4\, 2^n4^{-n}\prod_s B_s\prod_j r_j,\\
 \mathcal D&=8\, 2^n2^{-n}\prod_s C_s\prod_j r_j .
\end{aligned}
$$
关节点含两端，共 $n+1$ 个。于是 (1) 只须逐点证明
$$
 4 C_s^2\le A_s B_s .                                                       \tag{3}
$$

## 单点比较

写 $P=P_s$。因 $P$ 对称，$B_s=E[(1-x)yP]$。证明 (3) 时可以按任意正系数分组后用 Cauchy–Schwarz 合并。先看 $P=x^p y^q$。令
$$
 m_p=E x^p=4^{-p}\binom{2p}{p},\qquad
 a_p=\frac{2p+1}{2p+2},\quad b_p=\frac1{2p+2},\quad
 c_p=\frac{a_p}{2(p+2)} .
$$
把 $A_s,B_s,C_s$ 各除以 $m_p m_q$，分别为 $a_p a_q,b_p a_q,c_p$。所以 (3) 恰是
$$
 \frac{2p+1}{(p+2)^2}\le a_q^2 .
$$
左边在非负整数上至多 $1/3$。若 $q\ge1$ 立即成立。若 $q=0$，只有 $p=1,2,3$ 需另行处理。此时把 $x^p$ 与 $y^p$ 合并，所得三项除以 $m_p$ 依次为 $a_p,1/2,c_p+1/8$。对所有 $p\ge1$ 都有 $c_p\le1/8$ 且 $a_p\ge3/4$，所以 $4(c_p+1/8)^2\le a_p/2$。这就证明了 (3) 和 (1)。

## 利用悬挂图的二荷矩再加强

对实际来自上述水平余图与竖标记的 $P_s$，还有
$$
 \boxed{\quad \mathcal D^2\le [u^2+v^2]_{M,l}\,\mathcal T .\quad}           \tag{4}
$$
因而若仅对固定的这类水平重数考察，竖耦合也可以先完全求和再使用 (4)，由 Cauchy–Schwarz 即可。

令 $A'_s=E[(1-x)(1-y)P_s]$。以 $E_s$ 记用 $P_s$ 加权再归一的期望，零权的情形略过。定义
$$
 m=E_s[(2x-1)(2y-1)],\qquad n=E_s[1-8x(1-x)] .
$$
则
$$
 0\le m\le1,\qquad m^2\le n\le1 .                                         \tag{5}
$$
上界来自变量范围。为证其余部分，回到形成 $P_s$ 的悬挂图，包含 $s$ 的全部竖标记。令 $p=s-s^*$，其中 $s^*$ 是 $s$ 的镜点。两份中 $2x-1,2y-1$ 恰为各自的 $\cos(p\cdot\theta)$，而 $1-8x(1-x)$ 是第一份的 $\cos(2p\cdot\theta)$。忽略共同分母，$1,m,n$ 因此对应双份无源、两份各取 $p$ 荷、仅一份取 $2p$ 荷的指定系数。每一份均关于整体角反号不变，故实余弦可换成对应角色。

展开移位的 $e^{2\sum h_i}$，再固定未折叠物理图上的双份总重数。此时上述三系数分别为 $N_0^2,N_0N_{2p},N_{2p}^2$，这里 $N$ 是该物理重图上的定向数，由[双定向计数](../../triality/identity.md#二副本界)得到。因移位因子及对镜像内边分拆总重数的权全非负，合并仍使 $m\ge0$，且 Cauchy–Schwarz 给 $m^2\le n$。这证明了 (5)。此处使用具体的悬挂图计数，对任意对称正系数多项式并不要求 (5)。

由交换两个编号的对称性，$A_s+A'_s,B_s,C_s$ 各除以 $E[P_s]$ 后依次为 $(1+m)/2,(1-m)/4,(1-n)/8$。故由 $(1-n)^2\le1-m^2$ 得
$$
 8C_s^2\le B_s(A_s+A'_s).
$$
另有 $0\le A'_s\le A_s$，因为 $E_s x=E_s y\ge1/2$。在 $\mathcal U$ 的计算中，把两根外腿都换成 $Y$，得到
$$
 [(u-v)^2]_{M,l}/\mathcal U
 =\prod_s(A'_s/A_s)\prod_j t_j t'_j .
$$
因 $r_j\le(1+t_j t'_j)/2$，且 $(1+b)(1+c)/4\le(1+bc)/2$ 对 $b,c\in[0,1]$ 成立，有
$$
 \frac{\mathcal D^2}{\mathcal U\mathcal T}
 =\prod_s\frac{4C_s^2}{A_s B_s}\prod_j r_j
 \le\frac12\left(1+\prod_s(A'_s/A_s)\prod_j t_jt'_j\right).
$$
这恰为 (4)。有零分母时原式由 (1) 直接成立。
