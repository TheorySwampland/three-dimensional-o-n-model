# 以删点代价最小化零场磁化率

研究推导，待复核。三维最近邻 XY。将[正场闭迹损耗](../../../ising-to-o-n/work/xy-threshold/closed.md#两个场强之间的损耗)在有限图取零场二次项，可选择一组确定性删点，使剩余图的**每一行**磁化率低于指定门槛。在假设温带内，这样的删点密度比门槛平方根的倒数小一个可和因子，且每个小盒内的删点数至多是其表面积的常数倍。

## 有限图与单点行和

给定任何有限零场铁磁 XY 图 $V$。把 $S\subseteq V$ 和所有触 $S$ 的边删去，写
$$
       X_x(S)=\sum_{y\notin S}G^{V\setminus S}(x,y),\qquad
       B_x(S)=\sum_{y\notin S}G^{V\setminus S}(x,y)^2,\qquad
       U(S)=\sum_{x\notin S}X_x(S).
$$
$G$ 记点积，故未删点在自身的读数是一。对删去的 $x$ 将其整行置零。任取 $\lambda>0$，选取
$$
         S_\lambda\in\mathop{\mathrm{argmin}}_{S\subseteq V}
                              \{ U(S)+\lambda |S|\}.
$$
有
$$
         \boxed{\qquad X_x(S_\lambda)^2
                                 \le 2\lambda B_x(S_\lambda)
                           \quad (x\in V).\qquad}                     \tag{1}
$$
这里不需要各个 $\lambda$ 的极小集彼此嵌套。

事实上，在任意 $S$ 的剩余图上取根为 $x\notin S$ 的零场闭迹，$D$ 为其访问点集，含根，$\mu_x$ 为闭迹概率。用[闭迹公式 (1)–(4)](../../../ising-to-o-n/work/xy-threshold/closed.md)和[最后配对一个点](../../../ising-to-o-n/work/xy-threshold/erasure/pairing.md#命中与该点耗时)，有
$$
          \mu_x(y\in D)=G^{V\setminus S}(x,y)^2,
          \qquad X_x(S)^2\le
                  2\mathbb E_{\mu_x}[U(S)-U(S\cup D)] .              \tag{2}
$$
第一式对 $y\ne x$ 用零场 $2T_{xy}^2=G(x,y)^2/2$ 为平均耗时、命中时平均耗时 $1/2$，$y=x$ 直接成立。为证第二式，在剩余图从零场增至均匀场 $h$。记 $P_h(S)=\log Z_h(V\setminus S)-\log Z_0(V\setminus S)$。由闭迹损耗式及普通键和场的单调性，把轨迹上的剩余半径一律改成零会放大损失，因此
$$
       M_x(S,h)^2\le 2\mathbb E_{\mu_x}
                              [P_h(S)-P_h(S\cup D)] .
$$
有限图有 $M_x(S,h)=h X_x(S)/2+O(h^3)$，$P_h(S)=h^2 U(S)/4+O(h^4)$，按点集取最大误差也成立。比较二次项得到 (2)。在 $S=S_\lambda$ 时由极小性，右端不超过 $2\lambda\mathbb E|D|=2\lambda B_x(S)$，即 (1)。

## 三维无序区的密度

固定 $\beta<\beta_c$ 并假定全格自由核 $G$ 满足
$$
         d_n=2^{-2n}\sum_{Q_{2^n}}G(x),\qquad \sum_{n\ge0}d_n<\infty .
                                                                        \tag{3}
$$
三维假设开温带内由[内壳估计](../../../ising-to-o-n/work/os/temperature.md)有此性质。有限图取整格的任意有限诱导子图，所有最近邻耦合均为 $\beta$。置
$$
    a_n=\left(\sum_{k=0}^n 2^{k-n}d_k^2\right)^{1/2},\qquad
    D_n=\sum_{m\ge n} 2^{n-m} a_m .
$$
有 $d_n\le a_n\le D_n$，且两新序列均可和，因为平方和开方至多为绝对值和。

在 $R=2^n,\lambda=R^3$ 时，(1) 给出
$$
      \boxed{\qquad
           \max_{x\in V}X_x(S_{R^3})\le C R^2 a_n,\qquad
           \frac{|S_{R^3}|}{|V|}\le \frac{C D_n}{R}.
      \qquad}                                                        \tag{4}
$$
常数不依赖 $V,n$。因此删去的比例和剩余最大行和平方根的乘积至多 $C D_n\sqrt{a_n}\to0$。

为证，先允许 $\lambda\in[R^3,8R^3]$。由自由单调性和[轴向位置比较](../../../ising-to-o-n/work/infrared/scale.md)，$G$ 在半径 $2^k$ 至 $2^{k+1}$ 的壳上至多 $C d_k/2^k$，从该壳向外仍有同一上界。故
$$
          B_x(S)\le C R a_n^2+C R^{-1} d_n X_x(S).
$$
代入 (1) 解二次式即得第一项上界。为得第二项，写
$$
   f(\lambda)=|V|^{-1}\min_S\{U(S)+\lambda |S|\}.
$$
这是分段线性凹函数。可微处有
$$
        -\frac d{d\lambda}\frac{f(\lambda)}\lambda
           =\frac{U(S_\lambda)}{|V|\lambda^2}.
$$
$f(\lambda)/\lambda$ 在无穷远趋零。用刚才对每个二进尺度求得的行和界，从 $R^3$ 积到无穷得到
$$
 \frac{|S_{R^3}|}{|V|}
       \le\frac{f(R^3)}{R^3}
       \le C\sum_{m\ge n}2^{-m} a_m= C D_n/R .
$$
这里对极小集的选择无需可微，因为左边只用非负性。

## 每个平移盒中的删点数

取 $1\le L\le R$，$A=z+Q_L$。不论删点集在盒中如何分布，极小性还给
$$
                |S_{R^3}\cap A|\le C (1+L)^2.                       \tag{5}
$$
确实保留 $A$ 外的原删点，把 $A\cap V$ 内部全部恢复，但删去 $\partial A\cap V$。这至多新付 $C R^3 (1+L)^2$ 的价格，恢复的内部已经和外部隔离。外部行和之和不增，内部至多增加 $C(1+L)^3 X_L$，其中 $X_L=\sum_{Q_L}G\le C(1+L)^2$。极小性给
$$
       R^3 |S_{R^3}\cap A|
        \le C R^3(1+L)^2+C(1+L)^3 X_L ,
$$
由 $L\le R$ 得 (5)。特别由 (3) 和 (5)，这些点在任意中心看去的远处平方和一致很小，
$$
    \sup_{z,V}\sum_{\substack{x\in S_{R^3}\\ 2^k\le|x-z|_\infty\le R}}
           G(x-z)^2\le C\sum_{j\ge k}d_j^2 .
                                                                        \tag{6}
$$
上界不要求 $z$ 本身在剩余图中。

## 整格点集

对每个 $n$ 分别在越来越大的自由盒取上述极小集。从均匀内点看向整张删点指示表，沿子列取局部极限，可得平移不变随机集合 $S^{(n)}$。它的密度至多 $C D_n/R$，且几乎必然 (4) 的最大行和界、(5) 和 (6) 对每个中心成立。这里行和用余下诱导图的自由极限。理由是固定小窗上的有限诱导图行和只读删点表有限多个位置，位于大盒内部时由单调性受 (4) 控制，故极限律下每一固定窗也受控制。再对可数个平移和窗大小取交集，行和随窗单调增加。

这是对**存在**一类删点布局的上界。没有证明独立删点也能达到 (4)。若有假设温带，[一键降耦合的独立删边耐受性](dilution.md#独立删边)说明即使每键以足够小但固定的概率独立删去，平均磁化率仍发散。两个结论之间的差别在于允许布局的相关性。还需说明这样的稀薄布局不可能在一个较高温度参数上把所有行和压到 (4) 的量级，或给出其它排除机制。
