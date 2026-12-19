# 用两条正交轴控制 XY 的全阶截断

这里的截断指两组乘积的协方差。全程在零场、有限图、非负边耦合的经典单位圆模型中论证。结论允许两组有公共顶点，允许每个顶点任意重复。自由边界热力学极限保留所有不等式。

## 结论

设 $A,B$ 为不交的**标签**列表，$x_i$ 为标签 $i$ 的顶点，$c_i\in\{1,2\}$ 为外腿分量，$S_D=\prod_{i\in D}s^{c_i}_{x_i}$，$G_{ij}=\langle s^1_{x_i}s^1_{x_j}\rangle=\langle s_{x_i}\cdot s_{x_j}\rangle/2$。记 $\mathcal P_\times(A,B)$ 为至少含一条连接 $A,B$ 的边的完美配对集合。则

$$
\boxed{
 |\operatorname{Cov}(S_A,S_B)|
 \le \sum_{P\in\mathcal P_\times(A,B)}\prod_{ij\in P}G_{ij}.
}
\tag{1}
$$

右侧不限制分量。若两组各有偶数个标签，每项至少含**两条**跨组边。常数 $1$ 对各阶相同。格点自旋整体旋转或在同一对正交单位向量上投影后也可用。若给每条腿任意单位向量，可用线性展开，付至多 $2^{(|A|+|B|)/2}$ 的因子。

证明的关键是将一个同色协方差放在两个正交方向的矩之差下，再对每个跨组配对计数。它绕开了对整列投影自旋假定 FKG 的需要。下文把用到的已知分量不等式一并给出，参见 [Qiu, arXiv:2612.26587v1, §7.1 Lemma 7.1 与式 (30)](https://arxiv.org/pdf/2612.26587v1#page=25) 中对 Kunz–Pfister–Vuillermot 比较的证明。式 (1) 的配对计数及其在此处的应用另行推导。

## 分量不等式

记 $X_i=s^1_{x_i}=\cos\theta_{x_i}$，$Y_i=s^2_{x_i}=\sin\theta_{x_i}$，乘积用列表作下标。

* 对任意整数向量 $k,l$，$C_k(\theta)=\cos(k\cdot\theta)$ 满足 $\langle C_k\rangle\ge0$，$\operatorname{Cov}(C_k,C_l)\ge0$。第一条由展开边权并积分得到。第二条把两份独立 Haar 角写成 $a+b,a-b$。这是满的环面同态，推前仍是 Haar。两份 Gibbs 指数的和是 $2\sum_e J_e\cos \nabla_e a\cos\nabla_e b$，两个插入差分别为 $-2\sin(k\cdot a)\sin(k\cdot b)$ 和 $-2\sin(l\cdot a)\sin(l\cdot b)$。将指数按每条边的重数展开，归一化前的协方差成为非负系数乘相同实积分平方之和。这是 Ginibre 的两副本证明。
* 任意 $D,E$ 满足 $0\le\langle X_D Y_E\rangle\le\langle X_D\rangle\langle Y_E\rangle$。取 $r_x=|s^1_x|^2$。给定 $r$ 时两组符号独立，分别是耦合 $J_{xy}t_xt_y$ 的 Ising 模型，第一组 $t_x=\sqrt{r_x}$，第二组 $t_x=\sqrt{1-r_x}$。$r$ 的分布相对于乘积 $\mathrm{Beta}(1/2,1/2)$ 密度正比于两配分函数之积。每个配分函数满足
  $$
  \partial_{t_x}\partial_{t_y}\log Z(t)=
  J_{xy}\langle\sigma_x\sigma_y\rangle_t+
  \operatorname{Cov}_t\!\left(\sum_z J_{xz}t_z\sigma_x\sigma_z,\sum_z J_{yz}t_z\sigma_y\sigma_z\right)\ge0
  \quad(x\ne y).
  $$
  非邻点的 $J_{xy}$ 取零。这里和下文使用有限铁磁 Ising 的 Griffiths 两条不等式。链式法则中两因子同号，因此边缘密度在开立方体上对数超模，连续性给出闭立方体上的格条件。它相对乘积测度满足 FKG。也可逐坐标归纳，固定末坐标后条件分布仍满足格条件，较大末坐标的条件密度相对较小者的比值单调，由低一维正关联得条件均值单调，最后用一维协方差不等式。条件均值 $\mathbb E[X_D\mid r]$ 非负且递增，$\mathbb E[Y_E\mid r]$ 非负且递减，这由显式幅度与对耦合微分后的 Griffiths 不等式得到。条件独立给出所需比较。
* 因而有**同色配对**上界
  $$
  0\le\langle X_D Y_E\rangle\le
  \sum_{P_D,P_E}\prod_{ij\in P_D\cup P_E} G_{ij}.
  \tag{2}
  $$
  确实，对 $i\in D$，微分全局旋转下不变的 $\langle Y_i X_{D\setminus i}\rangle$ 得
  $$
  \langle X_D\rangle=\sum_{j\in D\setminus i}\langle Y_iY_j X_{D\setminus\{i,j\}}\rangle
  \le\sum_{j\in D\setminus i}G_{ij}\langle X_{D\setminus\{i,j\}}\rangle.
  $$
  递推并与异色比较合用即得 (2)。奇数个同色插入由自旋空间反射直接消失。

## 正交方向与跨组配对

先假设所有腿投影在第一方向。令 $n=|A|+|B|=2m$，奇总数时两个协方差项均为零。取 $U=(X+Y)/\sqrt 2$ 与 $V=(X-Y)/\sqrt 2$。正交分量比较、内部 $O(2)$ 不变性和 Ginibre 给出

$$
\begin{aligned}
0\le \operatorname{Cov}(X_A,X_B)
&\le \langle U_A U_B\rangle-\langle V_A U_B\rangle\\
&=2^{1-m}\sum_{\substack{S\subset A\sqcup B\\
 |S\cap A|,|S\cap B|\ \mathrm{odd}}}
 \langle Y_S X_{S^c}\rangle .
\end{aligned}
\tag{3}
$$

展开时 $|S\cap A|$ 必须奇，整体 $Y$ 反射再迫使 $|S\cap B|$ 奇。对每一项套用 (2)。对固定配对 $P$，每条边两端要同色，故给 $m$ 条边各选一种颜色即可。若没有跨组边则 $|S\cap A|$ 不可能奇。若至少有一条，则跨组边中选 $Y$ 的条数必须奇，恰好有 $2^{m-1}$ 种着色，精确消掉前因子。空组协方差为零。这就证明了同色版 (1)。

再处理任意分量。若两组所含 $Y$ 的个数奇偶不同，协方差为零。若都奇，两组均值均零，(2) 中每个配对都必须有一条跨组 $Y$ 边，已得到 (1)。若都偶，则

$$
 S_A=2^{-|A|}\sum_{\epsilon\in\{\pm1\}^A}
 (-1)^{|A_Y|/2}\prod_{i\in A_Y}\epsilon_i\,
 \cos\!\left(\sum_{i\in A}\epsilon_i\theta_{x_i}\right),
 \qquad A_Y=\{i\in A:c_i=2\}.
$$

$S_B$ 同理。逐项 Ginibre 给出非负的余弦协方差，故求绝对值可去掉所有系数的符号，恰好得到 $\operatorname{Cov}(X_A,X_B)$。这一步同时允许角变量重复。证毕。

## 可传给其他模型的部分

* 对 $N=3,4$，固定两条正交分量，Qiu 式 (30) 的两块比较仍成立。式 (2)、(3) 和常数 $1$ 的同色结论原样成立。事实上可先条件于每个自旋在这二维平面的投影长度及其正交补自旋，平面内是有不均匀非负耦合的 XY。余弦比较可用于条件协方差，但去条件时还要处理条件均值。有关全向量的附加论证见后续记录。

## 回到 Ising，保留常数 1

取独立的两份同分布零场铁磁 Ising 自旋 $\sigma,\tau$，在每个顶点令

$$
 X=(\sigma+\tau)/\sqrt2,\qquad Y=(\sigma-\tau)/\sqrt2,
 \qquad r=\mathbf1_{\{\sigma=\tau\}}.
$$

此时 $X^2=2r$，$Y^2=2(1-r)$。而 $U=(X+Y)/\sqrt2=\sigma$，$V=(X-Y)/\sqrt2=\tau$，两者**独立**。式 (3) 的第一个上界因而变为等式，不需连续旋转对称。余下三步给出同一个常数 $1$ 的 (1)，此时 $S_A=\sigma_A$，$G_{ij}=\langle\sigma_{x_i}\sigma_{x_j}\rangle$。

1. 条件于 $r$，非零的 $X,Y$ 是两个互补诱导子图上的独立 Ising 符号乘 $\sqrt 2$，耦合为 $2J$。在缺席顶点补独立符号后，$r$ 相对于均匀乘积测度的密度正比于 $Z(\sqrt{2r})Z(\sqrt{2(1-r)})$，其中 $Z(t)$ 的耦合为 $J_{xy}t_xt_y$，配分函数使用归一化的符号测度。上文对数混合导数证明在连续立方体有效，限制到顶点得到二元 FKG。故有异色负相关与非负混合矩。
2. $X,Y$ 分别满足同色 Wick 上界，二点函数均为 $G$。对 $X$ 的 $2k$ 个标签，展开成 $2^{-k}$ 乘所有 $\sigma,\tau$ 分配方式之和。各副本套用普通 Ising Wick 上界，每个配对可任意分给两份副本，恰好 $2^k$ 种。$Y$ 与 $X$ 同律。普通 Ising Wick 上界只需一次一步的切换，在两副本源为所有剩余标签和空集的总流中，首标签必与某个其他标签相连。对搭档作并集界，逐个切换得到 $\langle\sigma_D\rangle\le\sum_{j\in D\setminus i}G_{ij}\langle\sigma_{D\setminus\{i,j\}}\rangle$。同址标签允许空路径。重复递推即得。此证明亦见 [Qiu, Lemma 7.1](https://arxiv.org/pdf/2612.26587v1#page=25)。
3. 因此 (2) 对 $X,Y$ 成立。$Y$ 整体反号对应交换副本，(3) 的奇偶筛选有效。逐配对计数直接得到 (1)，无需在切换后递推任何连通事件。

统一原理是有一对分量 $X,Y$，异色负相关且各自有 Wick 上界，换至 $45^\circ$ 方向后两组乘积仍非正相关。XY 由内部旋转实现后一个条件，Ising 由两副本独立实现。它还说明企图把所有跨组边分别拿来切换再求和会多付一次跨组配对数。
