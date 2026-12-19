# 指数长度与二阶矩长度的有限尺度比较

在 $\mathbb Z^3$ 上取最近邻 XY，$\beta=\beta_\chi$，全格量取自由极限。零场点积记作 $G(x)$，$g(k)=G(ke_1)$。在齐次正场 $h$ 沿第一自旋分量时写
$$
 K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,\quad
 \chi=\sum_x K_h(x)=M(h)/h,\qquad
 \xi^2=\frac1{2\chi}\sum_x x_1^2 K_h(x),\quad Q=hM(h)\xi^3,
$$
$$
 m=\sup\{s\ge0:\sum_x e^{s|x_1|}K_h(x)<\infty\},\quad
 J=\lceil1/m\rceil,\quad A=1+\chi m,\quad
 D_b=1+\max_{1\le k\le 2b}k^{3/2}g(k).
$$
$M(h)$ 是纵向磁化，$b$ 取正整数。距离用最大模。下文先固定 $h>0$，随后令 $h$ 下降。$m$ 是正场质量，与零场有限横截面的一荷能量要区分。

## 有限尺度结论

对充分小的 $h>0$，写 $b=\lceil\xi\rceil$，有
$$
 \boxed{\qquad
 1\le\frac1{m\xi}\le C D_b^2 \log(2b).
 \qquad}                                                            \tag{1}
$$
这条比较不设额外条件。特别地，右侧只需知道零场轴向点积到二阶矩长度的常数倍。证明中始终估计**带场整层**，从而不产生零场贴片比较中随面积增长的 $M(h)^2$ 误差。

记 $g_{\beta_\chi}$ 为[化学势压强](../lee/potential.md)，$\mathcal T_R$ 为[主文](proof.md)长 $2R+2$、横截面 $B_R=[-4R,4R]^2$、侧壁自由、两端各固定同一角的相对扭转曲率。对充分大的纪录 $T=\mathcal T_R=\max_{j\le R}\mathcal T_j$，可取固定 $c_*>0$ 及满足 $m(h)=c_*/R$ 的场。则
$$
 \boxed{\quad
 T\le C\,\frac{Q(h)}{m(h)\xi(h)}
       \le C' Q(h) D_{\lceil\xi(h)\rceil}^2\log(2+\xi(h)).
 \quad}                                                            \tag{2}
$$
更一般地，对充分小 $\mu\ne0$，任取 $m(h)=2|\mu|$，有
$g_{\beta_\chi}(\mu)\le C |\mu|^3 Q(h)/(m(h)\xi(h))$。

因此，若附加两项假设
$$
 \sup_{0<h<h_0} Q(h)<\infty,\qquad G(x)\le C(1+|x|)^{-3/2},             \tag{3}
$$
则在题设自由柱上
$$
 \boxed{\begin{aligned}
 \mathcal T_R&\le C\log(2R),\qquad
 g_{\beta_\chi}(\mu)\le C|\mu|^3\log(2/|\mu|),\\
 E_q(R)&\ge \frac{c|q|^{3/2}}{\sqrt{|B_R|\log(2|B_R|/|q|)}}
                   \qquad(1\le |q|\le |B_R|).
 \end{aligned}}                                                      \tag{4}
$$
第二式取充分小非零 $|\mu|$。这些常数可依赖 (3)。在此条件下，[首达势估计 (1)](selfrepel.md)也给出 $c|q|/[R\log^{2/3}(2R)]$。这里获得了荷数上的额外平方根。两项假设均未作为临界点已知性质。即使有 (3)，(4) 的尺寸对数也妨碍先固定荷再送 $R\to\infty$ 的结论。

## 两个长度的预备比较

按[正场平面谱](../lee/goldstone.md)，在概率 $K_h/\chi$ 下第一坐标是双侧几何分布的正混合，参数 $r\le e^{-m}$。单分量的半二阶矩是 $r/(1-r)^2$，故 $\xi\le 1/(2\sinh(m/2))\le 1/m$。还有
$$
 \frac{c\chi}{1+\xi}\le \sum_{x_1=0}K_h(x),\quad
 \sum_{|x|\ge l} K_h(x)\le 6\chi e^{-ml},\quad
 \chi\le C D_b b^{3/2},\quad
 c\le\chi m,\quad J\le C b^2 .                                      \tag{5}
$$
前两式见[整段历史 (2)、(3)](../lee/history.md)。对第三式，用立方对称与二阶矩在 $|x|\le 5b$ 取至少一半质量，由 $2K_h\le G$ 和[坐标反射](../infrared/reflection.md)，$G(x)\le g(|x|)$。到 $2b$ 的和为 $O(D_b b^{3/2})$，其余用单调性在 $2b$ 截断即可。第四式用[吸收下界](absorption.md)及 $\chi\to\infty$。由临界红外界 $D_b\le C\sqrt b$ 得末式。$\chi\to\infty$ 可直接用[临界磁化下界](../lee/transverse.md)，故 $\xi\to\infty$。另外[滑动红外界](../infrared/scale.md)给
$$
 g(k)\le C D_b/(\sqrt b\,k)\qquad(k\ge b),                              \tag{6}
$$
因为 $X_b=\sum_{|x|\le b}G(x)\le C D_b b^{3/2}$ 且 $k g(k)\le C X_b/b^2$。

## 只在二阶矩尺度内用有序访问

以下证明 (1)。在充分大的有限自由盒中运行[吸收过程](absorption.md)。从原点开始，记 $Z$ 为终点，$z_n,p^n$ 为第 $n$ 次到达的位置与尚未抽取本次标记的参数，$\mathcal F_n$ 是到达时的信息。记 $\ell_n=m_{p^n}(z_n)/M(h)\le1$，$m_p$ 是边强 $\beta_\chi p_xp_y$、场 $h p_x$ 下的磁化。

按[整段历史 (5)、(6)](../lee/history.md)取足够远的第 $t$ 层和足够大的有限盒。令 $\tau$ 为首次抵达该层的时刻，$i=z_\tau$，$k_n=t-(z_n)_1$。取事件 $E$ 表示首达且 $i$ 落在预定内盒，按该文用独立随机数稀释使概率恰为 $H(t)/2$，其中 $H(t)=\chi^{-1}\sum_{x_1\ge t}K_h(x)$。有
$$
 \Pr(Z_1=t)\le C m H(t),\quad
 \mathbb E[V_{t-k}\mid E]\le C A\quad(0\le k\le J),\quad
 \mathbb E[L_U\mid E]\le C\chi[mU+\log(2+A)]\quad(U\ge J).
$$
$V_l$ 为第 $l$ 层总访问次数，$L_U$ 为首达前 $U\le k_n<2U$ 的访问次数。这里可先选定贴片半径 $J^2$，再使内盒中各点的该贴片离边界足够远。

把历史按距离拆开。在 $|z_n-i|\le b$，因 $b\le J$，由[首达势指数矩 (3)](selfrepel.md)，
$$
 \mathbb E\left[\sum_{n<\tau,\ |z_n-i|\le b}\ell_n G(z_n-i)\mid E\right]
       \le C D_b^2\log(2+A+b).
$$
在 $|z_n-i|>b,\ k_n\le J$，用 (6) 及每层访问上界得条件均值至多
$$
 C A\frac{D_b}{\sqrt b}
      \sum_{k=1}^J\frac1{\max(k,b)}\le C D_b^2\log(2b).
$$
此处 $A\le C D_b\sqrt b$ 由 (5) 与 $m b\le2$ 得到。继续取 $U=J,2J,4J,\ldots$，只取 $U<J^6$。对这些深度带的势，条件均值之和至多
$$
 C\sum_U\frac{D_b}{\sqrt b\,U}\chi[mU+\log(2+A)]
 \le C\frac{D_b}{\sqrt b}A\log(2J)
 \le C D_b^2\log(2b).
$$
这里用了 $1/J\le m$ 和 (5)。

更深的带从第一个 $U_0\ge J^6$ 开始。此时只估计半径 $J^2$ 的贴片 $S=\{y:y_1=t,\ |y-i|\le J^2\}$ 在该步的删减损失。由[单点删减 (3)](deletion.md)、$2K_p\le G$ 及临界红外界，该损失至多
$$
 C G(z_n-i)\sum_{y\in S}K_{p^n}(z_n,y)\le C J^4/U^2 .
$$
故深部总损失的条件期望至多
$$
 C J^4 \chi\,[m/U_0+\log(2+A)/U_0^2]\le C A .
$$
用的是第 $U_0$ 带及以后所有二进带。这样不需要 $D_b$ 在更大尺度的控制。

非负鞅 $\Pr(Z_1=t\mid\mathcal F_n)$ 的初值至多 $C m H(t)$，故最大不等式和 $\Pr(E)=H(t)/2$ 允许在 $E$ 内除去至多四分之一的条件概率，使全部 $n\le\tau$ 同时有
$$
 \sum_{y_1=t}K_{p^n}(z_n,y)
   =\chi\ell_n\Pr(Z_1=t\mid\mathcal F_n)\le C A\ell_n .
$$
这是因为首达之前和首达时该层尚未削弱。再以 Markov 不等式同时选择前述各项不超过相应上界固定倍数的记录。先沿记录对 $K_p(i,y)$ 使用单点删减，再对 $S$ 求和。除最深各带外每步损失至多 $C A\ell_n G(z_n-i)$，终值至多 $C A$。因此初始有限盒贴片和至多 $C A D_b^2\log(2b)$。对固定 $h,t$，内盒和贴片均有限，可以在选择记录前就使全部初始读数同时逼近全格值。由此
$$
 \sum_{x_1=0} K_h(x)\le C A D_b^2 \log(2b).
$$
上式已用 (5) 中尾界补回 $|x|>J^2$ 部分，代价至多 $6\chi e^{-J}=o(1)$。现在用 (5) 首式及 $A\le C\chi m$ 即得 (1)。

## 从长度比直接读出刚度

按[正场屏蔽 (3)](../lee/screen.md)，当 $|\mu|\le m/2$ 时
$$
 g_{\beta_\chi}(\mu)
 \le\tfrac12 h^2\sum_x K_h(x)[\cosh(\mu x_1)-1]
 \le C\mu^2 hM(h)\xi^2 = C\mu^2 Q(h)/\xi .
$$
第二步对平面谱每个参数 $r$ 求双侧几何级数，所得增量为
$2r(\cosh\mu-1)/[(1-re^\mu)(1-re^{-\mu})]$，
而 $1-re^{\pm\mu}\ge(1-r)/2$。按[正轴质量比较](../lee/slit.md)，$m$ 连续，且由 (5) 趋零，故所需场存在。

[纪录归约 (6) 及其末节](../lee/spectrum.md)给某个 $p\ge T/2$ 满足 $R E_p(R)\le C_1 p$。令 $\mu=2C_1/R$，则实际自由侧壁的压强定义给 $g_{\beta_\chi}(\mu)\ge cT/R^3$。取 $c_*=4C_1$，用刚才的压强上界得到 (2)。假设 (3) 时 $D_b$ 一致有界，$\xi\le 1/m$，故 (4) 的前两式成立，非纪录取其以前的最大值。最后令 $x=|q|/|B_R|$，在 $E_q\ge|\mu q|-|B_R|g_{\beta_\chi}(\mu)$ 中取 $|\mu|=c_0\sqrt{x/\log(2/x)}$，常数足够小，得到荷下界。

临界性用在无序自由态的红外界、滑动估计和磁化下界，正场与零场能量始终按各自热力学极限定义。对于一般有序相，零场的 $G$ 不满足上述衰减估计。
