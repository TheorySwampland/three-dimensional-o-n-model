# 任意 XY 边界的两项协方差和带插入的阶乘矩

研究推导，待复核。取三维最近邻 XY，$0<\beta\le\beta_c$，$\pi$ 为零场全格自由态，$\eta$ 是**任意** Gibbs 态。用[中性缺损的正弦重数](../../../ising-to-o-n/work/ising-ii/chirality.md)，无需条件极端性、可逼近性或任何空间对称性。下文比较这份有两条无穷路的测度和无插入的两份参考流。比较使用所有非负系数的降阶乘，不声称开边随机序。

## 两种协方差之间的误差

用 $C_a=\cos(a\cdot\theta)$，其中 $a$ 为有限整数荷。写 $D_a=\pi C_a-\eta C_a\ge0$。若 $H$ 为任一非负系数的余弦和，对固定 $a$ 有
$$
 \boxed{\quad
   |\eta(C_a H)-(\eta C_a)\pi H|
       \le \pi(C_a H)-(\pi C_a)\eta H
       =\operatorname{Cov}_\pi(C_a,H)+(\pi C_a)(\pi H-\eta H).
 \quad}                                                          \tag{1}
$$
这里不要求 $H$ 本身非负，只要求系数非负且可和。两边同时作有限条边的非负强度改动时，各读数都在相应的有限重权下计算，(1) 仍然成立。

事实上取[双角正概率表示](../../../ising-to-o-n/work/ising-ii/prism/replica.md#表示)的两份角 $u,v$，使 $\theta=u-v\sim\pi$、$\phi=u+v\sim\eta$ 相互独立。对任何实三角多项式 $F$ 都有 $\mathbb E[F(u)F(v)]\ge0$。有限改动时可在初始有限图先改动，再取同样的极限，只用两图的有限重权。取
$$
       F(u)=\sin(b\cdot u)\cos(a\cdot u),\qquad
       F(u)=\sin(b\cdot u)\sin(a\cdot u).
$$
两次分别得到
$$
  \mathbb E[(C_b(\theta)-C_b(\phi))(C_a(\theta)\pm C_a(\phi))]\ge0 .
$$
这里正弦差消失的原因只是和差恒等式，不需对 $\eta$ 假定反射不变。用 $H=C_b$ 展开后按系数求和，即得 (1)。还可以将最后一项中的 $C_a(\phi)$ 换成 $\cos(a\cdot\phi-\alpha)$，在两次 $F$ 的第二因子中同时将 $a\cdot u$ 改成 $a\cdot u-\alpha/2$ 即可。

令 $D_H=\pi H-\eta H$，则
$$
  -\operatorname{Cov}_\pi(C_a,H)-D_a D_H
    \le \operatorname{Cov}_\eta(C_a,H)
    \le \operatorname{Cov}_\pi(C_a,H)+(\pi C_a+\eta C_a)D_H .
                                                                    \tag{2}
$$
特别下界的误差为**两处缺损之积**。若 $H=C_b$，上界误差也可交换 $a,b$ 后取小者。

## 全部降阶乘的上界

令 $\mathcal M_a$ 为正弦插入的有限重数测度，质量 $D_a$。在边表 $t$ 除有限多处外均为一时，置
$$
    B_t(\theta)=\sum_f\beta(t_f-1)C_f(\theta).
$$
下标 $f=ij$ 表示荷 $\delta_i-\delta_j$。该测度由
$$
 \int t^n\,d\mathcal M_a(n)
      =\pi(C_a e^{B_t})\eta(e^{B_t})-\pi(e^{B_t})\eta(C_a e^{B_t})
$$
定义，见[相位缺损](../../../ising-to-o-n/work/ising-ii/remote.md#带相位和参考归一的重数)。另取两份独立参考有向 Taylor 流，忽略来源和方向，记总重数为 $n$。其律 $\mathbb P_{00}$ 的生成函数为 $(\pi e^{B_t})^2$。第一份另插入 $C_a$ 后的未归一律 $\mathcal N_a$ 生成函数为 $\pi(C_a e^{B_t})\pi(e^{B_t})$，可由自由图上加外腿取极限得到。

给定非负整数表 $k$，仅有限多点非零。记 $(n)_{\underline k}=\prod_f n_f(n_f-1)\cdots(n_f-k_f+1)$。有
$$
 \boxed{\quad
     \int(n)_{\underline k}\,d\mathcal M_a
       \le D_a\,\mathbb E_{00}(n)_{\underline k}
            +2\int(n)_{\underline k}\,
                      (d\mathcal N_a-(\pi C_a)\,d\mathbb P_{00}) .
       \quad}                                                       \tag{3}
$$
最后的积分整体非负。这是针对降阶乘的比较，括号内的测度通常带符号。

确实以每个 $f$ 的 $k_f$ 份有编号的副本组成列表。分配一部分给第一图、其余给第二图，分别把列表上 $\beta C_f$ 的乘积记作 $H,K$。每一个乘积都为非负系数的余弦和。对第一图用 (1)，第二图用 $|\eta K|\le\pi K$ 和参考 Ginibre，得到
$$
\begin{aligned}
 \pi(C_aH)\eta K-\eta(C_aH)\pi K
 &\le D_a\,\pi H\,\pi K
       +2\operatorname{Cov}_\pi(C_a,H)\pi K\\
 &\quad+(\pi C_a)(\pi H\,\eta K-\eta H\,\pi K).
\end{aligned}
$$
在所有分配上求和，末项恰好消去。各生成函数可按 $t_f$ 在一处求导，这就给出 (3)。于是任一由非负系数的降阶乘级数表示的期望同样可比。若只保留 $\mathcal N_a$，右端也至多为 $2\int (n)_{\underline k}d\mathcal N_a$。

## 在远割上不允许有常数量级的额外平均重数

特别在 $a=\delta_x-\delta_y$、$x,y$ 固定且相邻、$D_a>0$ 时，用 $\widehat{\mathcal M}_a$ 表示归一后的测度。则
$$
 \begin{aligned}
     \mathbb E_{\widehat{\mathcal M}_a} n_f
        &\le 2\beta\pi C_f
              +\frac{2\beta}{D_a}\operatorname{Cov}_\pi(C_a,C_f),\\
 \boxed{\displaystyle
     \sum_{f\in\partial Q_R}
        \big(\mathbb E_{\widehat{\mathcal M}_a} n_f
                     -\mathbb E_{00} n_f\big)_+
             \ \le\ C_{\beta,a,D_a} R^{-2(p-1)} .}
 \end{aligned}                                                       \tag{4}
$$
其中 $Q_R$ 居中，切边集记为 $\partial Q_R$，$p>1$ 取自[零场普通二点严格幂](../xy/endpoint.md)。第一行是 (3) 的单枚插入。第二行用
$$
    0\le\operatorname{Cov}_\pi(C_{xy},C_{uv})
            \le C\big(G(x,u)G(y,v)+G(x,v)G(y,u)\big),
       \qquad G(i,j)=\pi C_{ij}.
$$

后式将两个余弦分别拆为两种有向乘积，逐项用[复四点界](../../../ising-to-o-n/work/sector/matching.md)。每项中的内部配对恰由两个期望的乘积抵消。最后切边至多 $C R^2$ 条，得 (4)。

因此若有异态，按[最近邻的严格性](../../../ising-to-o-n/work/ising-ii/prism/strict.md)可以取 $D_a>0$，此时有两条互不相交的无穷路。但与两份参考流相比，它们在每个大割上不能靠增加普通重数的一阶矩而被辨出。这里上界为每边均值之差先取正部再求和。还须控制开边几何、重数间的相关或直接将正弦插入换成可以沿轨道读取的正事件。
