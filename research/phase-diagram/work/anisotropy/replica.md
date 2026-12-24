# 两块圆周的多项式与双副本

**研究推导，待复核。** 四分量球面拆成两块圆周。这里将 [单轴响应](response.md) 所用的两两协方差符号扩大到任意次的副本和差乘积。证明同时展开每个点上两份半径的次序以及两块各自的和角、差角。保留这些系数的正性还可比较点位半径受限的两份副本。

## 允许的读数

在任意有限点集上取各点独立先验
$$
         s_i=(r_i e^{\mathrm i\theta_i},
                  \sqrt{1-r_i^2}\,e^{\mathrm i\phi_i}).
$$
其中 $\theta_i,\phi_i$ 为独立的 Haar 角，$r_i\in[0,1]$ 独立于角，其分布逐点任意。$S^3$ 的均匀先验对应 $r_i^2$ 均匀。取两类函数
$$
 \begin{array}{ll}
 P=\prod_i f_i(r_i)\cos\!\left(\sum_i n_i\theta_i\right),&
             f_i\ge0\text{ 有界非降},\\[2pt]
 Q=\prod_i g_i(r_i)\cos\!\left(\sum_i m_i\phi_i\right),&
             g_i\ge0\text{ 有界非增}.
 \end{array}
$$
频率是任意整数，各类允许再取非负有限线性组合。把任意一批这两类函数以非负系数放入指数，得到概率 $\mu$。例如 $X_i=r_i\cos\theta_i$ 的任一单项式都属第一类，半径乘积乘对应的角差余弦也在各自一类中。故 [四分量易轴](response.md) 属此范围，$J\ge K$ 正是第一块的和角及差角系数都非负所需。

两份独立样本以撇号区分，给定各点无序对 $\{r_i,r_i'\}$，记此条件为 $\mathcal U$。令
$$
  P^+=(P+P')/2,\quad P^-=(P-P')/2,\qquad
  Q^+=(Q+Q')/2,\quad Q^-=(Q'-Q)/2 .
$$
第二类差的次序相反。对任取的有限个这样的量 $B_j$，可重复，
$$
          \boxed{\quad
          \mathbb E_{\mu\otimes\mu}
                      \left[\prod_j B_j\mid\mathcal U\right]\ge0 .
                 \quad}                                             \tag{1}
$$
更强地，把两份指数之和作 Taylor 展开，**每个多重次数的项**在先验下给定 $\mathcal U$ 的条件积分都非负。两份参数允许不同，只要第一份在所有第一类系数上较大、所有第二类系数上较小，均允许相等。

## 逐点展开

先在未加权的两份先验上给定 $\mathcal U$。各点有独立公平号 $\epsilon_i$，第一份半径取较大者时为正。两份半径相等时也引入无作用的公平号。写
$$
        f_i(r_i)=p_i+d_i\epsilon_i,\quad
        f_i(r_i')=p_i-d_i\epsilon_i
                           \qquad(p_i,d_i\ge0).
$$
定义 $E_f,O_f$ 为 $\prod_i(p_i+d_i\epsilon_i)$ 的偶数次和奇数次部分，两者关于 $\epsilon$ 都有非负系数。对递减的 $g_i$ 同样用非负的半和及半差，但第一份半径的乘积为 $E_g-O_g$，第二份为 $E_g+O_g$。

取独立 Haar 角 $\alpha,\gamma$，写 $\theta=\alpha+\gamma$、$\theta'=\alpha-\gamma$，所得两份仍为独立 Haar 角。第二块用另外一组独立角 $\eta,\xi$。在下式中，$cc,ss$ 代表同一频率作用在相应的两列新角上所得的两个余弦或两个正弦之积。例如第一块的 $ss$ 为 $\sin(n\cdot\alpha)\sin(n\cdot\gamma)$。于是
$$
 \begin{aligned}
       P^+&=E_f\,cc-O_f\,ss,&
       P^-&=O_f\,cc-E_f\,ss,\\
       Q^+&=E_g\,cc+O_g\,ss,&
       Q^-&=O_g\,cc+E_g\,ss .
 \end{aligned}                                                       \tag{2}
$$
每一项对符号积分只保留逐点偶次。每一块的角积分都是某个实积分的平方。唯一可能的负号来自第一块的 $ss$，而当这些因子的个数为奇数时对 $\alpha\mapsto-\alpha$ 为奇，实积分正好为零。故所有乘积在给定无序对的先验下均有非负积分。

两份加权作用的总和是 $P^\pm,Q^\pm$ 的非负线性组合。指数的绝对收敛展开可逐项积分，即得 (1)，并给出所称系数符号。参数不同时，次数是指这份非负线性组合中的次数。

## 可支付的条件变化

相同参数下，取一对同类差或不同类差，(1) 给出对应的协方差非负或非正。不只对原测度如此。给定无序对后，任意有界乘子 $\Psi(\mathcal U)$ 的模不超过一时，
$$
 \left|\mathbb E_{\mu\otimes\mu}
        \left[\Psi(\mathcal U)\prod_j B_j\right]\right|
                     \le\mathbb E_{\mu\otimes\mu}\prod_j B_j .
$$
特别地，令 $\psi=\prod_i\psi_i(r_i)$，$|\psi_i|\le1$，使用 $\Psi=\psi\psi'$ 得
$$
 \left|\mu(PQ\psi)\mu(\psi)-\mu(P\psi)\mu(Q\psi)\right|
                  \le \mu(P)\mu(Q)-\mu(PQ).
$$
同类时右端改为协方差。这个读数与 [圆周上的逐点交换](../../../ising-to-o-n/work/lee/exchange.md#无序对上的正测度) 同型。给定各点半径、逐点以任意非负权重新加权半径，都可直接作为新先验使用。

这里给定的是两维投影的半径，并未给定 $|X_i|$。若进一步指定 $|X_i|$，角积分一般不再具有 (2) 中两个相同实积分的形式。本证明没有给单轴振幅的格条件，也没有把每个平方中的正弦差分解为逐配对的非负项。
