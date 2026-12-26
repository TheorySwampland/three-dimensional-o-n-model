# 在两条边上指定删圈点的障碍

**研究推导，待复核。** [硬消元漂移 (4)](depletion.md#硬删除只需在某一点有非负漂移)的非负性不能对每枚观察点同时成立。对每个固定整数 $N\ge4$，只需一张三点树。还可在弱叶外再挂多枚相同的叶让**等速**漂移也为负。这里讨论的是一步变化，未反驳整组 Schur 比较。

## 一弱一强

取 $x,y,z$ 三点，边 $xy$ 强度 $J$、$yz$ 强度 $L$，零场、单位球面。给出 $x,z$，线性预测 $y$。下文用点积协方差 $V_\cdot=(N/2)V$，$R$ 是预测残差方差，均含各点实际半径。置
$$
 \alpha=N/2,\quad c=N-1,\quad
 Z(t)=\int e^{t s^1}\,d\omega(s),\quad
 r(t)=(\log Z)'(t),\quad D(t)=1-r(t)^2,\quad p(t)=D(t)^{-1}-1 .
$$
$d\omega$ 是单位球面均匀概率。平方半径表 $(u,v,w)$ 严格为正时，
$$
           R(u,v,w)=\frac{v}{1+p(J\sqrt{uv})+p(L\sqrt{vw})}.
$$
这由给定 $y$ 后两叶的均值为 $y$ 的倍数、残差条件独立即得。一般星图的分母同样为一加所有叶的 $p$ 之和。

令 $\mathbb E_x$ 表在初图上自 $x$ 读一条普通根闭迹，质量乘 $\alpha$ 归一，$u,v,w$ 现在表示扣除这条圈后的表。$x$ 的漂移就是 $\mathbb E_x R-R(1,1,1)$。则先令 $J\downarrow0$，后令 $L\to\infty$，有
$$
 \boxed{\quad
  \lim_{J\downarrow0}\frac{4\alpha(\alpha+1)}{J^2}
           \big[\mathbb E_x R-R(1,1,1)\big]
   =\begin{cases}
     \displaystyle\frac{c(2-\alpha)}{2\alpha(\alpha-1)L^2}
                        +o(L^{-2}),&N\ge5,\\[4pt]
     \displaystyle-\frac{3\log L}{2 L^3}
                        +o(L^{-3}\log L),&N=4 .
     \end{cases}
  \quad}                                                            \tag{1}
$$
故取固定充分大的 $L$，再取充分小的正 $J$，这枚弱叶的漂移为负。此图上两个观察点的[整组比较](../continuation/ising/pair.md#结论)已有证明。

## 树上的平方半径核

将树从根 $x$ 向外定向。根的余量 $u$ 取 $\mathrm{Beta}(\alpha,1)$。在任意一条强度 $L$ 的边上，给出父点余量 $v$ 后，子点余量 $w$ 的条件核是
$$
  K_L(v,dw)=\frac{Z(L\sqrt v)}{Z(L)}\delta_1(dw)
       +\frac{w^{\alpha-1} Z(L\sqrt{vw})}{Z(L)}
          \sum_{l\ge1}\frac{(L^2/4)^l(1-v)^l(1-w)^{l-1}}
                             {l!(l-1)!}\,dw .                      \tag{2}
$$
各个孩子独立取样。确实 $l$ 是该边被双向各走的次数。给定各边次数，在父点有 $a$ 次自更上方的入步、向各个孩子有 $l_i$ 次往返时，要为 $a$ 个有序段分配共 $b=\sum_i l_i$ 次有序出游。共有 $(a+b-1)!/[(a-1)!\prod_i l_i!]$ 种。根处取 $a=1$，未到的点没有任何出游。停留积分给 $(1-v)^{a+b-1}dv/(a+b-1)!$。乘[绝对时间 (4)](../traceaxis/active.md#普通链的绝对时间)的余图配分比和径向幂，配分逐叶积分正好是各条边 $Z$ 的乘积，故各项合并为 (2)。

给出核的等价抽样，亦验证总质量。先抽非负整数 $k$，概率为
$$
       \frac{(L^2/4)^k}{k!(\alpha)_k Z(L)},
$$
其中 $(\alpha)_k$ 为上升阶乘。再抽 $l\sim\mathrm{Bin}(k,1-v)$，置 $m=\alpha+k$、$a=m-l$，给 $w$ 以 $\mathrm{Beta}(a,l)$ 律，$l=0$ 取常数一。由球面偶矩展开 $Z$ 可见这恰为 (2)。若 $v\sim\mathrm{Beta}(\alpha,1)$，则固定 $k,l$ 后，$v,w$ 独立，前者取 $\mathrm{Beta}(a,l+1)$。以下 $\mathbb E$ 不带下标时即表示这份父子律，边强为 $L$。

因 $p(t)=t^2/(4\alpha^2)+O(t^4)$，在第一条边上
$$
     K_J(u,dv)=\delta_1(dv)+
         \frac{J^2(1-u)}{4\alpha}
              [\alpha v^{\alpha-1}dv-\delta_1(dv)]+O(J^4),
$$
余项按总变差对 $u$ 一致。用 $\mathbb E_x(1-u)=1/(\alpha+1)$，(1) 左端恰为
$$
       C(L)=\frac{D(L)^2}{\alpha}
                +\mathbb E[v D(L\sqrt{vw})]-D(L).                  \tag{3}
$$

## 大强度下的两项

将 $Z(t)$ 的球面积分换元 $b=t(1-s^1)$，权正比于
$e^{-b}b^{(N-3)/2}(2-b/t)^{(N-3)/2}\mathbf1_{0<b<2t}$。在 $b<t$ 上 Taylor 展开末因子，另一段按指数尾估计，代入 $r=1-\mathbb E b/t$ 得
$$
 \begin{aligned}
  r(t)&=1-\frac c{2t}+\frac{c(c-2)}{8t^2}
                           +\frac{c(c-2)}{8t^3}+O(t^{-4}),\\
  D(t)&=\frac c t-\frac{c(\alpha-1)}{t^2}
                                +\frac{c(c-2)^2}{8t^3}+O(t^{-4}).
 \end{aligned}                                                      \tag{4}
$$
对抽出的 $m$ 有
$$
      \mathbb E(1/m)=2r(L)/L,\qquad
      \mathbb E m^{-j}=O_j(L^{-j}),\qquad m/L\to1/2\quad\text{依概率}.
$$
首式把 $Z$ 的级数求导即可。对正整数 $j$，$\mathbb E[(m)_j^{-1}]=Z_{N+2j}(L)/[(\alpha)_j Z_N(L)]$，下标指球面分量数。由同一积分的首项，此比值等价于 $(2/L)^j$。比较 $1/m^j$ 与 $1/(m)_j$，差至多为 $C_j/(m)_{j+1}$，故 $L/m\to2$ 在各固定正阶，得上述断言。另有 $\mathbb E k=Lr(L)/2$，亦由级数即得。

先设 $\alpha>2$。给定 $k$，由 $v$ 的负一、负二阶矩可得
$$
 \mathbb E[(a-1)^{-1}\mid k]=\frac{\alpha}{(\alpha-1)m},
     \qquad \mathbb E[(a-1)^{-2}\mid k]=O(m^{-2}).
$$
给定 $k,l$，$\mathbb E[w^{-1}\mid k,l]=(m-1)/(a-1)$，且
$$
  \mathbb E[\sqrt{v/w}\mid k,l]
   =\frac{\Gamma(a+1/2)\Gamma(a-1/2)}{\Gamma(a)^2}
      \frac{\Gamma(m+1)\Gamma(m)}{\Gamma(m+3/2)\Gamma(m-1/2)} .
$$
按 Stirling 公式，两项分别为
$$
  1+\frac{1}{4(a-1)}-\frac{3}{32(a-1)^2}+O((a-1)^{-3}),
       \qquad 1-\frac3{4m}+O(m^{-2}).
$$
各阶余项可对 $a,m\ge2$ 统一。因而
$$
 \mathbb E\sqrt{v/w}
      =1-\frac{2\alpha-3}{2(\alpha-1)L}+O(L^{-2}),\qquad
           \mathbb E(1/w)=\frac{\alpha}{\alpha-1}+O(1/L).
                                                                    \tag{5}
$$
给定 $k,l$ 时 $w$ 随机大于等于 $v$，故 $1/w^2$ 的均值有界。取 (4) 的前两项，全局余项写为 $t^{-2}$ 乘有界且于无穷远趋零的函数。由 $v,w$ 的上述控制，取 $t=L\sqrt{vw}$，乘 $v$ 后余项期望为 $o(L^{-2})$。将 (5) 代入 (3) 后，$L^{-2}$ 系数为
$$
  \frac{c^2}\alpha-\frac{c(2\alpha-3)}{2(\alpha-1)}-c
               =\frac{c(2-\alpha)}{2\alpha(\alpha-1)}.
$$

## 四分量留下对数

取 $\alpha=2$。固定 $k$ 后，$a=2,\ldots,m$ 的概率为 $2(a-1)/[m(m-1)]$。因此
$$
 \begin{aligned}
 \mathbb E[\sqrt{v/w}\mid k]
      &=1-\frac{1}{4m}-\frac{3\log m}{16m^2}+O(m^{-2}),\\
 \mathbb E[v^{-1/2}w^{-3/2}\mid k]&=2\log m+O(1),\\
 \mathbb E[v^{-3/4}w^{-7/4}\mid k]&=O(\sqrt m).
 \end{aligned}
$$
首式用上面的两个 Gamma 比值，$\mathbb E[(a-1)^{-2}\mid k]=2\log m/m^2+O(m^{-2})$。后两式用条件独立的 Beta 矩，给定 $k,l$ 后对固定 $0<b,d<2$ 有
$$
 \mathbb E[v^{-b} w^{-d}\mid k,l]
            =(m/a)^{b+d}(1+O_{b,d}(1/a)).
$$
对 $a$ 求和即得。按 $m/L$ 的概率极限及正负矩界，
$\mathbb E\log m=\log L+O(1)$，
$\mathbb E[(\log m)/m^2]\sim 4\log L/L^2$。

在 (4) 中用 $D$ 的三项，余项在所有 $t>0$ 上为 $O(t^{-7/2})$，乘 $v$ 后按上面的最后一式至多 $O(L^{-3})$。$\mathbb E(1/w)=2+O(L^{-1})$ 仍成立。(3) 中前两次幂抵消，$L^{-3}\log L$ 的系数为
$$
                 -3\cdot\frac{3}{16}\cdot4+\frac38\cdot2=-\frac32 .
$$
这证明 (1)。

## 等速和

取已使 $x$ 漂移为负的固定 $J,L$。在 $x$ 外再挂 $n$ 枚强度都为 $H$ 的新叶，所有新叶也给出。每份正半径表下，知道 $x$ 的方向以后，新叶对 $y$ 的线性预测没有额外贡献。确实每枚叶减去对 $x$ 的线性投影以后，与原三点的所有方向都正交。因此 $R$ 仍只看原来的三处余量。

在 $x$ 或 $z$ 处删圈，由 (2) 的树上抽样规则，原三处的分布未变。以任一新叶为根时，$x$ 处的余量先由一条强度 $H$ 的边给出，随后沿原树抽样。令 $H\to\infty$，$x$ 的余量依分布趋于 $\mathrm{Beta}(\alpha,1)$。确实 (2) 的整数 $k$ 依概率趋于无穷，给定父余量和 $k$，子余量的条件均值与父余量之差为 $O(1/m)$，方差为 $O(1/m)$，直接由二项分布及 Beta 矩得到。固定边强的 (2) 将连续函数映成连续函数，且 $R$ 的公式连续至边界。因此新叶的漂移趋于原 $x$ 的漂移。先取 $n$ 足够大再取 $H$ 充分大，有
$$
                           \sum_{u\in S}\mathcal A_u R<0.
$$
这是每处同速选根时的初始漂移。所有图都有限，不要求统一的耦合上界。这个例子未排除每份表上至少有一枚可选点。
