# 任意外角下的正概率双角分解

三维最近邻 XY，$0<\beta<\infty$，$m_*=0$。记 $\pi$ 为[平移不变的纯态](../../continuity/state.md)，$\eta$ 是任意 Gibbs 态。对有限支撑整数列 $k$ 写 $E_k(a)=\exp(\mathrm i\sum_x k_x a_x)$。本页把[外角所致的中性差](../chirality.md)表示为随机 Gibbs 态中的条件均值平方。该表示可同时读出所有电荷。它允许任意外角，不要求 $\eta$ 是零场有限图极限。

## 表示

存在随机环境 $g=(g_e)$ 和随机概率律 $\nu$，满足如下条件。

* $\nu$ 几乎处处为以下随机作用的 Gibbs 态，先验为独立均匀圆周，
  $$
   \sum_e\left[\sqrt{2\beta}\,g_e\cos(\nabla_e a)
                                  -\beta\cos^2(\nabla_e a)\right].      \tag{1}
  $$
  这里 $\nabla_e a$ 是一条定向边两端的角差。$\nu$ 几乎处处在整体旋转下不变。并不预设 $\nu$ 仅由 $g$ 确定。
* 给定 $(g,\nu)$，独立地按 $\nu$ 采样 $a,b$。则
  $$
              \theta=a-b\sim\pi,\qquad\phi=a+b\sim\eta,                 \tag{2}
  $$
  **两整格场相互独立**，角相加减在圆周中进行。给定 $\theta,\phi$，各点从两个可能的 $(a_x,b_x)$ 中独立等概率选取。给定 $a,b$，$g_e$ 相互独立，方差一，均值
  $\sqrt{2\beta}\,[\cos(\nabla_e a)+\cos(\nabla_e b)]$，服从高斯律。
* 有
  $$
   \mathbb E|\nu(E_k)|^2=\pi(E_k),\qquad
   \mathbb E[\nu(E_k)^2]=\eta(E_k).
  $$
  因此
  $$
   \boxed{\qquad
   \pi(\cos(k\cdot\theta))-\eta(\cos(k\cdot\theta))
                     =2\mathbb E\big[\nu(\sin(k\cdot a))^2\big].
   \qquad}                                                             \tag{3}
  $$
  $\eta=\pi$ 当且仅当 $\nu$ 几乎处处也在反射 $a\mapsto-a$ 下不变。

具体取有限盒，第一份用全零角边界，第二份按 $\eta$ 先采样盒外 $\tau$，用相应 Gibbs 核。盒内两份独立。按逐点的二对一提升 $(\theta,\phi)=(a-b,a+b)$，在盒外取 $a=b=\tau/2$ 的同一支。盒内先验仍是两份独立 Haar。每条边写 $u=\cos(\nabla_e a),v=\cos(\nabla_e b)$，用标准正态律 $\rho$ 的恒等式
$$
 e^{2\beta uv}=\int
   e^{\sqrt{2\beta}gu-\beta u^2}\,
   e^{\sqrt{2\beta}gv-\beta v^2}\,d\rho(g).
$$
故给定 $g,\tau$，$a,b$ 独立且同为 (1) 的有限盒 Gibbs 律。把此律本身记作 $\nu$，盒外用给定的半角补足。则给定 $g,\nu$ 的条件律也是 $\nu\otimes\nu$。

补齐盒外边的 $g$ 后，按弱拓扑对 $(g,\nu,a,b)$ 取联合聚点。自旋构形空间和其上的概率测度空间紧，$g$ 的逐边尾界来自上述条件高斯律。条件独立等式只需对有界连续测试使用 $\nu\mapsto\nu\otimes\nu$ 的连续性即可传极限。每个固定窗口的 (1) 条件核在有关有限个 $g_e$ 及外角上连续，故对极限的随机 $\nu$ 本身仍满足 DLR 等式，可先对可数个测试取共同满测集。由第一份的零角边界极限及第二份的条件律得到 (2)。给定两场的提升公式和给定 $a,b$ 的条件高斯公式只涉及有限位置，因而也保留。

两条电荷公式直接用 (2)。若总荷非零，$\pi(E_k)=0$，故 $\nu(E_k)=0$ 几乎处处。可数个 Fourier 词同时给 $\nu$ 的整体旋转不变性。由 (3) 及 Fourier 唯一性得最后一个等价关系。

## 更强的尾部区别

若存在不同的 Gibbs 态，则可取一个与 $\pi$ 互相奇异的 $\eta$，例如取另一个极端态。也可按相对于两态平均的密度分解，该密度因 DLR 是尾函数，$\pi$ 为纯态，故在 $\pi$ 上为常数。去掉与 $\pi$ 成比例的部分再归一化即得所需的态。

此时几乎处处，$\nu$ 与反射像 $\check\nu$ 互相奇异。事实上取全格尾事件 $A$ 使 $\pi(A)=1,\eta(A)=0$，按 (2)，对几乎每个 $(g,\nu)$ 有
$$
 (\nu\otimes\nu)(a-b\in A)=1,\qquad
 (\nu\otimes\check\nu)(a-b\in A)=0.
$$
固定一个同时满足两式的典型 $a$，取 $\{b:a-b\in A\}$ 即为区分这两个态的尾事件。这一步无需假定随机环境平稳。

## 给定一轴后的有符号 Ising 模型

在上述奇异情形，取 $X_i=\cos a_i$，$r_i=\sqrt{1-X_i^2}$，在 (1) 下每点 $r_i>0$ 几乎处处。给定全体 $X$ 后，$\sigma_i=\sin(a_i)/r_i$ 满足无场有符号 Ising 的 Gibbs 条件，耦合为
$$
 C_{ij}=r_i r_j\big(\sqrt{2\beta}g_{ij}-2\beta X_iX_j\big).             \tag{4}
$$
这是将 $\cos(\nabla_{ij} a)=X_iX_j+r_ir_j\sigma_i\sigma_j$ 代入 (1)。$\nu,\check\nu$ 的 $X$ 分布完全相同，而两态互相奇异，故给定 $X$ 后的两个符号态也几乎处处互相奇异。于是 (4) 的无场有符号 Ising 模型几乎必然不唯一。因此至少存在一个有限的奇次符号单项式有非零均值。

这里的随机耦合有不涉及未知 $\nu$ 的直接采样公式。按 (2) 采样两原场并独立选二对一提升，另取独立标准正态 $G_{ij}$。由条件高斯式，
$$
 C_{ij}=r_i r_j
   \big[\sqrt{2\beta}G_{ij}
       +2\beta\big(\sin a_i\sin a_j+\cos(\nabla_{ij} b)\big)\big].
                                                                            \tag{5}
$$
给定 $a,b$ 后其中高斯变量独立。这里的 Gibbs 断言以 (4) 的条件次序为准。(5) 只是耦合边缘的采样式，不把已经给定的 $a,b$ 当作这个 Ising 模型的自由变量。

## 正整数标记的另一版本

上述表示可把高斯积分换成
$$
 e^{2\beta uv}
 =e^{-2\beta}
 \prod_{\epsilon=\pm1}
  \left(\sum_{j\ge0}
     \frac{\beta^j(1+\epsilon u)^j(1+\epsilon v)^j}{j!}\right).
$$
给定 $a,b$，每条边两种标记 $n_e^\pm$ 是独立 Poisson，均值
$\beta(1\pm u)(1\pm v)$。给定标记和随机核，单份的边因子为
$$
        (1+\cos\nabla_e a)^{n_e^+}(1-\cos\nabla_e a)^{n_e^-}.
$$
同一紧性证明给出 (2)、(3) 和尾部区别。固定有限窗口和标记时，尽管边因子可以为零，有限角积分仍严格正，因为每条与窗口相交的边只排除零测的相对角，故条件核仍连续。

若 $\eta\perp\pi$，则正标记边集 $\{e:n_e^++n_e^->0\}$ 必有无限连通分量。否则每个有限分量由独立的自由 Gibbs 因子决定，整格态唯一且在反射下不变。给定原场 $\theta,\phi$，这些边独立，开放概率为
$$
 1-\exp\{-\beta[2+\cos(\nabla_e\theta)+\cos(\nabla_e\phi)]\}.
$$
这里的正标记图与[正弦插入图](../chirality.md)不同。它先在两份真实自旋上抽样，即使全部中性差都为零也有定义。


## 不用环境变量的交换符号

还可完全消去 $g$。以下只须独立采样同一原模型的两个 Gibbs 态 $s,t$，不必其中一份是 $\pi$。先用向量记号，允许任意 $N\ge2$。在每点记录无序对 $P_i=\{s_i,t_i\}$，令
$$
 x_i=(s_i+t_i)/2,\qquad
 s_i=x_i+\sigma_i y_i,\quad t_i=x_i-\sigma_i y_i .
$$
$y_i$ 为半差按任一固定可测规则选出的代表，只依赖 $P_i$，$\sigma_i\in\{\pm1\}$。几乎处处 $y_i\ne0$。给定整格 $P$，$\sigma$ 满足无场有符号 Ising 条件核，耦合
$$
 B_{ij}=2\beta\,y_i\cdot y_j .                                          \tag{6}
$$
确实，在有限窗给定外部后再给定内部无序对，两份先验在每点的两个次序上等概率，边指数为
$2\beta(x_i\cdot x_j+\sigma_i\sigma_j y_i\cdot y_j)$。

如果原两态互相奇异，则它们的乘积态与交换后的乘积态也互相奇异，且无序对的边缘完全相同。故对几乎每组 $P$，$\sigma$ 的条件态与其整体反号像互相奇异。这里可直接取两态的尾部区分事件作为第一份自旋的测试。尤其，若原 Gibbs 态不唯一，则在两份互相奇异的态产生的环境中，(6) 几乎处处有不同的 Gibbs 态。

在本页 XY 设定中取 $s=e^{\mathrm i\theta},t=e^{\mathrm i\phi}$ 并用 (2)。给定 $a$ 和 $X_i^b=\cos b_i$，隐变量 $\operatorname{sgn}\sin b_i$ 正对应交换符号，因
$$
 (s_i-t_i)/2=-\mathrm i e^{\mathrm i a_i}\sin b_i .
$$
多出的同时加 $\pi$ 的提升选择只改变代表的符号。于是 $|B_{ij}|=2\beta|\cos(\nabla_{ij} a)\sin b_i\sin b_j|$。这也可从 (4) 交换两份后、不加高斯观测直接算出。

## 自避路必要条件

对 $P$ 的固定取值，设 $V$ 是含 $i$ 的有限窗。沿从 $i$ 首次离开 $V$ 的全部顶点自避路定义
$$
 T_i(V)=\sum_{\gamma:i\to V^c}
                    \prod_{f\in\gamma}\tanh|B_f|,\qquad
 C_\beta=\frac{2\beta}{\tanh(2\beta)} .
$$
给定无序对后，任一符号 Gibbs 态的单点均值满足
$$
 |m_i(P)|\le\min(1,C_\beta T_i(V)).                                     \tag{7}
$$
更一般地，任意两种外部符号下单点均值之差至多 $2C_\beta T_i(V)$，即使窗内有相同的任意实场也成立。这里用到每条出界边的 $B_f$ 绝对值至多 $2\beta$。

为见此，用点 $i$ 的两个符号概率之比的半对数 $h_i^*$。删除 $i$ 后，把其内部邻点按固定次序从所受附加场 $-B_{ij}$ 逐个换为 $+B_{ij}$。每一步对半对数的贡献为
$$
 \operatorname{arctanh}(\tanh B_{ij}\tanh h_j^*) ,
$$
其中右端 $h_j^*$ 在删点图上取值，其余邻点保留当时附加场，$j$ 自己不加这项。此函数对 $h_j^*$ 的 Lipschitz 常数至多 $\tanh|B_{ij}|$。外邻点给出的差至多 $2|B_{ij}|\le2C_\beta\tanh|B_{ij}|$。向内递推，因走过的点都已删去，得两种边界间 $h_i^*$ 的差至多 $2C_\beta T_i(V)$。最后的双曲正切不增距离。无场时取反号边界可得 (7)，再对边界符号平均。

特别地，写
$D_{ij}=\pi(s_i\cdot s_j)-\eta(t_i\cdot t_j)$，则对全部含 $i,j$ 的有限窗，
$$
 |D_{ij}|
 \le 2\,\mathbb E\!\left[
       \min(1,C_\beta T_i(V))+\min(1,C_\beta T_j(V))\right].             \tag{8}
$$
只须将以上点积之差写成
$2\sigma_i y_i\cdot x_j+2\sigma_j y_j\cdot x_i$ 后取条件均值。

对于 $N\ge2$ 的互相奇异的两态，几乎每个 $P$ 都至少有一点满足
$$
                     \liminf_{l\to\infty} T_i(Q_l)>0.                  \tag{9}
$$
否则由前述允许任意共同场的振幅界，对每一点的均值和所有有限场倾斜下的均值都有唯一值。沿线段积分这些均值确定全部有限矩母函数，故环境中的符号 Gibbs 态唯一，矛盾。这里不必对不同点选取同一子列。

## 可直接在两份自旋上生成的边

还有一个不需要对所有自避路求和的检验。给定 $s,t$，独立开边，开放概率为
$$
 p_{ij}(s,t)=\big(1-e^{-\beta(s_i-t_i)\cdot(s_j-t_j)}\big)_+ .         \tag{10}
$$
若两份 Gibbs 态互相奇异，几乎必然有无穷开放簇。

事实上给定 $P$，这是 (6) 的有符号 Edwards–Sokal 开边。只在
$\sigma_i\sigma_j=\operatorname{sgn} B_{ij}$ 时以 $1-e^{-2|B_{ij}|}$ 开边。每条边的闭边联合权恰为 $e^{-|B_{ij}|}$，开边联合权为 $2\sinh|B_{ij}|$ 乘指定的符号等式指示。故在每个有限开放簇上同时翻转符号保留联合分布。若所有簇有限，取用到任何固定柱函数的点所在的簇同时翻转，给定 $P$ 的符号律与其整体反号像相同。更精确地，限制在无无限簇的事件上所得子概率律本身有此对称性，因为该事件只看开边记录。壳层中先要求有关簇不出大盒再取极限，即可全部用有限翻转。于是无无限簇事件若有正概率，就与前述两符号态的奇异性矛盾。

同样的翻转给出
$$
 |D_{ij}|\le 2\mathbb P(i\leftrightarrow\infty)
                  +2\mathbb P(j\leftrightarrow\infty).                 \tag{11}
$$
在当前 XY 情形，对第二份自旋先作任意固定正交变换也有相同结论。若两态互相奇异，因 $\pi$ 内部不变，变换后仍互相奇异。用每边同一个均匀随机数实现 (10)，由 Fubini，对几乎每组 $(s,t)$ 和均匀随机数，几乎每个整体正交变换都给出无穷簇。

这些检验把任意外角的差转成有符号 Ising 不唯一性，或转成两份独立自旋上的随机连通。没有证明在临界三维格点不发生 (9) 或 (10) 的无穷连通。


## 电荷间的正定核

记 $\Phi(p)=\pi(E_p)$，$\Psi(p)=\eta(E_p)$，$D(p)=\Phi(p)-\Re\Psi(p)$。给定任意有限支撑整数列 $p,q$，若两者在某点奇偶不同，则 $\nu(E_p)$ 与 $\nu(E_q)$ 在外层平均中正交，亦与其共轭正交。这由该点同时将 $a,b$ 加 $\pi$ 的提升自由度得到。若处处同奇偶，置 $u=(p+q)/2,v=(p-q)/2$，则
$$
 \begin{aligned}
 \mathbb E[\nu(E_p)\overline{\nu(E_q)}]&=\Phi(u)\Psi(v),\\
 \mathbb E[\nu(E_p)\nu(E_q)]&=\Phi(v)\Psi(u).
 \end{aligned}
$$
这是把指数换回 $(\theta,\phi)$ 后的独立性。于是以 $p,q$ 为下标、异奇偶项为零的矩阵
$$
 \Phi(u)\Re\Psi(v)-\Phi(v)\Re\Psi(u)
       =\Phi(v)D(u)-\Phi(u)D(v)
$$
半正定，它就是 $\sqrt{2}\nu(\sin(p\cdot a))$ 的 Gram 矩阵。特别地对任意整数电荷 $u,v$，
$$
 \boxed{\qquad |\Phi(v)D(u)-\Phi(u)D(v)|^2
                        \le D(u+v)D(u-v).\qquad}                       \tag{12}
$$
另一面，(2) 还说明任意有限个非负局部函数 $F_i$ 给出的矩阵
$\mathbb E[F_i(a)F_j(b)]$ 为非负向量外积的平均。

## 有限窗中反射差的精确平方

对任意有限点集 $A$，记 $\pi_A(x),\eta_A(x)$ 为相对于归一化角先验的连续边缘密度。几乎处处 $\nu_A$ 也有连续密度 $f_A$，由 (1) 的有限窗条件核在外部角上平均即得。它满足
$$
 \mathbb E\int f_A(x)^2\,dx=\pi_A(0),\qquad
 \mathbb E\int |f_A(x)-f_A(c-x)|^2\,dx
       =2[\pi_A(0)-\eta_A(c)]                                         \tag{13}
$$
对每个 $c$ 成立。第一式用 Parseval 对 (3) 前的第一条电荷公式求和，$\Phi(p)$ 非负，在该有限窗上的和等于密度零点值，例如先用乘积 Fejér 核再取极限。由第一式，卷积核 $\mathbb E\int f_A(x)f_A(c-x)\,dx$ 对 $c$ 连续，且按 (2) 即为 $\eta_A(c)$，展开平方给第二式。

若 $\eta\perp\pi$，固定任意有限 $F$，令 $A_l=Q_l\setminus F$。则
$$
            \liminf_{l\to\infty} [\pi_{A_l}(0)-\eta_{A_l}(0)]\ge 2 .
$$
事实上在尾部可区别的两态 $\nu,\check\nu$ 下，$A_l$ 上的总变差趋于一。其两密度的 $L^1$ 距离趋于二，再用 Cauchy、Fatou 和 (13) 即得。这里是**密度差**，没有给出密度比远离一的断言。
