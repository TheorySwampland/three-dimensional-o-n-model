# 缩并强连通分量后的两条独立有向路

研究推导，待复核。取[两轮披露](conductance.md#另一轮披露)及[可以多看的一整列定向](directed.md#多看一整列)，结合[叠加源](window.md#叠加多个源)。第二轮在缩并后的每条有向边上给出一个独立的二值试验。其二阶密度就是两条条件独立路的共用边数的指数矩。这样得到的是有向通路的比较，不只控制无向分量的电阻。对已在同一强连通分量内的两端，这一读数不提供限制。

## 有限图上的记录

两图强度 $t>b>0$，令 $r=b/t$。大图每支箭头以概率 $s$ 作第一轮披露，$0\le s<1-r$，余下的再以概率 $\delta=(1-r-s)/(1-s)$ 作第二轮披露。小图不披露并全部反向。两图所有箭头按无向底边合并，随机编号。以 $\sigma$ 记小图反向后的全部方向，两次披露都只报所选大图副本。令
$$
           B=(k,\sigma,F_0),\qquad L=(B,F_1)
$$
为早期记录和完整记录，$k$ 为总无向重数。先取有限图，允许有多重底边。

记 $P$ 为双真空。$Q$ 为以下共同源实验。选若干偶极 $p=x-y$，赋非负权 $w_p$，不全为零。以正比于 $w_p C(p)D(p)$ 的概率取 $p$，其中 $C,D$ 是大、小两图的整数荷矩。两张图都取散度 $p$。条件于 $p$ 两份物理有向 Taylor 流独立。早期记录中剩下的有向图 $U=U(B)$ 是从 $\sigma$ 中删掉第一轮所披露的箭头。命名其中的全体反向小图箭头为 $W$，这个子集本身没有给出。写
$$
             A^{-2}=\frac{\sum_{p,q}w_p w_q C(p+q)D(p-q)}
                              {(\sum_p w_p C(p)D(p))^2}.
$$
由[两向量 (2)](window.md#叠加多个源)，
$$
                  \mathbb E_P\left(\frac{dQ_L}{dP_L}\right)^2
                                    \le A^{-2}.                      \tag{1}
$$
确实给定总无向重数和两轮披露时，$\sigma$ 在两种实验中都是均匀的相容零散度定向，所以另给出整列仍有该式。以下先只用 (1)，未逐记录要求似然比有界。

给定 $B$，将 $U$ 各个强连通分量缩成一点，忘掉内部箭头，不合并不同的编号副本，得有向无圈图 $D_B$。在 $P$ 下，$W$ 有散度零，故不含 $D_B$ 上的任何箭头。在 $Q$ 下，$W$ 在 $D_B$ 上**恰为一条有向自避路** $\gamma$，从 $y$ 的类走到 $x$ 的类。两端同类时取空路。这由零一容量、单位净量和无有向圈直接得到。

## 条件下的二次密度

在 $Q$ 中给定 $B$，按相同的条件律独立再抽一份 $W'$，端点也按给定 $B$ 后的律重抽。以 $\gamma'$ 为它在 $D_B$ 上的路。则
$$
 \boxed{\qquad
          \mathbb E_Q\sqrt{
               \mathbb E_Q[(1-\delta)^{-|\gamma\cap\gamma'|}
                                        \mid B]}
                                   \le A^{-1} .
       \qquad}                                                     \tag{2}
$$
交集计共同的编号箭头。更精确地，写 $q(B)=dQ_B/dP_B$ 及
$K(B)=\mathbb E_Q[(1-\delta)^{-|\gamma\cap\gamma'|}\mid B]$，则
$$
                          \mathbb E_P[q(B)^2 K(B)]\le A^{-2} .
                                                                    \tag{3}
$$
在 $q=0$ 时所乘的 $K$ 可置一。

事实上在 $P$ 中给定 $B$ 后，$D_B$ 的每一支箭都属于大图，第二轮披露在其上就是相互独立的参数 $\delta$ 的抛币。在 $Q$ 中还给定 $W$ 时，$\gamma$ 各步确定不披露，其余照常独立。因此给定 $B$ 只观测 $D_B$ 上第二轮披露的相对密度是
$$
             \mathbb E_{\gamma\mid B}
                       \prod_{a\in\gamma}
                               \frac{\mathbf1_{\{a\notin F_1\}}}{1-\delta}.
$$
在真空的条件律下取二阶矩，即得 $K(B)$，再投影 (1) 即得 (3)。对 $q\sqrt K$ 用 Cauchy 得 (2)。

记 $j_a(B)=Q(a\in\gamma\mid B)$。由 Jensen，
$$
    \mathbb E_Q\sum_{a\in D_B} j_a(B)^2
                   \le \frac{2\log(1/A)}{\log(1/(1-\delta))}.
                                                                    \tag{4}
$$
每份 $j$ 都按箭头的允许方向非负，散度为相应端点分布之差。若端点固定，这就给出定向单位流的能量界。此外
$$
   Q\{|\gamma\cap\gamma'|\ge l\}\le A^{-1}(1-\delta)^{l/2}
$$
由条件 Markov 界开方后再平均即可。在 $\beta_\chi\le b<t\le\beta_c$ 且端距 $R$ 时，单对端点给 $A^{-1}=\sqrt{C(2p)}/(C(p)D(p))\le1/D(p)\lesssim R^2$，在充分大的自由盒成立。平均到[合格尺度的两个小盒](window.md#两个小盒)上便有固定常数的指数尾。此处在给定 $B$ 后取独立路，不是先给出第二轮抛币的结果再取路。

## 尚未缩并的图

有一个相应的有号估计，不要求所测箭头是强连通分量之间的边。在 $Q$ 中保留 $W$ 并给出第二轮披露。另给定 $L$，用 $P$ 下给定 $L$ 的核独立抽一个 $W^0$。这就是在 $U\setminus F_1$ 上均匀取零散度子集。给每支箭头以 $\sigma$ 的方向为正，写
$$
        m_a(B)=\mathbb E_Q[\mathbf1_{\{a\in W\}}
                           -\mathbf1_{\{a\in W^0\}}\mid B].
$$
给定 $B$，该向量具有同 (4) 的散度要求。在 $D_B$ 上正好是 $j$，其它边允许正负。写
$$
        h_a=Q(a\notin W\mid B),\qquad h_a^0=Q(a\notin W^0\mid B),
        \qquad m_a=h_a^0-h_a .
$$
设 $\mathcal D(Q_L\Vert P_L)$ 为完整记录的相对熵，$d(p\Vert q)$ 为两个 Bernoulli 分布的相对熵。则
$$
 \boxed{\quad
       \frac{\delta}{2}\,\mathbb E_Q\sum_{a\in U}
                        \frac{m_a^2}{h_a+h_a^0}
       \ \le\ \mathbb E_Q\sum_{a\in U} h_a^0
                      d\left(\frac{\delta h_a}{h_a^0}\Big\Vert\delta\right)
       \ \le\ \mathcal D(Q_L\Vert P_L)
       \ \le\ 2\log(1/A).
        \quad}                                                      \tag{5}
$$
零分母的项按零处理。确实 $Q(a\in F_1\mid B)=\delta h_a$，且 $W^0$ 不能占用第二轮已披露的箭头，所以 $\delta h_a\le h_a^0$。这里可以读一整列方向后再选检验，比[无向记录的 (1)](conductance.md#可依记录选取的线性型)多用了一个零散度子集。

证明时，任取由 $B$ 确定的有界实系数 $u$，置
$$
              X=\sum_{a\in F_1}u_a-
                    \sum_{a\in U\setminus W^0}\log(1-\delta+\delta e^{u_a}).
$$
在 $P$ 上给定 $B,W^0$，第二轮正是对 $U\setminus W^0$ 逐支抛币，故 $\mathbb E_P e^X=1$。$Q$ 中保留 $(L,W^0)$ 的边缘相对于 $P$ 中同一边缘的密度恰为 $dQ_L/dP_L$。所以
$$
      \mathbb E_Q X=\mathbb E_Q\sum_{a\in U}
             [\delta h_a u_a-h_a^0\log(1-\delta+\delta e^{u_a})]
                          \le\mathcal D(Q_L\Vert P_L).
$$
在有界区间内逐项优化，再放开区间，就得到中间一式。首式用
$d(p\Vert q)\ge(\sqrt p-\sqrt q)^2\ge(p-q)^2/(2(p+q))$，末式用 (1) 和 Jensen。

## 多尺度上的小量

若按[多尺度叠加 (2)](summation.md#双流记录)在 $n$ 个允许尺度等概率选择，视选点表也属于 $B$，用同一联合实验的概率 $Q$，则 (3) 的右边可取 $1+C/n$。这里只须分别对每个尺度作同一归一再叠加，或直接将 (3) 的投影证明用于 (1) 左边的真实二阶密度。在每个固定 $n$ 下取充分大盒，可用 $1+2C/n$。于是
$$
       \mathbb E_Q\sum_{a\in D_B} j_a^2\le C_\delta/n,\qquad
       Q\{\gamma\cap\gamma'\ne\varnothing\}\le C_\delta/n .
$$
第二式由条件独立及对共用数用一阶 Markov。两份路的尺度和端点也没有要求相同。稀疏端点数量的改进 (6) 同样可用。

(5) 此时也给 $\mathbb E_Q\sum_{a\in U}m_a^2\le C/(\delta n)$，只须在完整记录上代入真实的二阶密度上界。这些估计未排除需求分布在不同的大批端点之间，也未控制把每个强连通分量内部的有号流改为沿允许方向非负后的代价。
