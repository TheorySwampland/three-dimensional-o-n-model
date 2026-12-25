# 逐层首达迫使条件角核同时在许多高度发生大偏离

**研究推导，待复核。** 固定有限整数 $N\ge3$，三维零场最近邻铁磁单位球面，用[周期磁化率阈值、态、单位及指数](../shift/README.md#临界设定)。不用 W。本文加强[共同角图的首达估计](../shift/angle.md)，保留实际回桥、最高层和目标高度，去掉宏观端点对平方和 $A_R$。在普通磁化率盒和增长慢的反设下，几乎每一个目标高度都必须从角二点的大偏离中取得质量。

## 结论

记 $X_R=\sum_{j\in Q_R}G(0,j)$，$b_R^2=\nu(z_0^2\bar z_{Re_1}^2)$，$x=\limsup\log_R X_R$，$p=\limsup\log_R(R^3 b_R)$。取
$$
       x<u<2,\qquad p<v\le u,\qquad v\ge1,\qquad
       s=(u+v)/3,\qquad \gamma=2-u-s .
$$
可取 $v=u$，因同号抽对和轴值比较给 $b_R\lesssim G(0,Re_1)\lesssim X_R/R^3$。用[上一批的纪录列、两窗及角桥](../shift/angle.md#一张角图上从首达到平方)。简述如下。沿所选无穷二进列取充分大偶周期体积，$a$ 为第一平面的平方振幅表，$g_a$ 为这一张条件 XY 图的实际半径二点，$w,f$ 分居两端，$\mathcal C$ 限制整路留在 $Q_{C_1R}$。记
$$
   \mathcal D_h=Q_{C_1R}\cap\{y_1=h\},\quad |h|\le R/4,\qquad
   c_a(k,y)=g_a(k,y)/a_k,\qquad d(k,y)=1+|k-y|_\infty .
$$
$\mu^a_{ww}$ 是同一角图上未归一的回桥测度，$\ell$ 为其总实际时间，$I_t$ 为当前位置，$H$ 为整条回桥的最高层。$b_y(a)$ 记 $w\to y$ 留盒且末步首次达到高度 $h$ 的桥质量，与 $b_R$ 不同。取任意非负检验 $J_a(k,y)$，定义
$$
 \mathcal R_h(J)=
     \int_{\mathcal C}d\mu^a_{ww}
     \int_0^\ell dt\ \mathbf1_{\{H\le h\}}
               \sum_{y\in\mathcal D_h}J_a(I_t,y).
$$

设 $\gamma>0$。固定 $0<\tau<\gamma/2$，定义
$$
              E_a(k,y)=\{c_a(k,y)>R^\tau d(k,y)^{-2}\}.
$$
对于充分小的任意固定 $\delta>0$，存在 $c>0$，使在充分大的所选 $R$、依 $R$ 充分大的偶周期图上，以至少 $c$ 的振幅概率，同时对除 $O(R^{1-\delta})$ 个以外的所有目标高度有
$$
 \boxed{\begin{aligned}
          \sum_{y\in\mathcal D_h} b_y(a)^2
                   &\ge cR^{-s-\delta},\\
          \mathcal R_h(c_a^2\mathbf1_{E_a})
                   &\ge cR^{-s-\delta}.
 \end{aligned}}                                                     \tag{1}
$$
此外同一批振幅上 $\sum_y b_y(a)^2\gtrsim R^{1-s}$。在 (1) 第二行出现的每对点都有 $d(k,y)\gtrsim R^{\tau/2}$。若 $\tau>u-1$，则每一对事先指定的点都满足
$$
               \Pr_a(E_a(k,y))\lesssim R^{u-1-\tau} .                \tag{2}
$$
这里限定 $k,y\in Q_{C_1R}$。例如在 $x=1$ 的反设下，可取任意 $0<\tau<1/6$，再让 $u=v>1$ 充分接近一。更一般地，当 $x<1+1/11$ 时可选 $v=u$ 及 $u-1<\tau<\gamma/2$。这些都是反设下的必要条件。

## 单个终窗的平方和

令 $t_y=g_a(y,f)/a_y$，$T_h=\sum_{y\in\mathcal D_h} t_y^2$。先证
$$
           \mathbb E_a\sum_h T_h
               \lesssim R^3\big[(X_R/R^3) B_R\big]^{1/3}
               \lesssim R^{1+s},\qquad
        B_R=\max_{1\le l\le R}(l/R)^\rho b_l,                       \tag{3}
$$
其中 $\max(3/2,3-v)<\rho<3$。因 $v>p$ 有 $B_R\lesssim R^{v-3}$。

由[删去一枚有向边 (3)](../shift/angle.md#一张角图上从首达到平方)，$t_y\lesssim\sum_{j\sim y}g_a(j,f)$，目标带与终窗分离。固定其中一枚 $j$。一次矩为 $G(j,f)\lesssim\sqrt{X_R/R^3}$，四次矩有
$$
     \mathbb E_a g_a(j,f)^4
         \le\left\langle z_j^2\bar z_f^2|z_f|^2\right\rangle
         \lesssim\left\langle z_j^2\bar z_f^2\right\rangle G(f,f)
         \lesssim B_R .
$$
第一步用[先在条件角图作双角比较及余弦 Ginibre](../response/all.md#一条桥以后的一根探针)再平均，第二步从 $z_f$ 抽一对，第三步按[盒内一访 (2)](../../twoplane/average.md#结论)把 $f$ 放大至含 $j$ 在内的固定倍数盒，盒窗归一相差有界倍数。此处及下文的物理上界先在热力学极限取，再对固定 $R$ 回到充分大的周期体积。将一、四次矩以 $2/3,1/3$ 插值得 (3)。

令 $Z_a=\mu^a_{wf}(\mathcal C)$。首达分解在**每个**目标高度都给
$$
        Z_a\lesssim\sum_{y\in\mathcal D_h} b_y(a)t_y,\qquad
        Z_a^2\lesssim T_h\sum_{y\in\mathcal D_h} b_y(a)^2 .          \tag{4}
$$
确实该层每条留盒路都须经过，停在首次入步后，将续段由余图放大至 $g_a(y,f)$，并用一次终点停留把前缀换成 $b_y(a)/a_y$ 的常数倍。这里不把不同高度的首达当作独立。

## 删掉小响应的一切点对

仍在同一张角图上，按[首个公共点的拼合 (4)](../shift/angle.md#两条独立角桥在首次公共点以前)进行，保留终点属于 $\mathcal D_h$ 的限制。得到
$$
                \sum_{y\in\mathcal D_h} b_y(a)^2
                         \lesssim \mathcal R_h(c_a^2).              \tag{5}
$$
只用到未相交前缀的共同配分比不小于一。在首个公共点 $k$ 补停留与时间标记付出 $a_k^2$，两条续段才各留下 $c_a(k,y)$。前缀均未越过目标层，故可保留 $H\le h$。

记 $U_a$ 为 $\mu^a_{ww}$ 在 $\mathcal C$ 内各层时间最大值的积分。对每张角图，
$$
         \sum_h\mathcal R_h(c_a^2\mathbf1_{E_a^c})
                 \lesssim R^{2\tau}\log(2R)\,U_a .                 \tag{6}
$$
确实当 $L\le d(I_t,y)<2L$ 时，将所有可用高度合并至多 $C L^3$ 个终点，每个平方至多 $R^{2\tau}L^{-4}$。标记须距最高层至多 $2L$，故积分再付至多 $C L U_a$。二进求和得 (6)。若去掉 $H\le h$，这个消去 $1/L$ 的步骤就不成立。

按[留盒正质量及层时间矩](../shift/angle.md#撤去路径只留下角核)，$\Pr_a\{Z_a\ge c_0\}\ge c_0$，而 $\mathbb E_a U_a\lesssim_\delta R^{u-1+\delta}$。由 (3) 及 Markov，可在一批固定正概率的振幅上同时有
$$
       Z_a\ge c_0,\qquad
       \sum_h T_h\le C R^{1+s},\qquad
       U_a\le C R^{u-1+\delta}.
$$
将 (4) 第一式对 $h$ 求和后用 Cauchy 给出总平方和下界。逐层使用第二式，除 $O(R^{1-\delta})$ 层外都有 $T_h\le R^{s+\delta}$，得到 (1) 第一行。由 (5) 可固定 $c_1>0$ 使这些层上 $\mathcal R_h(c_a^2)\ge2c_1 R^{-s-\delta}$。又由 (6)，小响应的贡献达到 $c_1 R^{-s-\delta}$ 的层数至多
$$
           C R^{s+2\tau+u-1+2\delta}\log(2R).
$$
取 $4\delta<\gamma-2\tau$ 时此数是 $O(R^{1-\delta})$。删去这些层即证第二行。

最后，对异点再用有向边不等式，同点 $c_a(k,k)=1$，得
$$
           c_a(k,y)\lesssim1,\qquad
           \mathbb E_a c_a(k,y)\lesssim d(k,y)^{u-3}.
$$
后者用轴向二点及 $X_L\lesssim L^u$。于是 $E_a$ 上有上述距离下界，而 (2) 由 Markov 立即得到。

## 同一终点上的检验

实际还可以保留首个公共点的选法。给定 $a$ 和 $y\in\mathcal D_h$，按 $b_y(a)$ 所定义的末步首达路归一后独立抽两条，取下标和最小的公共点 $k$，平局按固定次序决定。定义
$$
      r_y(a)=\Pr\{E_a(k,y)^c\mid a,y\},\qquad
      Y_h(a)=\{y\in\mathcal D_h:b_y(a)>0,\ r_y(a)\le R^{-\delta}\}.
$$
零质量时把 $r_y$ 置一。再令 $5\delta<\gamma-2\tau$。则在上述正概率振幅上，除 $O(R^{1-\delta})$ 个高度外，
$$
      \sum_{y\in Y_h(a)}b_y(a)t_y\gtrsim1,\qquad
      \sum_{y\in Y_h(a)}b_y(a)^2\gtrsim R^{-s-\delta}.               \tag{7}
$$
确实 (5) 的拼合可同时保留 $E_a(k,y)^c$，因为 $k$ 是回桥标记点，故
$$
            \sum_{y\in\mathcal D_h}b_y(a)^2 r_y(a)
                 \lesssim \mathcal R_h(c_a^2\mathbf1_{E_a^c}).
$$
对补集求和再用 Cauchy，
$$
   \sum_h\sum_{y\notin Y_h(a),\,y\in\mathcal D_h} b_y(a)t_y
     \lesssim \left[R^\delta\sum_h T_h\,
                        \sum_h\mathcal R_h(c_a^2\mathbf1_{E_a^c})\right]^{1/2}
     \lesssim R^{(s+2\tau+u+2\delta)/2}\sqrt{\log(2R)}
     =O(R^{1-\delta}).
$$
配合 (4) 第一式和好层上的 $T_h$ 即得 (7)。在 (4) 的首达分解中，补集上原来的留盒路质量也不超过相同和式乘常数。因而好层上的大偏离终点集实际承载首达质量的正下界。

这些结论要求许多不同高度上的响应同时偏大，并能被同一角图的桥读出。逐对振幅概率 (2) 仍不足以控制按首达点或回桥标记选择的点对，尚未排除这种依赖，也没有证明 $x$ 或 $p$ 的新无条件下界。
