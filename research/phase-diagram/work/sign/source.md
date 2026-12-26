# 给定全体垂直投影后只用实际接触数的一阶矩

**研究推导，待复核。** 固定任意有限 $N\ge2$、$\beta>0$ 与轴 $e$。三维最近邻零场，取任意 Gibbs 态 $\eta$，按[实际开边](subspace.md)扩张。记 $C$ 为正、负无穷簇间的全部最近邻接触边，$p_a=\widehat\eta_e(a\in C)$。取任意有限立方盒 $D$，给定[外部记录](contact.md#只给定外部记录)及**盒内全部垂直投影**。写
$$
              h_D=Z_-/Z_+
$$
为这时的符号配分比，分子使用原有无穷外簇号，分母将它们同号化。任取有限边集 $K$，则
$$
  \boxed{\quad
       \widehat\eta_e\{h_D<\tfrac12 e^{-2\beta |K|}\}
             \le 4 \sum_{a\notin K:\,a\text{ 触及 }D}p_a .
       \quad}                                                       \tag{1}
$$
特别地，$\widehat\eta_e|C|<\infty$ 即推出 $1/h_D$ 一致紧。这里没有对接触的位置另加权。只要求固定投影后对数比有界时，也可以减轻[先前熵估计](entropy.md)中的位置权。

这没有给出积分全部垂直投影后的配分比下紧。原投影律与同号化投影律的密度比本身还需控制，见末节。

## 一份无源图和一份两源图

取有限符号图，令 $P,M$ 为两个端点，允许重边。不参与连通检验的自环可删。端点已分别把两组指定点缩成单点，仍不把两端并在一起。取强度 $t_a>0$，$b_a=\tanh t_a$。写 $\langle\cdot\rangle^0$ 为两端也自由的符号期望，$r=\langle\sigma_P\sigma_M\rangle^0$，$\Pr_-$ 为钉异号时的实际开边边缘。则
$$
    h=\frac{1-r}{1+r},\qquad
    \boxed{\quad
      r\le \sum_{a=x\to y} b_a\,\langle\sigma_y\sigma_M\rangle^0\,
                   \Pr_-(x\leftrightarrow P,\ y\leftrightarrow M) .
      \quad}                                                       \tag{2}
$$
和对每条边的两个定向取。特别地 $1-h\le 2\,\mathbb E_-|C_\omega|$，其中 $C_\omega$ 只计两端开簇之间的接触。第一式由自由端点的四种符号概率直接得到。

按[偶子图与独立加边](entropy.md#编号局部化的偶子图比较)，记 $b^I=\prod_{a\in I}b_a$，$A_S=\sum_{\partial I=S}b^I$。取无源图 $I$ 权 $b^I/A_\varnothing$，并上各边以概率 $b_a$ 独立加入的集合 $B$。令 $f(H)=\mathbf1_{\{P\not\leftrightarrow M\text{ 于 }H\}}$。给定 $f(I\cup B)=1$ 时，$I\cup B$ 具有 $\Pr_-$ 律。事实上原图是两端自由的随机簇，再钉异号只要求两端不相连，且在此事件上两端号独立公平。

再取一份 $\partial J=\{P,M\}$ 的图，给它权 $b^J/A_\varnothing$，**不归一**。由 Ising 高温展开，其总质量是 $r$。以下始终只计 $f(I\cup B)=1$ 的样本。在 $I\triangle J$ 中确定地选取一条从 $P$ 到 $M$ 的简单路，只用对称差作选择。把这条路按从 $P$ 出发的次序逐边在两图之间移交。终点时第一图有奇点 $P,M$，故必将它们连通。取第一次使第一图并上 $B$ 后连通的步骤，边记为 $a=x\to y$。这一步以前的两份图记为 $H,L$。必有
$$
 \begin{gathered}
       a\notin H\cup B,\qquad a\in L,\qquad
       \partial H=\{P\}\triangle\{x\},\qquad
       \partial L=\{M\}\triangle\{x\},\\
       f(H\cup B)=1,\quad
       x\leftrightarrow P,\quad y\leftrightarrow M\quad\text{于 }H\cup B .
 \end{gathered}
$$
这里 $x$ 必在 $P$ 端，因 $H$ 的奇点已经保证这条连通。给定 $H,L,a$ 可由 $H\triangle L$ 恢复原先选的路，再翻回该边以前的前缀，恢复 $I,J$。且 $b^I b^J=b^H b^L$。

固定有向边 $a$，去掉 $L$ 中的 $a$，对剩余图求和后至多给出 $b_a A_{\{M\}\triangle\{y\}}$。另一方面把 $H$ 并上原 $B$，对任一指定并图，容许的有源子图数不超过其无源子图数，见[式 (3)](entropy.md#编号局部化的偶子图比较)。因此这份权至多给出两端自由的随机簇在上述不连和两组连通事件上的概率。两边同除以自由随机簇不连的概率，就得到 (2)。

与两份无源图之间的欧拉回路比较相比，此处额外图特意取两端作源，每一步的奇点表只由有向边确定，不再对回路的起点另行付费。

## 先读取任意有限边集

令 $\phi_+$ 为同号化的开边边缘，则 $h=\phi_+(f)$，$\Pr_-=\phi_+(\cdot\mid f=1)$。只读取 $K$ 上的开闭，在 $\Pr_-$ 可达的记录 $w$ 上，记
$$
                      h(w)=\phi_+(f\mid w) .
$$
把所读的开边缩点、闭边删去，剩余图仍有两组端点，故可用 (2)。每条剩余边成为接触的判据与读以前相同。于是
$$
          \mathbb E_-[1-h(w)]\le
                           2\sum_{a\notin K}\Pr_-(a\in C_\omega).
                                                                    \tag{3}
$$
由同号化随机簇的正关联，$h(w)$ 至多为全部所读边都关时的条件不连概率。也可直接用单边概率比较，加入开边识别只会增加剩余图的连通，同时还允许经过该开边。所读边全关的概率至少为 $\exp(-2\sum_{a\in K}t_a)$，故
$$
                      h\ge e^{-2\sum_{a\in K}t_a} h(w).
$$
对 (3) 用 Markov，再按真实的全部投影及外部记录平均即得 (1)，只须读取 $K$ 中触盒的边。收缩的外部有限簇可有大度数，不影响 (2)。外部某一号缺席时直接令 $h=1$。

还可给边任意互异的正整数编号 $l_a$，按编号顺序读开闭，则
$$
               \widehat\eta_e[-\log h_D]\le
                      C_\beta\sum_{a:\,a\text{ 触及 }D}l_a p_a .    \tag{4}
$$
事实上在每一步剩余图中，令 $u$ 为读下一条边以前的条件不连概率，$s_-,s_+$ 为两律开这条边的条件概率。由正关联有 $0\le s_-\le s_+\le 1-e^{-2\beta}$。又由全概率有 $s_+-s_-\le1-u$。故这一步两点分布的相对熵至多
$$
      (1-s_-)\log\frac{1-s_-}{1-s_+}
                           \le e^{2\beta}(1-u).
$$
在真实过去上取平均，用 (3) 估计剩余边，再按相对熵链相加便得 (4)。每条尚未读取的边最多被计入 $l_a$ 次。用接触概率递减排序，$\sum_a\sqrt{p_a}<\infty$ 已可得右端一致有界。确实对正概率边有 $j\sqrt{p_{(j)}}\le\sum_a\sqrt{p_a}$，可用偶数编号给它们。

## 留下的是哪一部分

只给定外部记录 $W$ 时，写 $\mu,\nu$ 为异号和同号化后盒内垂直投影律，$q=\mathcal Z_-/\mathcal Z_+$。有
$$
            d\mu=(h_D/q)\,d\nu,\qquad q^{-1}=\mu[1/h_D] .
$$
式 (1) 使 $1/h_D$ 在原律下一致紧，未控制最后一个期望。它允许把[平方根密度证明的条件 (4)](double.md#积分长度后的密度比紧性)首条换为 $\widehat\eta_e|C|<\infty$。实际只需将其中 $\mu[-\log h_D]/\log(1/\delta)$ 换为 $\mu(h_D<\delta)$，直接使用 (1)。第二条控制条件二点差的假设仍需另证。特别地，本页尚不能只靠实际接触的一阶矩识别任意 Gibbs 态。
