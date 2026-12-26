# 完整白噪声报告的振幅导数和二阶余量

**研究推导，待复核。** 取[后验矩换权](../concentration/replica.md)中的三维自由 XY 非高斯伸缩协变场，实分量二点按统一常数归一，$1<2\Delta<3/2$。只用有界振幅及有限平方体积，不需柱曲率或反演。以下对报告的信号振幅作微分。指数代价为体积的固定幂次，与测量方向数无关。

## 密度沿振幅曲线

取有界实函数 $a_t(x)$，$t$ 在有界闭区间中，令 $a_t^{(i)}$ 为 $i=0,1,2$ 阶时间导数。设它们在空间 $L^\infty\cap L^2$ 中连续，且
$$
         \sup_{i,t}\|a_t^{(i)}\|_\infty\le C,\qquad
                 1+\sup_{i,t}\int|a_t^{(i)}|^2\le V .
$$
在空间正交方向 $g_j$ 上读
$$
          Y_t=X_t+Z,\qquad X_{t,j}=\Phi(a_t g_j),
$$
其中 $Z$ 为独立标准高斯。先取任意有限个方向，$p_t$ 为报告密度，点表示 $t$ 导数。有
$$
     \boxed{\qquad
        \left\|\frac{\dot p_t}{p_t}\right\|_{4,p_t}
            +\left\|\frac{\ddot p_t}{p_t}\right\|_{2,p_t}
            +\left\|\partial_t^2\sqrt{p_t}\right\|_{L^2(dy)}
                       \le C V^B .
           \qquad}                                                 \tag{1}
$$
$C,B$ 可依赖场及给定上界。若只用一次导数，则另有更精确的
$$
        \left\|\frac{\dot p_t}{p_t}\right\|_{2,p_t}
               \le C V^B\big(\|\dot a_t\|_\infty+\|\dot a_t\|_2\big).
                                                                    \tag{2}
$$

记 $\delta$ 为报告梯度在 $p_t$ 下的伴随，对任意张量只缩并一个指定槽。对光滑柱测试在 $X_t$ 上直接求导，再作一次及二次分部积分，即得
$$
 \begin{aligned}
         \dot p_t/p_t&=\delta\,\mathbb E[\dot X_t\mid Y_t],\\
         \ddot p_t/p_t&=\delta\,\mathbb E[\ddot X_t\mid Y_t]
                   +\delta^2\,\mathbb E[\dot X_t\otimes\dot X_t\mid Y_t].
 \end{aligned}                                                      \tag{3}
$$
对 $X_t,\dot X_t,\ddot X_t$ 的任何固定阶后验矩张量，及其关于报告数值的固定阶导数，Hilbert–Schmidt 范数的每个固定矩均至多为 $C V^B$。确实三份表合读可从振幅 $(\sum_i|a_t^{(i)}|^2)^{1/2}$ 的白噪声报告降级得到。由[后验张量 (3)](sharpen.md#后验矩给出的阶数代价)后用条件 Jensen，测量可只保留 $Y_t$。高斯核微分给出
$$
         \nabla\mathbb E[G\mid Y_t]
                   =\mathbb E[G\otimes X_t\mid Y_t]
                         -\mathbb E[G\mid Y_t]\otimes\mathbb E[X_t\mid Y_t].
$$
因此各固定项只需张量积与有限个缩并。所有矩根的幂 $B$ 可因所用阶数固定而统一。证明 (2) 时先用
$\dot a_t/(\|\dot a_t\|_\infty+\|\dot a_t\|_2)$
替换导数，再乘回。

## 伴随微分不付秩

由[张量插值中的分部积分](sharpen.md#二阶插值)，有
$$
            \|\delta T\|_2^2\le\|T\|_2^2+\|\nabla T\|_2^2 .
$$

交换 $\nabla$ 与 $\delta$，得到
$$
              \nabla\delta T=\delta\nabla T+
                         (I-\operatorname{Cov}(X_t\mid Y_t))\cdot T ,
$$
其中末项只对被缩并的那个槽作用。单位阵只付算子范数一。令 $T$ 为上述任一固定后验矩，则 $\delta T,\nabla\delta T,\nabla^2\delta T$ 的二阶范数均有多项式上界，$\delta^2 T$ 同样成立。为取四阶，对 Hilbert 值 $G=\delta T$ 用伴随关系，
$$
            \mathbb E|G|^p
                 \le (p-1)\mathbb E\big[|G|^{p-2}|T||\nabla G|\big]
                                           \qquad(p=3,4).
$$
$p=3$ 时用 $3,6,2$ 三阶数的 Hölder，得 $\|G\|_3^2\le 2\|T\|_6\|\nabla G\|_2$。对 $\nabla T$ 同用该式，交换式给 $\|\nabla G\|_3$ 的多项式界。$p=4$ 时再用 $2,6,3$ 的 Hölder，即得四阶。可先在每个固定有限表取全部积分，因后验矩和 $Y_t$ 的各阶普通矩均有限，大球截断有效。最后由
$$
        \partial_t^2\sqrt{p_t}
           =\sqrt{p_t}\left(\frac{\ddot p_t}{2p_t}
                                  -\frac{\dot p_t^2}{4p_t^2}\right)
$$
得 (1)。

## 传给完整表

对递增有限投影，各个一阶、二阶导数与密度之比均为真实报告滤过的鞅，因对任一保留子表的有界读数，式 (3) 的配对给相同的期望导数。高斯卷积密度的固定方向微分可先在有限表上求导，一阶和二阶可由信号固定矩及高斯平移的变差微分支配。故在每个 $t$ 得到完整报告上的一阶四次和二阶二次密度。

以下只需两个积分推论。记 $P_t$ 为表律，$N_0$ 为在零处的一阶导数。对 $|f|\le1$，有
$$
 \boxed{\begin{aligned}
      H(P_t,P_0)&\le C V^B\int_{0\wedge t}^{0\vee t}
                         (\|\dot a_v\|_\infty+\|\dot a_v\|_2)\,dv,\\
   |P_t f-P_0 f-t N_0(f)|
              &\le C V^{B'}t^2\big(\|f\|_{2,P_0}+|t|\big).
 \end{aligned}}                                                     \tag{4}
$$
有限表第一式用 (2) 沿平方根积分，第二式用 (1) 的二阶导数，且 $\|f\|_{2,P_v}\le\|f\|_{2,P_0}+H(P_v,P_0)$。各常数均与方向数无关。完整报告的 Hellinger 距离为有限投影距离的上确界，有界测试可在 $P_t+P_0$ 下作有界柱逼近，故仍得 (4)。

## 两场的导数差

现在 $P,Q$ 是两份满足以上同一界的场。振幅变化取 $a_t=e^t a$，$-1\le t\le1$，两场采用同一 $a$，有限或完整报告上的导数记为 $N_P,N_Q$。若 $H(P_0,Q_0)\le d\le 2$，则
$$
       \boxed{\qquad
           |N_Q(f)-N_P(f)|\le C V^B d^{1/2}
                                         \|f\|_{2,P_0+Q_0} .
           \qquad}                                                 \tag{5}
$$
对 $t\le0$，其数据可由 $t=0$ 的报告经同一高斯通道降级得到，故 $H(P_t,Q_t)\le d$。在有限表上取向左长度 $\sqrt{d/2}$ 的差商，(1) 给
$$
           \|\partial_t(\sqrt{q_t}-\sqrt{p_t})|_{t=0}\|_{2,dy}
                                                  \le C V^B\sqrt d .
$$

将 $\dot q-\dot p$ 写成
$2\sqrt q\,\partial_t(\sqrt q-\sqrt p)+(\sqrt q-\sqrt p)\sqrt p\,\dot p/p$。
第一项与 $f$ 配对直接用上式，第二项用
$$
        \left\|\frac{\sqrt q-\sqrt p}{\sqrt{q+p}}\right\|_{4,p}
                      \le d^{1/2},\qquad
                        \|\dot p/p\|_{4,p}\le C V^B .
$$
如此得 (5)，再作二阶柱逼近即可。$d=0$ 时取任意更大的正上界再送零。
