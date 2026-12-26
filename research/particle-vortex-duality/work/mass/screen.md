# 用正场的横向质量增量检验热磁可见性

**研究推导，待复核。** 三维最近邻自由 XY。固定 $0<b<\beta_\chi$，以 $G(x)=\mathbb E_b[s_0\cdot s_x]$，$\chi=\sum G$，$m=m_{\rm ax}(b)>0$ 记零场量。实场 $h\ge0$ 按 $h\sum_x X_x$ 进入 Gibbs 指数，$X=\cos\theta$，$Y=\sin\theta$。令
$$
     K_h(0,x)=\mathbb E_{b,h}[Y_0Y_x],\qquad
     m_T(h)=\sup\{s\ge0:\ \sum_x e^{s|x_1|}K_h(0,x)<\infty\}.
$$
则 $K_0=G/2,\ m_T(0)=m$。定义
$$
                       L_b=\sum_x (1+|x|_\infty)^3 G(x).
$$
不需要柱曲率、临界磁尺度、热预测或能量场。对任意 $0\le h\le H$，有
$$
     \boxed{\qquad
      0\le\log\frac{m_T(H)}{m_T(h)}
          \le C(H^2-h^2)L_b,\qquad
           L_b\le C(1+m^{-3})\chi .
     \qquad}                                                        \tag{1}
$$
常数与温度、场值无关。最后一项由[整层正谱的几何尾](limit.md#同一格距和磁单位)直接得到。首项要在所有可能的削弱历史上做相对估计。

## 三枚自由标签中的远端

取任意有限自由子图，允许各普通边弱于 $b$。令 $C_{ij}=\mathbb E[X_iX_j]$ 为该图的零场单色核，取 $0\le f_j\le1$，$F=\sum f_j X_j$，$c_i=\sum f_j C_{ij}$。对所有根 $i$，
$$
              0\le -\kappa(X_i,F,F,F)\le C c_i L_b .                \tag{2}
$$
这里 $\kappa$ 为四阶累积量。特别地，局部的 $c_i$ 可远小于全格磁化率。

由[同色 Wick 和余弦 Ginibre](../../../ising-to-o-n/work/os/cluster.md#分量不等式)，
$$
   0\le -\kappa(X_i,X_j,X_k,X_l)
       \le C_{ik} C_{jl}+C_{il} C_{jk}.
$$
上界将 $\mathbb E[X_i X_j X_k X_l]$ 下压到 $C_{ij} C_{kl}$，因为一对余弦的乘积有非负余弦展开。三枚标签 $j,k,l$ 可任选哪枚作 $j$。令 $D$ 是它们的最大范数直径，选 $j$ 使其距另外两枚都至少 $D/2$。确实取实现直径的一对，至少一个端点离第三枚有此距离。

以第一项为例，给定 $k,l,j$ 中的 $k$ 与 $l$ 后，$j$ 的距离还要满足 $|l-k|_\infty\le 2|j-l|_\infty$。先固定 $k$，再固定 $z=j-l$。此时 $l$ 至多有 $C(1+|z|_\infty)^3$ 种选法，且 $C_{jl}\le G(z)/2$。故这一项带 $f_j f_k f_l$ 的总贡献至多 $C c_i L_b$。第二项同理，三种排法只多常数。允许重合点，证得 (2)。若先把含根的因子换成全格核，就无法得到后面的逐状态结论。

## 作用于连续吸收路径

从上述有限图出发，任取 $0<p_x\le1$，把普通耦合改为 $p_x p_y J_{xy}$，并取 $f_x=p_x$。记场 $hf$ 下 $X_i$ 的均值为 $M_{p,i}(h)$。由[逐点 Stieltjes 表示](../../../ising-to-o-n/work/lee/response.md#单点谱表示)，
$$
       \frac{M_{p,i}(h)}h=\int\frac{d\rho(y)}{1+h^2y},
           \qquad \rho\ge0,\quad
       \int d\rho=c_i,\quad \int y\,d\rho\le C c_i L_b ,
$$
首矩用了 (2)。于是对 $h>0$ 有
$$
 \begin{aligned}
    0\le 1-h\,\partial_h\log M_{p,i}(h)
       &=2h^2\frac{\int y(1+h^2y)^{-2}\,d\rho}
                    {\int (1+h^2y)^{-1}\,d\rho}
        \le C h^2 L_b.                                             \tag{3}
 \end{aligned}
$$
最后先删去分子中的一个逆因子，再用 $y$ 与 $(1+h^2y)^{-1}$ 负相关。对全部 $p$ 用同一 $L_b$。附带有
$$
        \frac{c_i}{1+C h^2 L_b}
                  \le \frac{M_{p,i}(h)}h\le c_i
$$
由 Jensen 即得。

从未削弱的图和指定起点出发，运行[连续展开的横向吸收路径](../../../ising-to-o-n/work/large-charge/clock.md#将一步标记连续展开)。任一中间时刻都允许按径向参数连续停止，并以当前 $p,i$ 重新开始。沿路径用 $D$ 表全场乘磁化的总损失，即从起始到终止 $h\sum_x p_x M_{p,x}(h)$ 的下降量。它连续不减。由[逐点剩余量 (4)](../../../ising-to-o-n/work/large-charge/clock.md#条件剩余量与终点)及 (3)，任一中间状态的剩余条件期望满足
$$
            \mathbb E_{p,i}D_{\rm rem}
              =1-h\,\partial_h\log M_{p,i}(h)
                          \le \alpha(h),\qquad \alpha(h)=C h^2 L_b .
$$
重新开始只涉及路径上的正参数，零标记的零测集可忽略。

为说明变化的系数如何积分，固定 $h>0$。记 $\mu_h=\mathbb E_h D$，在累计达到 $s$ 时停住，得 $\mathbb E_h(D-s)_+\le\alpha(h)\mathbb P_h(D\ge s)$。随 $s$ 作绝对连续微分，故左端至多 $\mu_h e^{-s/\alpha(h)}$。给任一与场值无关的路径事件 $E$，概率为 $q_h>0$，取 $s=-\alpha(h)\log q_h$，有
$$
    \mathbb E_h[D\mid E]\le-\alpha(h)\log q_h+\mu_h .
$$
[路径的对数导数](../../../ising-to-o-n/work/large-charge/clock.md#连续停时与事件微分)于是给
$$
           \partial_{\log h}\log q_h
                     =\mu_h-\mathbb E_h[D\mid E]
                     \ge\alpha(h)\log q_h .
$$
在 $h,H$ 间积分，另对补事件使用同式，有
$$
          q_h^a\le q_H\le 1-(1-q_h)^a\le a q_h,
                    \qquad a=\exp[C(H^2-h^2)L_b].                   \tag{4}
$$
已吸收积分的 $1/2$。零概率和满概率可直接处理。

对终点事件先在每一有限盒令 $h\downarrow0$。终点律正是从原点发出的横向核除以其总和，零场极限也成立。再送盒至全格，因 $0\le K_h^\Lambda(0,x)\le G(x)/2$，可用可和支配。故 (4) 适用于这张全格终点分布下的每一事件，允许 $h=0$。最后取终点第一坐标至少为 $t$，由[平面正谱](../../../ising-to-o-n/work/large-charge/clock.md#送到全格)令 $t\to\infty$，指数率在下场为 $m_T(h)$，上场为 $m_T(H)$，即得 (1)。

## 固定磁质量调温

取任意 $R\to\infty$，$b_R<\beta_\chi$，$Rm(b_R)\to\mu\in(0,\infty)$，例如[精确反演](inversion.md)的 $b_R=m^{-1}(\mu/R)$。记
$$
     X_R=\sum_{x\in Q_R}G_{\beta_\chi}(x),\quad
     v_R^2=X_R/R^3,\quad h_R(H)=\frac{H}{R^3v_R},\quad
     \nu_R=X_R^{-1}\sum_x G_{b_R}(x)\delta_{x/R}.
$$
若某个固定 $H>0$ 有
$$
            \boxed{\quad
            \liminf_R \frac{m_T(b_R,h_R(H))}{m(b_R)}>1 ,
                   \quad}                                          \tag{5}
$$
则同列磁场每一聚点都有非零分离二点，$\chi(b_R)\asymp X_R$，无需另排除临界磁位移的接触项。仅要求适当 $H$ 的一次严格增量，未在 XY 证明 (5)。

确实沿任一 $\nu_R\to\nu$，由[热磁化率上界和指数尾](limit.md#同一格距和磁单位)，所有固定阶位移矩收敛，故
$$
      \limsup_R\log\frac{m_T(b_R,h_R(H))}{m(b_R)}
             \le C H^2\int |x|_\infty^3\,d\nu(x).                   \tag{6}
$$
因此 (5) 给出原点外的正质量，按[分离判据](limit.md#同一格距和磁单位)即可。若某列上所有分离磁二点消失，则对 $H$ 的每个紧段，横向质量除以零场质量一致趋于一，由 (4) 正场终点律和零场终点律的总变差也一致趋于零。这里的零场终点律是普通格距上 $G_{b_R}/\chi(b_R)$。

还可将 (5) 换为单点均匀磁化在这份场下出现固定的相对非线性，
$$
             \limsup_R \frac{2M_{b_R}(h_R(H))}
                                   {h_R(H)\chi(b_R)}<1 .
$$
这是 (3) 后的 Jensen 界在全一图上送自由穷竭的直接推论。上述任一检验都只给可见磁质量 $M_{\rm vis}\ge\mu$。它们没有排除零场谱底附近的归一化权重趋零。
