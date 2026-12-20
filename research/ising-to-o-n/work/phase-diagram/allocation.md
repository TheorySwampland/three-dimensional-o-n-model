# Q1　单条长链的磁化增量与变温主项

取 $\beta_n\to\beta$ 有序、偶环面、$h\downarrow0,\ hV\to\infty$，固定 $0<p<1$。沿用[逐条响应](influence.md)第四节的 $g_i,\Delta_Pg_i$，即给定横向图的标量均值，以及把一条链从横向图改给第一色所增加的均值。两次计算中其余链的归属保持相同。对闭环也这样定义 $\Delta_Cg_i$。取 $m=m_*(\beta)$，$d$ 为无限路径密度，$\alpha=m/(2d)$。开链长度为 $\ell_P$，允许零步。

## 一　结论

有逐条开链的绝对误差估计
$$
 \boxed{\quad
       \frac1V\mathbb E\sum_{P\ {\rm open}}
          \left|\sum_i\Delta_Pg_i-\frac{\alpha}{\sqrt p}\ell_P\right|
                          \longrightarrow0 .
       \quad}                                                        \tag{1}
$$
因此按原点磁化增量加权时，$h\ell_P$ 是形状二、速率 $\alpha$ 的 Gamma 极限。更精确地，对每个连续且至多线性增长的 $F$，
$$
    \mathbb E\sum_{P\ {\rm open}} \Delta_Pg_0\, F(h\ell_P)
        \to \frac{m}{2\sqrt p}\int_0^\infty F(x)\alpha^2 x e^{-\alpha x}\,dx .
                                                                        \tag{2}
$$
要从有界测试推广到线性增长，下面使用一个所有项都非负的恒等式。其余两项同时得到
$$
  \boxed{\quad h\beta_n\mathbb E\partial_{\beta_n}^{\,\rm fix}g_0\to0,
       \qquad h\mathbb E\sum_{C\ {\rm closed}}\ell_C\Delta_Cg_0\to0 .\quad}
                                                                        \tag{3}
$$
上标 $\rm fix$ 只对标量相互作用求导，横向访问表与标量场 $h\sqrt p$ 都固定。第二个极限计全部有限体积闭环，无长度截断。

## 二　把响应分给链上的访问

对每条开链和每个位置 $i$，只在 $P$ 经过 $i+Q_L$ 时保留 $\Delta_Pg_i$，其中 $Q_L=[-L,L]^3$。由[响应式 (9)](influence.md)，被舍去的总期望除以体积在先取弱场极限再令 $L\to\infty$ 时趋零。把保留的量等分给 $P$ 在 $i+Q_L$ 的全部访问。于是对位于 $j$ 的一次访问，它分得的量是
$$
    F_{n,L}=\sum_{i:\,j\in i+Q_L}
              \frac{\Delta_Pg_i}{\#\{P\text{ 在 }i+Q_L\text{ 的访问}\}} .
$$
分母至少一。此量有界，只依赖根所在的链和图，与沿行方向无关。

固定 $L$，在开链访问取根律中，此读数可由共同的有限窗读数作 $L^1$ 逼近。具体地，分母用[同链分组收敛](strand.md)截断到有限段，重访见[计数源](count.md)第一节。对各 $g_i$ 用半径 $k$ 的标量正边界值代替，误差非负，先取局部极限再送 $k\to\infty$，在原始图律下平均误差为零极限，见[响应式 (9) 的证明](influence.md)。转到取根律时只多乘局部访问次数，利用一致二阶矩及误差有界即可。在计算 $\Delta_P$ 时钉住根链的币，概率代价至多 $1/\min(p,1-p)$。有限盒显式参数 $\beta_n,h$ 也可在取极限时换成 $\beta,0$。

因此可用[沿路径遍历式 (2)](orbit.md)。根链自身的币不影响 $F_{n,L}$，故根链两种颜色的条件极限均值相同，记为 $c_L$。写 $A_{P,L}$ 为 $P$ 收到的总量，则
$$
   V^{-1}\mathbb E\sum_P|A_{P,L}-c_L(\ell_P+1)|\to0 .
$$
由平移不变性、访问总强度收敛及[响应式 (1)、(9)](influence.md)，
$$
           d c_L=\lim_n V^{-1}\mathbb E\sum_P A_{P,L}
                      \ \xrightarrow{L\to\infty}\ \frac m{2\sqrt p}.
$$
加回未分配项，利用开链期望条数为 $O(hV)$，即得 (1)。将 (1) 乘有界的 $F(h\ell_P)$ 测试，使用平移不变性及[开链长度律](recolor.md)的矩收敛，得到 (2) 的有界连续版本。

## 三　无迹的耦合扰动

仍在有限环面，记磁化方向 $e=\sqrt p\,\mathbf e_X+\sqrt{1-p}\,\mathbf e_Y$，
$T=\sqrt{1-p}\,\mathbf e_X-\sqrt p\,\mathbf e_Y$。用 $s^e,s^T$ 表示分量，令
$$
       d_n=3\beta_n\langle s_0^e s_{e_1}^e-s_0^T s_{e_1}^T\rangle .
$$
有精确等式
$$
 \boxed{\quad
  \beta_n\mathbb E\partial_{\beta_n}^{\,\rm fix}g_0
    +p\,\mathbb E\sum_{P\ {\rm open}}\ell_P\Delta_Pg_0
    +\frac1N\,\mathbb E\sum_{C\ {\rm closed}}\ell_C\Delta_Cg_0
                =\frac{2\sqrt p\,d_n}{h} .
 \quad}                                                              \tag{4}
$$
三个左项均非负，第一项由标量 Griffiths 不等式，后两项由横向访问数单调性。

取对角矩阵 $A$，在 $X,Y,Z$ 三轴的系数依次为
$$
              1,\qquad-\frac p{1-p},\qquad\frac{2p-1}{1-p},
$$
其余为零。故 $\operatorname{tr}A=e^{\mathsf T}Ae=0$，且 $Ae=\sqrt{p/(1-p)}\,T$。将耦合矩阵改为 $\beta_n(I+\epsilon A)$，齐次场不变，对 $\langle X_0\rangle$ 在零处求导。

在图侧，一条闭环的各色权乘 $(1+\epsilon A_{aa})^{\ell_C}$，一条开链也是如此，开链颜色原概率为 $e_a^2$。因上述两种均值为零，无色图的权逐图一阶不变。改给第一色的概率导数分别是 $\ell_C/N$ 和 $p\ell_P$。给定横向图，余下第一色耦合变为 $\beta_n(1+\epsilon)$。对有限图求导即得左侧，交换求和由总副本数的指数矩保证。

在自旋侧记
$$
        B=\beta_n\sum_{ij}(s_i^e s_j^T+s_i^T s_j^e).
$$
因垂直于 $e$ 的子空间内正交不变，纯横向无迹二次项与 $X_0$ 的协方差为零，$B$ 与 $s_0^e$ 的协方差也为零。故所求导数为 $\sqrt p\,\langle s_0^T B\rangle$。取全局转动 $D s^T=s^e,\ D s^e=-s^T$，积分 $B$ 的导数得
$$
     h\left\langle B\sum_i s_i^T\right\rangle
            =\langle D B\rangle=2 V d_n .
$$
平移不变性给 (4)。

## 四　消去最高阶及留下的差

将 (4) 乘 $h$。由 $d_n\to d$，右侧趋于 $2\sqrt p\,d$。第二项用 (2) 取 $F(x)=x\wedge K$ 再送 $K\to\infty$，下极限至少为
$$
      p\frac{m}{2\sqrt p}\frac{2}{\alpha}=2\sqrt p\,d .
$$
非负性迫使它收敛到此值，其余两项趋零，得到 (3) 及 (2) 所需的一致可积性。

这些量与真正的变温导数之间还有一项。记 $K$ 为全图格边副本总数，$\bar g_0$ 为给定无色图后对所有颜色平均的 $g_0$，$M_n=\langle s_0^e\rangle$。沿实际各向同性逆温求导，精确地有
$$
 \sqrt p\,\beta_n \partial_{\beta_n} M_n
      = \beta_n\mathbb E\partial_{\beta_n}^{\,\rm fix}g_0
                    +\operatorname{Cov}(\bar g_0,K).                 \tag{5}
$$
因为所有颜色的条件概率不随逆温改变，全图边权的对数导数正是 $K/\beta_n$。因此给定图的显式响应非负且为 $o(1/h)$，若磁化下降必须由 (5) 的无色图协方差承担。不能把 (4) 的开链主项算进 (5) 中抵消这个协方差。尚需控制它相对于磁化的负部。
