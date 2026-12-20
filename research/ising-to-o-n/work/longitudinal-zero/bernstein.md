# 独立点集的非负 Bernstein 展开

取整数 $N\ge3$，记 $\alpha=(N-1)/2$、$X_{ij}=(1+s_i\cdot s_j)/2$。在任意有限图各边放非负整数次幂 $X_{ij}^{m_{ij}}$。设 $I$ 是独立点集，即其中各点间没有正次幂的边。对每个 $i\in I$ 任取一个不在 $I$ 中的点 $b_i$，不同 $i$ 可以共用同一个 $b_i$。置
$$
                    x_i=X_{i b_i},\qquad d_i=\sum_j m_{ij}.
$$
也可用固定单位方向作 $s_{b_i}$。以下不要求图形可由小块拼合。

**命题。** 以独立 $\mathrm{Beta}(\alpha,\alpha)$ 为参考，$(x_i)_{i\in I}$ 的未归一化密度有展开
$$
          \sum_{0\le k_i\le d_i} c(k)
                     \prod_{i\in I} x_i^{k_i}(1-x_i)^{d_i-k_i},
                       \qquad c(k)\ge0 .                              \tag{1}
$$
$k_i$ 不含二项式系数。即使先给定整个外部，各点所对应的一元多项式仍有相同的非负展开，外部自旋之间不需要正关联。因此还允许任意非负的外部重权。与[三分量双角展开](spinor.md)相比，这里使用不同的基，分量数不限于三，但要求被积分的点集独立。

## 随机圆周

固定外部和一个点 $i$，令 $e=s_{b_i}$，写
$$
     s_i=(2x-1)e+2\sqrt{x(1-x)}\,u,
              \qquad u\in S^{N-2}\subset e^\perp .
$$
先验下 $u$ 均匀且独立于 $x$。对每条出现的边取其另一端 $s_j$，令 $p_j=(1+e\cdot s_j)/2$，以 $v_j$ 记 $s_j$ 的正交投影归一方向，投影为零时任取。于是
$$
       X_{ij}=xp_j+(1-x)(1-p_j)
                        +2\sqrt{x(1-x)p_j(1-p_j)}\,u\cdot v_j .
$$
在 $e^\perp$ 先取均匀正交二标架 $E,F$，再取独立均匀圆周相位 $w$，置 $u=E\Re w+F\Im w$。给定标架，对每次边出现 $l$ 独立取模一的复数 $\xi_l$，使
$$
        \mathbb E\xi_l=E\cdot v_{j(l)}-\mathrm i F\cdot v_{j(l)} .
$$
右侧的模至多一，沿其方向的正负两点即可实现。重复幂使用独立的 $\xi_l$。给定 $w$ 和标架后，
$$
 \prod_j X_{ij}^{m_{ij}}
       =\mathbb E_\xi
         \left|\prod_{l=1}^{d_i}
               \left(\sqrt x\,a_l+\sqrt{1-x}\,b_l \xi_l w\right)\right|^2 ,
 \qquad a_l=\sqrt{p_{j(l)}},\quad b_l=\sqrt{1-p_{j(l)}} .
$$
令 $P(t)=\prod_l(a_l t+b_l\xi_l)$。积分 $w$ 后只保留同一次数，$x^k(1-x)^{d_i-k}$ 的系数为 $\mathbb E_\xi |[t^k]P|^2$。再对标架平均，仍非负。各 $i\in I$ 的标架及圆周相位独立，先将一元多项式相乘，再积分外部，得到 (1)。

## 离散读数

在整数向量上按下列权抽 $K$，
$$
          c(k)\prod_i\mathrm B(\alpha+k_i,\alpha+d_i-k_i).
$$
给定 $K$ 后，各 $x_i$ 独立，服从对应两参数的 Beta 律。特别，对于 $i\ne j$，
$$
       \operatorname{Cov}(x_i,x_j)
          =\frac{\operatorname{Cov}(K_i,K_j)}
                  {(2\alpha+d_i)(2\alpha+d_j)} .                     \tag{2}
$$
另有全矩阵下界
$$
 \operatorname{Cov}(x_i,x_j)_{i,j\in I}
     \succeq \operatorname{diag}_{i\in I}
       \frac{\alpha(\alpha+d_i)}
                   {(2\alpha+d_i)^2(2\alpha+d_i+1)} ,
$$
由条件方差的最小值及条件均值的协方差半正定得到。

为检验一般铁磁指数图上的两键符号，只需在简单二分图的每条实边仅放一次 $X$，在同一侧取两个点作 $I$，检验 (2) 右侧非负。确实把两个被测点对的所有端点放到同一侧，每一条正强度指数边用偶长 $l$ 的内点互不相交的路径并联替换。单路有效权为 $2^{-l}(1+N^{1-l} C)$，$C$ 为两端内积。路径数取 $\lfloor J N^{l-1}\rfloor$ 并令 $l\to\infty$ 即可。共端点时取测量的两个非公共端点为 $I$。这个离散读数给出充分条件，但 (1) 的系数非负并不直接说明 (2) 的符号，也不表明次数律满足格条件。


## 指数图上的有符号测试下界

取任意有限铁磁图，权为 $\exp(\sum_{i<j}J_{ij} s_i\cdot s_j+\sum_i h_i\cdot s_i)$，其中 $h_i$ 为任意实向量。设
$$
         L_i=\sum_j J_{ij}+|h_i|,\qquad
         c_i=\frac{2\alpha}{(2\alpha+2L_i)(2\alpha+2L_i+1)} .
$$
给定任意有限组待测无向边，将其与正强度支撑图一起用 $\chi$ 种颜色正常着色。同色点集在这两张图中都独立。对任意确定向量 $v_i$ 及任意实系数 $b_{ij}=b_{ji}$，后者只在待测边上非零，均有
$$
 \begin{aligned}
 \operatorname{Var}\Big(\sum_i v_i\cdot s_i\Big)
      &\ge \frac1\chi\sum_i c_i |v_i|^2,\\
 \operatorname{Var}\Big(\sum_{i<j} b_{ij}s_i\cdot s_j\Big)
      &\ge \frac{2N}{\chi^2}\sum_{i<j} c_i c_j b_{ij}^2 .
 \end{aligned}                                                        \tag{3}
$$
这是二次型下界，不给非对角元的符号。

证明只需上述一元展开。在点 $i$ 给定其余自旋后，外场也可当作一条接固定方向的边。在每条入射指数中用 $e^{JC}=e^{-J}\exp(2JX)$ 展开，按次数混合。给定全部自旋，这些次数是独立的 Poisson 变量，均值为 $2JX$，故总次数 $D$ 给定外部后的均值至多 $2L_i$。对任意固定轴，轴向坐标 $2x-1$ 在固定次数后的方差至少为
$$
   \frac{4\alpha(\alpha+D)}{(2\alpha+D)^2(2\alpha+D+1)}
       \ge \frac{2\alpha}{(2\alpha+D)(2\alpha+D+1)} .
$$
后一函数对 $D\ge0$ 递减且凸，条件 Jensen 因而给出至少 $c_i$。此处轴可依赖该点之外的全部信息。

分别固定每个颜色类以外的自旋，类内各点条件独立，用全方差公式再平均各颜色即得第一式。同样处理第二式，给定外部后每个类内点所配的向量为 $\sum_j b_{ij}s_j$。故方差至少为
$$
              \frac1\chi \sum_i c_i\,\mathbb E
                       \left|\sum_j b_{ij}s_j\right|^2 .
$$
对内和的每个分量用第一式，求和后每条无向边计入两次，即得 (3)。

第一式还可去掉染色代价，只损失一个常数。记 $D_i=N+2L_i$，则
$$
       \operatorname{Var}\Big(\sum_i v_i\cdot s_i\Big)
           \ge \sum_i\frac{N-1}{2D_i^2}|v_i|^2 .                      \tag{4}
$$
因此 (3) 的第二式也可将 $2N/\chi^2$ 换成 $N(1-1/N)/\chi$，只须在证明最后一步改用 (4)，并用 $(N-1)/(2D_i^2)\ge (1-1/N)c_i/2$。

事实上置 $P_i=I-s_i s_i^{\mathsf T}$、$H_i=h_i+\sum_j J_{ij}s_j$，
$$
  A_i=\mathbb E |P_i v_i|^2,\qquad
  S_i=(N-1)v_i\cdot s_i-H_i\cdot P_i v_i .
$$
在上述 Beta 混合中，给定 $D,k$ 时 $4x(1-x)$ 的均值为
$4(\alpha+k)(\alpha+D-k)/[(2\alpha+D)(2\alpha+D+1)]\ge 2\alpha/(2\alpha+D+1)$。
所以 $A_i\ge (N-1)|v_i|^2/D_i$。

球面分部积分给 $\mathbb E S_i F=\mathbb E(P_i v_i)\cdot\nabla_i F$。对 $i\ne j$，有 $\mathbb E S_i S_j=-J_{ij}\mathbb E(P_i v_i)\cdot(P_j v_j)$。同点时先直接微分 $S_i$，再对 $v_i\cdot s_i$ 使用一次分部积分，得
$$
     \mathbb E S_i^2
        =(N-2) A_i+\mathbb E[(H_i\cdot s_i)|P_i v_i|^2]
                             +(N-1)\mathbb E(v_i\cdot s_i)^2 .
$$
故对任意实数 $a_i$，用 $2ab\le a^2+b^2$ 控制跨点项，并用 $A_i$ 的下界吸收同点末项，得到
$$
     \mathbb E\Big(\sum_i a_i S_i\Big)^2\le 2\sum_i D_i a_i^2 A_i .
$$
取 $a_i=1/D_i$。该和与目标读数的协方差是 $\sum_i A_i/D_i$，由 Cauchy–Schwarz 即得 (4)。
