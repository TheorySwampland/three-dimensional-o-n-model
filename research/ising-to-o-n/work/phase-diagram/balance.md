# Q1　零场两轴的响应总量及其热力学极限

在零场有限铁磁球面图取 $N\ge3$，$p_i=Y_i^2,\ q_i=X_i^2$。用[加权响应](weight.md)的条件符号核 $K^p,K^q$，此时两轴均无场。给定概率权 $f_i\ge0,\ \sum f_i=1$，写
$$
 \begin{gathered}
    L_i^p=\sum_j K^p_{ij} f_j,\qquad
    F=F(p)=\sum_i f_i L_i^p,\qquad G=F(q),\qquad
    b=\mathbb E F=\mathbb E G,\\
    W_i=L_i^p L_i^q,\qquad Y_f=\sum_i f_i Y_i,\quad X_f=\sum_i f_i X_i .
 \end{gathered}
$$
$F$ 正是 $Y_f^2$ 在给定绝对值后的条件均值。本页 $b$ 表示单轴窗口二阶矩。

## 一　总量的精确归一化

有
$$
 \boxed{\quad
   \frac1{b^2}\sum_i\mathbb E[W_i\partial_{p_i}F]
        =\frac{\mathbb E(F-G)^2}{4b^2}\le1 .
 \quad}                                                            \tag{1}
$$
左侧每一项均非负。特别是只在零场，就有一组可显式计算的非负权，控制所有位置的振幅响应。若取三维偶环面的立方盒窗口，盒边长与环面边长都趋于无穷，$\beta_n\to\beta>0$ 且 $m_*(\beta)>0$，则
$$
 \boxed{\qquad
       \frac{\mathbb E(F-G)^2}{4b^2}\longrightarrow \frac N{N+2}.
 \qquad}                                                           \tag{2}
$$
包括窗口取全环面，此时 $b=\chi_n/(N|\Lambda_n|)$。

对任意光滑测试 $A(p)$，整体旋转生成元 $DX=Y,\ DY=-X$ 作用于 $X_fY_f A(p)$，零场积分导数为零。条件于各坐标绝对值后，纵横符号独立，故
$$
        2\sum_i\mathbb E[W_i\partial_{p_i} A]
                     =\mathbb E[(F-G) A] .                          \tag{3}
$$
取 $A=F$，交换 $p,q$ 对称，得 (1) 的等号。给定其余振幅，$F$ 对 $p_i$ 的单调性由符号 Griffiths 得到。条件 Jensen 和整体正交对称给
$$
        \mathbb E(F-G)^2\le
               \langle(Y_f^2-X_f^2)^2\rangle=4\langle X_f^2Y_f^2\rangle
                       \le4 b^2 .
$$
最后一步用[固定一侧端点的配对界](slot.md)式 (1)，选 $z=X+\mathrm iY$，两侧都用 $f$，得
$\langle |z(f)|^4\rangle\le 2(2b)^2$。左侧恰为 $8\langle X_f^2Y_f^2\rangle$。

还有逐点的权质量公式和确定界
$$
    2\mathbb E W_i=\mathbb E[(F-G)p_i],\qquad
      0\le W_i\le\sqrt{p_iq_i F G}.
$$
前一式取 $A=p_i$，后一式为条件 Cauchy 不等式。权本身并不需要有正的逐点下界。

## 二　有序时条件 Jensen 的损失消失

在 (2) 的情形，$f$ 为盒内均匀权，写 $m=m_*(\beta)$、$a=\nu(Y_0^2-X_0^2)$，其中 $\nu$ 为沿 $Y$ 的齐向纯态。由[闭环式 (2)、(4)、(5)](loop.md)，$a\ge m^4>0$，并有联合依律收敛
$$
 \left(Y_f^2-X_f^2,\ \sum_i f_i(p_i-q_i)\right)
       \Longrightarrow (m^2 T,a T),
       \qquad T=e_Y^2-e_X^2,\quad e\text{ 在球面均匀}.
$$
这里 $e_X,e_Y$ 表示随机单位向量的两个坐标。两项均有界，故
$$
        \left\|Y_f^2-X_f^2-\frac{m^2}a
                            \sum_i f_i(p_i-q_i)\right\|_2\to0 .
$$
后一项对振幅记录可测，条件期望 $F-G$ 的均方预测误差不会更大。于是 $\mathbb E(F-G)^2\to m^4\mathbb E T^2=4m^4/[N(N+2)]$，而 $b\to m^2/N$，得 (2)。把逐点质量公式乘 $f_i$ 求和再交换两轴，得
$$
            \frac{\sum_i f_i\mathbb E W_i}{b}
                    \longrightarrow \frac{a}{N+2}.
$$

## 三　权可从响应点本身的振幅中分离

设最大度数和耦合均有界。令
$$
  \Delta_i F=F(p|_{p_i=1})-F(p|_{p_i=0}),\qquad
  \widehat W_i=(L_i^p|_{p_i=1})(L_i^q|_{q_i=1}).
$$
两次置一在不同的条件符号模型中进行。则
$$
 \sum_i \mathbb E[\widehat W_i\,\Delta_i F]
                   \asymp \sum_i\mathbb E[W_i\partial_{p_i}F].       \tag{4}
$$
常数只依赖分量数、度数和耦合上界，与窗口无关。

先有 $L_i^p\asymp p_i (L_i^p|_{p_i=1})$，这是[缺陷星形比较](slope.md#单个星形的缺陷)对每个终点求和，终点为本点时恰为 $p_i$。同理处理 $q$。其次
$$
                  \partial_{p_i}F\asymp\Delta_i F                   \tag{5}
$$
在整个单点区间成立。说明[单点响应比](slope.md)对这里的二点读数也适用。对 $x\ne y$ 的读数
$\sqrt{p_x p_y}\langle\sigma_x\sigma_y\rangle$ 按 $\sqrt{p_i}$ 微分，显式项只在 $i=x,y$ 时出现，由星形比较带一个 $\sqrt{p_i}$ 因子。其余项是该文式 (5) 中把公共点换为 $y$，并保留两个端点的振幅。双副本中只有 $x,y$ 分块且被微分边也分块时有贡献。含 $i$ 的块若两个标签相消，由观测振幅给 $\sqrt{p_i}$，否则由星形比较给此因子。故对 $p_i$ 的导数在闭区间有统一有界比。$x=y$ 的读数就是 $p_x$。最后按 $f_x f_y$ 加总并在单点区间积分得 (5)。

由于 $\mathbb E[p_iq_i\mid\text{其余位置的振幅}]\ge c>0$，见[加权响应末节](weight.md)，而 $\widehat W_i,\Delta_i F$ 均不依赖本点，(4) 得证。因而用不含本点振幅的两个函数相乘，仍得到至多 $C b^2$ 的全图上界。

## 四　任意一对起点

写 $K_{xf}=\langle X_x X_f\rangle$。对任意 $x,y$，
$$
 \boxed{\quad
 \begin{aligned}
    &\sum_i\mathbb E[K^q_{xi}K^p_{yi}\,\partial_{p_i}F]
        +\tfrac12\mathbb E\operatorname{Cov}_p(Y_xY_y,Y_f^2)\\
    &\hspace{25mm}=\langle X_x X_f Y_y Y_f\rangle
                               \le K_{xf}K_{yf}.
 \end{aligned}
 \quad}                                                           \tag{6}
$$
两项都非负。证明时对 $X_xY_y F(p)$ 用全局旋转，第一行求和项的两倍为
$\mathbb E[(K^p_{xy}-K^q_{xy})F]$。加上条件符号协方差，就还原为
$\langle(Y_xY_y-X_xX_y)Y_f^2\rangle$，由正交不变性等于 $2\langle X_x X_f Y_y Y_f\rangle$。最后用[同一侧标签的精确配对界](slot.md)式 (1)，在 $z(f)^2\bar z_x\bar z_y$ 中 $z=X+\mathrm iY$，期望为 $8\langle X_x X_f Y_y Y_f\rangle$，上界为 $8K_{xf}K_{yf}$。

当 $x=y$ 时条件协方差为零，第一项恰用同一根的两轴二点。若 $f$ 为平移不变环面上的均匀权，则任选 $x,y$ 的右端都是 $b^2$，故在 (1) 的总量上界中可以把 $W_i$ 换成任意确定概率分布下的两根核乘积的平均，根对可以相关。不能依照振幅样本再选根。
