# 全部分量同时更新，真实热响应的余项只用射影自旋

研究推导，待复核。取有限图和任意固定 $N\ge2$。无场作用为 $\beta U$，其中
$$
      U=\sum_{i<j}J_{ij}\,s_i\cdot s_j,\qquad
      J_{ij}\ge0,\qquad \max_i\sum_j J_{ij}\le D .
$$
$\mu_\beta$ 指真实球面律，逆温度在 $[b,B]\subset(0,\infty)$。测试取
$$
                  F=\sum_{i<j}c_{ij}\,s_i\cdot s_j,\qquad c_{ij}\ge0 .
$$
下述结论允许在图外加一个普通顶点作外场的公共方向。此时 $\partial_\beta$ 必须连同新边一起改变。

## 一次更新

把内部坐标分为互不相交的二元组，若 $N$ 奇再留一个一元组，记分组为 $a$。记录每点在每个组上的投影长度 $r_i^\alpha$，不是有符号的投影。令 $K_{a,t}$ 保留全部长度，再在逆温度 $t$ 同时抽取各组方向。条件于长度，方向为若干独立的零场铁磁圆周图以及至多一张 Ising 图，其耦合为 $t J_{ij}r_i^\alpha r_j^\alpha$。若半径为零，给方向任意选取一致的条件版本，例如按这张零耦合图抽取。

对任意长度表、$b\le\beta\le\theta\le B$ 有
$$
 \boxed{\quad
       K_{a,\theta} F\ \ge\ (\theta/\beta)^\omega K_{a,\beta} F ,
             \qquad  \omega=e^{-2BD}>0 .
       \quad}                                                       \tag{1}
$$
特别地，$K_{a,t}F\ge0$ 且 $\partial_t K_{a,t}F\ge\omega K_{a,t}F/t$。此处每一组都更新，所以 (1) 的乘数不需另除以 $N$。所有 $K_{a,t}$ 的像函数对**每一点单独将整根自旋反号**不变，可以只用各点的无向直线 $[s_i]$ 读取。

记 $\lambda_{a,\beta}$ 为半径表的真实边缘，$f_{a,\beta}=K_{a,\beta} F,\ g_{a,\beta}=K_{a,\beta} U$ 视为表的函数。由总协方差有
$$
 \begin{aligned}
  \partial_\beta\mu_\beta F
       &=D_{a,\beta}(F)+
               \operatorname{Cov}_{\lambda_{a,\beta}}(f_{a,\beta},g_{a,\beta}),\\
  D_{a,\beta}(F)
       &=\mu_\beta[(\partial_\beta K_{a,\beta})F]
           \ \ge\ (\omega/\beta)\mu_\beta F .
 \end{aligned}                                                      \tag{2}
$$
更一般地，$\delta=\theta-\beta>0$，则
$$
 \boxed{\quad
  (\mu_\theta-\mu_\beta) F
       \ge [(\theta/\beta)^\omega-1]\mu_\beta F
                        +(\lambda_{a,\theta}-\lambda_{a,\beta}) f_{a,\theta}.
         \quad}                                                     \tag{3}
$$
确实只须在两端之间插入 $\mu_\beta K_{a,\theta}F$。在 [三、四分量投影比较](../inequality/mobility.md#有序方向下的条件角增益)中某些方向需要单独处理端点。这里直接计算整个点积，缺口全在已经改变过角度的**射影函数**随真实记录律的变化。

## 统一的端点增益

固定一张方向图，写维数 $d=1$ 或 $2$。测量不同点 $o,i$ 的单位方向点积。先只把 $o$ 的全部邻边按 $t$ 放大，固定其方向为第一轴后删去 $o$，剩余图有场 $t h_j X_j$，$\sum h_j\le D$。记 $m(t)=\langle X_i\rangle$，$W=\sum_j h_j s_j$，这里暂以 $s_j$ 表示该组的单位方向。无正路相连时结果恒零，否则 $m(t)>0,\ t>0$，$m(t)/t$ 有正极限于 $t\downarrow0$。由圆周 Ginibre 或 Ising Griffiths，$m'\ge0$ 且 $\operatorname{Cov}(X_i,|W|^2)\ge0$，把场边接同一额外点即可。

用[端点径向微分](../../../ising-to-o-n/work/phase-diagram/star.md#二非负场下的比较)的计算，
$$
     m''+(d-1)(m'/t-m/t^2)+2\langle W_X\rangle m'\ge0 .
$$
圆周直接使用该式，只有一维时对未归一化的均值求两次实场导数即可。若 $q=t m'/m$，则
$$
          q'\ge\frac{(1-q)(q+d-1)}t-2Dq,\qquad q(0+)=1.
$$
在 $0\le q\le1$ 的每个区间上 $e^{2Dt}q$ 不减，从区间左端起即得 $q(t)\ge e^{-2Dt}$。有 $q>1$ 时同样成立。其余边的放大只增加方向点积，故真实整图的对数强度导数至少为该点积的 $\omega$ 倍。按每项实际半径相乘后，对各组及测试求和，得 (1) 和 (2)。

## 完整的更新序列

令 $K_t$ 为在所有坐标分组中均匀选一组的 $K_{a,t}$ 平均，固定图。$K_t$ 在 $L^2(\mu_t)$ 上是正半定自伴 Markov 算子，因为每一项在**同温度**下是条件期望正交投影。于是有绝对收敛的公式
$$
 \boxed{\begin{aligned}
    (\mu_\theta-\mu_\beta)F
       &=\sum_{n\ge0}\mu_\beta[(K_\theta-K_\beta)K_\theta^n F],\\
    \partial_\beta\mu_\beta F
       &=\sum_{n\ge0}\mu_\beta[(\partial_\beta K_\beta)K_\beta^n F]\\
       &=\sum_{n\ge0}
           \langle F-\mu_\beta F,\ K_\beta^n(I-K_\beta)
                                      (U-\mu_\beta U)\rangle_{\mu_\beta}.
 \end{aligned}}                                                     \tag{4}
$$
 $n=0$ 的正下界由 (1) 或 (2) 给出。$n\ge1$ 只需把射影函数输入更新，不需要测试两份方向的耦合。

说明收敛。固定有限图时，每步的条件方向律相对零耦合的密度有一致正下界，例如 $e^{-2B\sum J_{ij}}$。零耦合更新可在每点对选中各平面分别作独立均匀旋转，一元组独立反号或保留。固定一个分组序列，使每对坐标至少出现一次，只取一元组保留的事件。各点的旋转乘积分别在 $SO(N)$ 的单位元某邻域有密度下界，因为各角在零处的乘积映射微分包含全部坐标平面旋转生成元，取其中一套基作局部坐标、其余角限制在小区间即可。有限次卷积后在整个紧连通群上有正密度下界。具体取小的对称开邻域，有限次乘积覆盖群，指标函数卷积在乘积内严格正，两次以上卷积连续。所有点同时作这一有限序列，选择该分组的概率也严格正。故某个固定幂支配整图先验的正常数倍。这个常数可随体积变小，不作一致性主张。

由此 $K_t^n F$ 一致几何收敛到 $\mu_t F$。第一式逐项望远镜，第二式由 $\mu_\beta K_\beta=\mu_\beta$ 微分后迭代，固定图上核导数对有界函数有界。最后一式由条件协方差或同一微分等式得到。对任意 $k\ge1$，第二式从 $n=k$ 开始的余项正好是
$$
        \langle K_\beta^k(F-\mu_\beta F),\,U-\mu_\beta U\rangle_{\mu_\beta}.
$$
在逐图求热响应时 (4) 不损失系数。只有 $n=0$ 的一项已经有符号，未证明余项非负或按图大统一可和。

## 在周期立方体上的必要条件

取 $F=|V^{-1}\sum s_i|^2-1/V$，$V=L^3$，令 $L$ 沿二次幂趋于无穷。若 $\beta$ 有序，$\theta>\beta$ 无序或临界，则对每一分组
$$
       \limsup_{L\to\infty}
                (\lambda_{a,\theta}-\lambda_{a,\beta}) f_{a,\theta}
                      \le-(\theta/\beta)^\omega m_*(\beta)^2 .
$$
这由 (3) 及[全盒平均的极限](../../../ising-to-o-n/work/phase-diagram/loop.md)给出。若只在有序集内部取固定温度的导数，则由[周期磁化率的导数 (3)](../thermal/excess.md#任意固定阶的周期差)和 (2)，
$$
 \boxed{\qquad
  \limsup_{L\to\infty}
       \frac{\operatorname{Cov}_{\lambda_{a,\beta}}(f_{a,\beta},g_{a,\beta})}
            {\mu_\beta F}
      \le 2\partial_\beta\log m_*(\beta)-\omega/\beta .
            \qquad}                                                \tag{5}
$$
特别，若有序分支有有限右端，右侧从分支内部向右端积分必趋于负无穷。故只需将这个射影余项的相对负部在有序集内按温度控制到局部可积。这里没有在两个热力学温度之间交换 (4) 的无穷和与体极限。
