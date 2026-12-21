# 同一张零场整数表上的两种零点尺度

沿用[匹配](matching.md)的整数表概率 $\pi_{\beta_n}$ 及符号，取该文 (7) 的参数。$k$ 始终按零场抽取。固定 $N\ge2$，写 $b=\sqrt\beta\,m_*(\beta)$，$A=(A_a(k))_{a=1}^N$，$|A|$ 是欧氏长度。列匹配多项式 $R_{k_a}$ 在正虚轴的零点依次为 $\mathrm i\tau_{a,j}$，由小到大计重数，不够时补 $+\infty$。以下为研究证明，待复核。

## 结论

令 $e$ 为均匀球面方向，则
$$
      A\ \Rightarrow\ b (|e_a|)_{a=1}^N,\qquad
      |A|\longrightarrow b\quad\text{于任意有限阶平均}.              \tag{1}
$$
对每个固定 $j\ge1$，
$$
 \boxed{\quad
      \frac1{V\tau_{a,j}}-
                   \frac{A_a}{(j-1/2)\pi}
                         \longrightarrow0\quad\text{依概率}.
 \quad}                                                             \tag{2}
$$
对**任意** $u_n\downarrow0,\ V u_n\to\infty$，每个固定的 $t>0$，
$$
 \boxed{\begin{aligned}
   \frac{\log R_{k_a}(t u_n)}{V u_n}-t A_a &\longrightarrow 0,\\
   \frac{L_{k_a}(t u_n)}{V u_n}-t A_a &\longrightarrow 0,\\
   \frac{\#\{j:\tau_{a,j}\le t u_n\}}{V u_n}
                                  -t A_a/\pi &\longrightarrow 0 .
 \end{aligned}}                                                     \tag{3}
$$
三式均依概率收敛，在 $t$ 的每个正紧区间上一致。这里的 $A_a$ 可随体积随机变化。结论是先给零场的次数、再平均所有配对所得的标量多项式的零点律，不是全模型配分函数的零点定理。

## 条件下只剩符号

由[高斯耦合及 (2)](matching.md#一张整数表)，
$$
  W\ \overset{\rm law}=\sqrt{\beta_n}\bar s+(\kappa V)^{-1/2}G,
     \qquad
  A_a^2=\mathbb E[W_a^2\mid k]-1/(\kappa V),
$$
$G$ 为独立标准正态向量。因此 $W\Rightarrow b e$，有全部固定阶矩收敛。给定 $k$ 后各 $W_a$ 独立，从而
$$
    \sum_a\mathbb E\operatorname{Var}(W_a^2\mid k)
                     \le\operatorname{Var}(|W|^2)\longrightarrow0 .
$$
故 $|W_a|-A_a\to0$ 于均方，得到 (1)。这里若只知道给定整表后每列都反号对称，没有独立性，便不能用模长集中逐列恢复平方。

对任意 $C<\infty$，
$$
   \sup_{z\in\mathbb C,\ |z|\le C}
             |R_{k_a}(z/V)-\cosh(z A_a)|\longrightarrow0
                          \quad\text{于一阶平均}.                    \tag{4}
$$
事实上 (2) 的高斯平移公式在复平面仍成立，反号对称使指数可换为双曲余弦。用 $|W_a|-A_a$ 的均方误差及两个变量的一致指数矩即可。对 $A_a$ 的界可用条件 Jensen，取凸函数 $x\mapsto e^{c x}$ 作用于条件二阶矩，$n$ 充分大时 $\mathbb E e^{c W_a^2}$ 一致有界。由 (4) 得 (2)，具体可在 $A_a$ 有界的集合里用子列紧性。若确定性子列有 $A_a\to r>0$ 且 (4) 的误差在紧集趋零，前 $j$ 个零点分别趋近于 $\cosh(rz)$ 的对应单根。若 $r=0$ 则每个紧集最终没有根。

## 由所有实方向取得逐列上界

以下省略 $u_n$ 的下标。写
$$
         P_a(t)=\frac{\log R_{k_a}(tu)}{Vu},\qquad t\ge0 .
$$
高斯平移公式及 $\cosh x\ge e^{|x|}/2$ 给出
$$
      P_a(t)\ge t\,\mathbb E[|W_a|\mid k]
                    -\frac{\log 2}{Vu}-\frac{t^2 u}{2\kappa}
               = t A_a-o_{\mathbb P}(1).
$$
另一方面对每个固定 $v\in[0,\infty)^N$ 和 $\epsilon>0$，
$$
    \Pr\left(\sum_a P_a(v_a)> b |v|+\epsilon\right)
                        \le \exp(-\epsilon V u/2)
$$
在充分大体积成立。直接用[匹配 (1)、(7)](matching.md)和指数 Markov。故每个有界立方体上
$$
                 \sum_a P_a(v_a)\le b |v|+o_{\mathbb P}(1)
$$
一致成立，取有限网格再从上取整即可，因 $P_a$ 非降。

固定 $a,t>0$，选取 $v_a=t$。若 $A_a\ge\delta>0$，让 $v=tA/A_a$，由 $|A|\to b$，上界右端与 $v\cdot A$ 相差 $o_{\mathbb P}(1)$。扣除其余各列的下界即得 $P_a(t)\le t A_a+o_{\mathbb P}(1)$。在 $b>0$ 时由 (1) 送 $\delta\downarrow0$，被舍掉的概率趋零。在 $b=0$ 时直接令其余分量为零。这证明了 (3) 第一式。$\lambda\mapsto P_a(e^\lambda)$ 凸，用两边割线即得第二式，因对应导数是 $L_{k_a}(t u)/(Vu)$。各式对紧区间的一致性仍可用单调性。

## 计数

用[匹配 (4)](matching.md#增添一对顶点)，对第 $a$ 列取有限测度
$$
        \rho_n=\frac1{Vu}\sum_{j:\ \tau_{a,j}<\infty}
                       \frac{\delta_{\tau_{a,j}/u}}{1+(\tau_{a,j}/u)^2}
$$
于紧化的 $[0,\infty]$。其质量为 $L_{k_a}(u)/(2Vu)$，且
$$
       \int \frac{2t^2(1+x^2)}{t^2+x^2}\,d\rho_n(x)
                  =\frac{L_{k_a}(tu)}{Vu}=t A_a+o_{\mathbb P}(1).
$$
测试函数的线性包在连续函数中稠密。取 $t=1$ 得常数，其余给 $(t^2+x^2)^{-1}$，由差商得到 $(1+x^2)^{-1}$ 的任意幂。故对每个连续测试，$\rho_n$ 与 $A_a\,dx/(\pi(1+x^2))$ 的积分之差依概率趋零，后者在上式的积分恰为 $t A_a$。用连续上下逼近测试 $(1+x^2)\mathbf1_{[0,t]}$ 得最后一式。

## 两温度需要逆向改变多少次

取 $0<\alpha<\theta$，记 $b_s=\sqrt s\,m_*(s)$。使用逼近模型在两个温度的**同一个** $K$ 上抽表 $k^\alpha,k^\theta$，耦合任意。若 $b_\alpha>b_\theta$，存在常数 $c>0,\ D<\infty$，使任意 $d\ge D$ 以及充分大偶边长上，
$$
 \boxed{\qquad
   \Pr\left(\sum_{x,a}(k_{xa}^\alpha-k_{xa}^\theta)_+
                              \ge c V\right)\ \ge\ 9/10 .
 \qquad}                                                            \tag{5}
$$
$9/10$ 可换为任一固定小于一的正数，常数允许依赖它。特别地，一旦发生重入，不能只增添访问并容许均值 $o(V)$ 次的删除。这里改变的是整张次数表，包含了对角配对。

确实，由 (1)、(3) 的第二式和对角选列，可以取一个充分小的**固定** $u>0$，使两份表都以至少 $19/20$ 的概率有
$$
      \left| \frac{\|(L_{k_a^s}(u))_a\|_2}{Vu}-b_s\right|
                                 < (b_\alpha-b_\theta)/4
$$
对所有充分大的 $n,d$ 成立。若不能如此，就能选出 $u_j\downarrow0$，再选 $n_j,d_j\to\infty,\ n_j^3 u_j\to\infty$ 的反例。由[增量 (5)](matching.md#为什么同时保留一种逼近)，逐坐标取两表最大值，从 $\theta$ 表出发每增一次，欧氏长度至多增二，且最终长度至少达到 $\alpha$ 表的长度。这就得到 (5)，可取 $c=u(b_\alpha-b_\theta)/4$。

逆温改变后的密度比只读 $T=\sum_{x,a} k_{xa}$，此和本身随逆温随机增大。(5) 要求即便密度比有这种形式，仍必须有体积阶的反向移动。尚不能由总和的顺序控制各个坐标的顺序。
