# 二分图上消去一侧后的角频率

这里在[向量高度公式](vector-height.md)中取两根空轴。对二分图，可以用一个有界的局部试验精确消掉一侧的 $g$。另一侧的角频率分为两类。其中一类只牵涉一颗星，另一类每个频率给出一个实非负向量和一个实对称、半正定的两步核。后者对角速度的交换子作用在该非负向量上，给出全部待估项。

## 二分图和复变量

取该文的 $d=2,\ k_i=0$，$N\ge4$。沿用 $J,h,m,M,D,K$，任意其余轴上的实场仍允许。图是 $\mathcal A,\mathcal B$ 二分图，写 $b_{ij}=J_{ij}/2$。把高度记作
$$
    z_i=Z_{i1}+\mathrm i Z_{i2},\qquad
    x_i=\begin{cases}\bar z_i&i\in\mathcal A,\\ z_i&i\in\mathcal B,\end{cases}
    \qquad t_i=|x_i|^2 .
$$
在圆周角的独立均匀概率 $d\theta$ 下写实际 $Z$ 边缘律为
$$
       |E(x)|^2\,d\theta\,d\mu_0(t),\qquad
       E(x)=\exp\left(\sum_{i\in\mathcal A,j\in\mathcal B}b_{ij}x_i x_j\right)
                   =\sum_{\nu\ge0}a_\nu x^\nu.
$$
有限正测度 $\mu_0$ 已含归一化因子，不另归一。$a_\nu\ge0$，两侧次数和相等才可能非零，含负次数时按零解释。条件量 $m,M,D$ 都只读 $t$。

令 $f$ 为确定实点权，在每个 $h_i>0$ 的点和它所有邻点取相同值，令
$$
       \Gamma=\tfrac12\sum_{ij}h_i h_j K_{ij}(f_i-f_j)^2 .
$$
最后在柱上只要 $f$ 在两端分别为零和一、只在中段变化即可。用两个实试验合成一个复试验，取
$$
   \lambda_i=(1,\mathrm i) f_i,\qquad
   w_i=(1,\mathrm i) W_i,\qquad
   g_i=2\partial_{\bar z_i}W_i+\sum_j J_{ij}(W_i-W_j) z_j .
$$
复函数的 $\partial_z,\partial_{\bar z}$ 取通常的 $1/2$ 归一。以下 $W_i=f_i$ 于 $h_i>0$ 处。将[向量恒等式 (1)](vector-height.md#结论)对实部及虚部分别用后相加，得
$$
 \begin{aligned}
  \Gamma=\mathbb E\bigg[&
     \sum_{i<j}J_{ij} M_{ij}|W_i-W_j|^2
       +2\sum_{ij}M_{ij}\,\partial_{z_i}W_j\,
                                        \overline{\partial_{z_j}W_i}
                       -\tfrac12 g^* M g\bigg] .
 \end{aligned}                                                        \tag{1}
$$
确实 $R=m^\top g$ 且均值为零，所以 $g^*D g-|R|^2=-g^* M g$。式中交叉导数由 $\sum_{\alpha,\beta}\partial_{i\alpha}w_{j\beta}\overline{\partial_{j\beta}w_{i\alpha}}$ 得到，必须与 $g$ 中的复导数区分。

## 一个有界的试验

对 $i\in\mathcal A$，记
$$
       H_i=\sum_j b_{ij} x_j,\qquad
       D_i^f=\sum_j b_{ij}(f_j-f_i)x_j .
$$
取
$$
    W_i=f_i+D_i^f\int_0^1 x_i e^{-s x_i H_i}\,ds \quad(i\in\mathcal A),
      \qquad W_j=f_j\quad(j\in\mathcal B).
$$
这是 $x$ 的整函数。若 $\sum_j J_{ij}\le C_0$ 对所有点成立，则
$$
       |W_i-f_i|\le C(C_0)\max_{j\sim i}|f_j-f_i| .
$$
整个交叉导数和为零。若 $i\in\mathcal A$ 则 $\partial_{z_i}W_j=0$，若 $i\in\mathcal B$ 则 $W_i$ 常数。又有
$$
 \begin{aligned}
   \partial_{x_i}(E W_i)&=E\sum_j b_{ij} f_j x_j,\qquad
                           g_i=0\qquad(i\in\mathcal A),\\
        \tfrac12 E g_j &=\sum_{i\in\mathcal A}
                       b_{ij}\bar x_i(f_j E-E W_i)\qquad(j\in\mathcal B).
 \end{aligned}                                                       \tag{2}
$$
第一式直接对试验求导即可。

## 两类频率

用 $e_i$ 表示次数向量的单位基，$\nu\ge0$ 表示逐项非负。对 $i\in\mathcal A$ 写 $C_i(\nu)=[x^\nu](E W_i)$，则
$$
 C_i(\nu)=
 \begin{cases}
      f_i a_\nu,&\nu_i=0,\\
      \nu_i^{-1}\sum_k b_{ik} f_k a_{\nu-e_i-e_k},&\nu_i>0 .
 \end{cases}
$$
第二行由 (2)，将 $f_k$ 全换成一给出 $a_\nu$ 本身。因此每一项都是 $a_\nu$ 乘相应点或邻点的 $f$ 值的凸组合。

在 (2) 第二行取角频率 $p=\nu-e_i$。若有负次数，必有且只有 $p_i=-1$，且只能来自该 $i$。这一项为
$$
      b_{ij}\bar x_i (f_j-f_i)\,a_\nu x^\nu,\qquad \nu_i=0 .
$$
所有次数非负时定义
$$
    \mathcal P=\left\{p\ge0:\,
                \sum_{j\in\mathcal B}p_j=1+\sum_{i\in\mathcal A}p_i\right\}.
$$
对 $p\in\mathcal P$，在 $\mathcal B$ 上置
$$
 \begin{aligned}
   v_j^p &=a_{p-e_j},\qquad
   C^p_{jk}(t)=\sum_{i\in\mathcal A}
                    \frac{b_{ij} b_{ik} t_i}{p_i+1},\\
   Y_j^p(t)&=\sum_k C^p_{jk}(t)(f_j-f_k)v_k^p .
 \end{aligned}                                                       \tag{3}
$$
则 $E g_j/2$ 的该频率部分恰为 $x^p Y_j^p$。这只需代入 $C_i(p+e_i)$ 并用 $\bar x_i x_i=t_i$。$C^p$ 的矩阵和各元均非负，$v^p$ 逐项非负，且逐环境有
$$
       (v^p)^\top Y^p=0,\qquad
       \sum_{p\in\mathcal P} t^p(v_j^p)^2
                       =t_j\sum_\nu t^\nu a_\nu^2 .
                                                                    \tag{4}
$$
第一式是实对称矩阵和实对角阵的交换子反对称，第二式只换次数。

## 精确等式与加权误差

对 $i\in\mathcal A$ 定义 $\mathcal B$ 上的向量 $d^i_j=b_{ij}(f_j-f_i)$。把 $M,D$ 限制到 $\mathcal B$ 上时不改字母。置
$$
 \begin{aligned}
   \Omega={}&\mathbb E\sum_{\{i,j\}}J_{ij} M_{ij}|W_i-W_j|^2\\
       &-2\int\sum_{i\in\mathcal A}
                 \sum_{\nu:\nu_i=0}t^\nu t_i a_\nu^2
                         (d^i)^\top M d^i\,d\mu_0 .
 \end{aligned}
$$
第一行使用原图上的 $M$。则
$$
 \boxed{\qquad
    \Gamma=\Omega-2\int\sum_{p\in\mathcal P} t^p
                     (Y^p)^\top M Y^p\,d\mu_0 .
       \qquad}                                                       \tag{5}
$$
由 (1)–(3) 逐角作 Parseval 即得。级数也可直接在闭多圆盘上一致绝对收敛后积分。

令 $\delta_i$ 为从 $i$ 出发两步内走过的任一条边上 $|f_j-f_k|$ 的最大值，空集取零。若耦合度有固定上界 $C_0$，则
$$
 \boxed{\qquad
    |\Omega|+\int\sum_{p\in\mathcal P}t^p
                     \sum_{j\in\mathcal B}m_j|Y_j^p|^2\,d\mu_0
       \le C(C_0)\sum_i\delta_i^2\,\mathbb E m_i .
        \qquad}                                                      \tag{6}
$$
事实上，$i\in\mathcal A,j\sim i$ 时 $|W_i-W_j|\le C\delta_i$，故 $\Omega$ 第一行的估计用 $M_{ij}\le m_i$ 即得。第二行用
$$
     |(d^i)^\top M d^i|\le
       \left(\sum_j b_{ij}m_j |f_i-f_j|\right)^2
                    \le C\sum_j b_{ij}m_j\delta_j^2
$$
及 $\sum_\nu t^\nu a_\nu^2=\int |E|^2d\theta$。再者 $C^p$ 行和一致有界，每元至多 $\sum_i b_{ij}b_{ik}$，故
$$
    |Y_j^p|^2\le C\delta_j^2\sum_{i,k} b_{ij}b_{ik}(v_k^p)^2 .
$$
对 $p$ 求和后用 (4)，即证 (6)。

## 柱上剩下的方向

在[显著传输的同向端场](variational.md#柱上的含义)中取自由最近邻格柱的自然二分，取两根空轴作高度。另有受场轴 $X$，故 $N\ge5$ 足够。让 $f$ 在中间带内变化，离带的两侧留两层，斜率至多 $C/n$。若固定中心异常，$b_n\to\infty$ 是[齐次中间场](../ising-ii/prism/uniform.md)的慢增因子，则 (6) 右侧是 $O(\Gamma/b_n)$。取权范数
$$
         |y|_m^2=\sum_{j\in\mathcal B}m_j y_j^2 .
$$
于是对这些样本必有
$$
 \begin{aligned}
     \int\sum_p t^p\big[(Y^p)^\top D Y^p-
                         |m^\top Y^p|^2\big]\,d\mu_0
                  &=(1/2+o(1))\Gamma,\\
     \int\sum_p t^p |Y^p|_m^2\,d\mu_0
                  &\le C\Gamma/b_n .
 \end{aligned}                                                       \tag{7}
$$
特别是对于任意 $r_n=o(b_n)$，第一行只保留
$-(Y^p)^\top M Y^p>r_n |Y^p|_m^2$ 的部分，仍至少为 $(1/2-o(1))\Gamma$，此处 $r_n\ge0$。这个要求仅涉及 (3) 中两步核作用后的真实向量，不是任意符号的测试。

## 不读高度的表达

(5) 的大和也可以去掉所有连续高度变量，改用点依赖维数的真实球面图。对任意非负整数表 $\alpha$ 令
$$
             B_\alpha=\prod_i\frac{\alpha_i!}{(N/2)_{\alpha_i}},
$$
分母取上升阶乘。第 $i$ 个球面用 $N+2\alpha_i$ 个实分量，只让最初 $N-2$ 个坐标参与作用，这些坐标是 $T,Y,U$，保持它们原来的场和耦合。记配分为 $Z_\alpha$，在此图计算
$$
             M_{jk}^\alpha=\langle T_j T_k-Y_j Y_k\rangle_\alpha .
$$
若原配分为 $Z$，则
$$
            \int t^\alpha M_{jk}(t)\,d\mu_0(t)
                    =B_\alpha\,\frac{Z_\alpha}{Z} M_{jk}^\alpha .
                                                                    \tag{8}
$$
因为去掉 $|E|^2$ 就是删去所有高度之间的边，原高度半径平方先验是 $\mathrm{Beta}(1,(N-2)/2)$。按 $t_i^{\alpha_i}$ 倾斜后得到 $\mathrm{Beta}(1+\alpha_i,(N-2)/2)$，也就是增加 $2\alpha_i$ 个无作用坐标后全部无作用坐标的长度平方。归一化因子为 $B_\alpha$。

写 $Y^p=\sum_i t_i y^{p,i}$，各 $y^{p,i}$ 由 (3) 直接读取。则 (5) 右端被减去的项为
$$
       2\sum_{p\in\mathcal P}\sum_{i,l\in\mathcal A}
        B_\alpha\frac{Z_\alpha}{Z}
             (y^{p,i})^\top M^\alpha y^{p,l},\qquad
             \alpha=p+e_i+e_l .
$$
这里的下标 $\alpha$ 随两颗星的选择一起变化。绝对收敛也可按 (6) 的证明把所有差换成绝对值，再用固定图上的 Cauchy 得到。不应将这些有不同维数的矩阵直接替换为同一矩阵；目前还没有利用 (4) 的正交性排除 (7)。
