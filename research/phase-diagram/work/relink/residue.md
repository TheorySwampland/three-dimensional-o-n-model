# 全部通场路的剩余半径以及两处完整分布的首项

研究推导，待复核。$N\ge3$，$\alpha=N/2$。采用[通场路计时](clock.md)的半径参数 $q_i$，把实配对图中**全部**场腿之间的通场路扣掉，余图不再有场。写 $Q_i$ 为扣完后的半径参数，$S_i=1-Q_i/q_i$ 为所有通场路合计用去的比例。允许 $S_i=0$。按[一条路的时间](score.md#不用环境比较的耗时)，可先取实配对，在每点给每次接续一个参数一、另留参数 $\alpha$ 的空位，按 Dirichlet 律分本点的预算，再把每次通场路接续的时间全部扣去。

以下先给有限图正场的表示，再取三维零场纯态极限。两个远点的合计耗时正相关的首项是逆距离平方。证明用一根和两根横轴恢复完整的剩余半径联合律。全部有界可测测试都可同时使用。

## 无场余图

记未归一权 $H_h(q)=Z_h(q)\prod_i q_i^{\alpha-1}$，其中 $Z$ 是按各实际半径的球面概率测度计算的配分。记
$$
                     P_v(Q)=\partial_{Q_v}\log H_0(Q).
$$
从初始状态按任意与图无关的标号顺序扣完所有通场路，给定这些路和逐处用时后，剩余普通闭圈的条件律就是表 $Q$ 上的无场律。更明确地，存在不依赖初始表 $q$ 的非负测度 $W_h$，使
$$
         H_h(q)=\int_{0\le t<q} H_0(q-t)\,dW_h(t),\qquad
    \Pr\{q-Q\in dt\}=\frac{H_0(q-t)}{H_h(q)}\,dW_h(t).              \tag{1}
$$
这里 $t$ 是向量。$W_h$ 的第 $r$ 项在 $r$ 条有序且定向的开路上求和，乘 $1/(2^r r!)$。每条路取两个场端的强度、各步的 $J$ 和每次访问的 Lebesgue 时间，取所有路合计用时的像。$r=0$ 留原点质量一。沿用[给定一条迹后的余图](../contraction/background.md)，也可先按边副本和场端的标号直接检查。每个访问点的 Dirichlet 积分恰给取走接续前后的球面矩分母比。两端同点和无步的路径也按场腿的标号计两个方向。常数 $2$ 与该文的平方半径变量不同，此处用 $q_i=|s_i|^2/2$。

给定 $Q$ 后再抽 $Q$ 处一份无场球面图，仍以 $s_i$ 表示**实际长度**的向量。只看这份图在初始场轴 $T$ 的正交补上的投影，撤去条件后与原有场图的同一投影全同律。这只需对全部横轴坐标多项式验证。指定的横腿不能配到场腿，故仍可原样扣完通场路，留下余图读相同横腿。有限图逐点有界，矩已足够。

对不含 $v$ 的任意有限组 $I$ 及其合计耗时比例的有界可测函数 $F$，有
$$
      \boxed{\qquad
         \partial_{q_v}\mathbb E F((S_i)_{i\in I})=
                  \operatorname{Cov}(P_v(Q),F((S_i)_{i\in I})).
                        \qquad}                                     \tag{2}
$$
只对半径求导，保持 $J,h_i$ 不变。因为 $N>2$，(1) 的卷积下端 $H_0=0$，可按[一元卷积微分](score.md#鞅与改权)将导数放在余图上。特别 $\mathbb E P_v=\partial_v\log H_h(q)$。

记 $L_i$ 为经过 $i$ 的不同通场路数。按[自返回段插回](score.md#两种拓扑都扣完时)，此时所有经过的通场路都被扣，故
$$
                     S_i\mid L_i=l\ \sim\ \mathcal B_l,
              \qquad \mathcal B_l=\operatorname{Beta}(l,\alpha),
                         \quad\mathcal B_0=\delta_0 .                 \tag{3}
$$
这只是单点条件式。不能假定给定各处 $L$ 后两点的 Beta 量独立。给定有界度、强度和半径上界时 $L_i$ 有一致指数矩，按本点场和边强度同时乘一正常数比较即可。由 (3)，$q_v/Q_v$ 有低于 $\alpha$ 的各阶一致正矩。$Q_v P_v(Q)$ 在 $\alpha-1$ 与固定常数之间，用无场的局部作用即可。这给 (2) 的终值得分一致可积性。

## 两处的反演

对 $x,y$ 取实际自旋的**单位**坐标 $Y_x,U_y$，横轴取 $Y$ 和 $U=cY+\sqrt{1-c^2}\,Z$，其中 $Z$ 是另一根横轴。令 $c$ 独立地服从 $S^{N-1}$ 上第一坐标的分布，特别 $\mathbb E c^2=1/N$。在此节的 $Y_x,U_y$ 均指初始图，量值已除各自初始半径。

由上节的无场余图，给定 $Q$ 后，两份平方坐标按 $c$ 平均的联合律为
$$
      \big((1-S_x)B_1,(1-S_y)B_2\big),
         \qquad B_1,B_2\ \text{独立且服从 }
                             \operatorname{Beta}(1/2,\alpha-1/2).
                                                                    \tag{4}
$$
确实无场余图可另作一次全体共同均匀转动。给定初始两轴夹角，转动后的轴对在该夹角条件下均匀。用指定的 $c$ 再混合，它们便是全 $N$ 维的两根独立均匀轴。此处不要求存在三根横轴。

写 $g(w,z)$ 为初始图 $(Y_x^2,U_y^2)$ 按 $c$ 平均后相对两份独立 $B$ 的密度。对不含 $x,y$ 的星作半径微分后用同样记号 $\partial_v g$。它们都是两个复变量的整函数。事实上分别在两点作单球面更新，条件于一个坐标的平方 $w$ 相当于该坐标取 $\pm\sqrt w$ 等概率，其余为半径 $\sqrt{1-w}$ 的均匀方向。更新的分子对两根号各是偶整函数。两点足够远时不邻接，可分别更新。每个复紧集的各固定阶局部光滑范数有界，用[单点密度的做法](../rigidity/visit.md#用整函数提取一个次数)。

写 $a_l=(\alpha)_l/(\alpha-1/2)_l$。若 $g=\sum_{l,k\ge0} b_{lk}(1-w)^l(1-z)^k$，则
$$
     \boxed{\quad
       \operatorname{Law}(S_x,S_y)
          =\sum_{l,k\ge0}\frac{b_{lk}}{a_l a_k}
                                    \mathcal B_l\otimes\mathcal B_k .
                     \quad}                                         \tag{5}
$$
确实独立的 $(1-S)B$ 在 $S\sim\mathcal B_l$ 时有 $\operatorname{Beta}(1/2,\alpha+l-1/2)$ 律，密度比为 $a_l(1-w)^l$。取 $|1-w|=|1-z|=2$ 作 Cauchy，右边绝对收敛，且 (4) 的变换按各阶矩是单射。单点版本与 (3) 相容。一般无需给二点的 $b_{lk}$ 赋予正号。该式也可用于带星导数的有符号密度，先在有限图求系数，再按相同复圆上的收敛传入极限。

## 完整联合律的远距系数

现在取三维周期，$q_i=q=\beta/2$，近邻 $J=1$，场系数 $h/\sqrt\beta$，先送周期再撤场。$v=0$，$A=|x-y|$，三段距离 $|x|,|y|,A$ 同阶 $R$，$d(x)=x/|x|^3$。仍写 $\partial_v$ 表示在有限图求导后取极限。$p_l=\Pr(L_x=l)$，$d_l=l(l+\alpha-1)$。定义有符号测度
$$
       \Lambda=\sum_{l\ge1} d_l p_l(\mathcal B_l-\mathcal B_{l-1}).
$$
记 $\lambda_x$ 为 $S_x$ 的边缘，$\mathcal D_{xy}$ 为其联合律减去边缘乘积。对任意有序紧区间一致有
$$
 \boxed{\begin{aligned}
       \partial_v\lambda_x
             &=\frac{\rho'}{4\pi^2\rho^2}|d(x)|^2\Lambda
                                            +O(R^{-4-\sigma}),\\
       \mathcal D_{xy}
             &=\frac{1}{2\pi^2 N\rho^2 A^2}\Lambda\otimes\Lambda
                                            +O(R^{-2-\sigma}),\\
       \partial_v\mathcal D_{xy}
             &=-\frac{\rho'\, d(x)\cdot d(y)}
                        {2\pi^3 N\rho^3 A}\Lambda\otimes\Lambda
                                            +O(R^{-5-\sigma}).
 \end{aligned}}                                                       \tag{6}
$$
余项为全变差界，还可按每个耗时比例 $s$ 乘 $(1-s)^{-p}$，任意固定 $0\le p<\alpha$。这是因为 (5) 中每个 $\mathcal B_l$ 的相应积分只按 $1+l$ 的固定次幂增长。全变差版本未先假定二点条件分解。

为证，第一行可直接将[单点真实次数的递推](../rigidity/visit.md#球面-laplace-算子在幂系数上只移一步)与 (3) 结合。$\partial_v$ 相对于普通副本半度多 $2/\beta$，场项在撤场后消失。也可与下两行统一用更新。写 $F_w$ 为上述以单轴 $Y$ 的平方为 $w$ 的条件先验所得的更新乘子。其方向均值绕 $Y$ 对称，关于 $Y$ 反射偶。故在磁化方向 $T$ 的球面梯度为零，Hessian 为 $b(w)Y\otimes Y$。按[单窗响应 (2)](../rigidity/probe.md#结论)，
$$
            \partial_v\nu F_w=
                 -\frac{\rho'}{16\pi^2\rho^2}|d(x)|^2 b(w)
                   +O(R^{-4-\sigma}).
$$
这里可直接辨认 $b(w)$，无须除以可能为零的 $\rho'$。令 $\mathcal P(t)$ 为沿 $T$ 单点密度。取条件先验中 $U_0$ 的 $T$ 坐标记作 $r$，则
$$
        b(w)=\mathbb E_w[w\mathcal P''(r)-r\mathcal P'(r)] .
$$
对 $\mathcal P$ 的偶部取系数 $\mathcal P(t)_{\rm even}=\sum_l p_l t^{2l}/c_l$，$c_l=(1/2)_l/(\alpha)_l$。因 $\mathbb E_w r^{2l}=(1-w)^l(1/2)_l/(\alpha-1/2)_l$，逐项有
$$
    \frac{b(w)}{-4}
       =\sum_{l\ge1} d_l p_l
                    \big(a_l(1-w)^l-a_{l-1}(1-w)^{l-1}\big).
$$
这就是 $\Lambda$ 在 (4) 下的密度比。另一个轴的 Hessian 为 $b(z)U\otimes U$。两者收缩再取 $c$ 平均给 $b(w)b(z)/N$。代入[二次窗公式 (1)](../rigidity/lens.md#结论)并施 (5) 即得 (6)。所有公式先对真实 $w,z$ 识别，复圆上的误差是直接对光滑更新乘子施用各窗界，分别拆实虚部即可。

## 对任意两档门槛

例如 $F_s=\mathbf1_{(s,1]}$，$0\le s<1$，则
$$
      \Lambda F_s= (1-s)^\alpha\sum_{l\ge1}
              \frac{l p_l\,s^{l-1}}{\mathrm B(l,\alpha)}>0 .
$$
由 Beta 密度作一次积分即得，包括 $s=0$ 时的原子。下界取 $l=1$，用[次数下界](../rigidity/visit.md#每个次数的下界与相对误差)。每个 $\mathcal B_l F_s$ 又至多 $C(1+l)^\alpha(1-s)^\alpha$。因此 (6) 用于两处门槛时，每个余项还可提取相应的 $(1-s)^\alpha$，不必损失主项的相对精度。特别地，两处合计耗时对任意两档门槛在足够远时严格正相关。用 (2) 读星响应，在 $x=-y=R\mathbf e_1$ 时
$$
 \boxed{\quad
    \frac{\operatorname{Cov}\big(P_v(Q),
          [F_s(S_x)-\lambda_x F_s]\,[F_t(S_y)-\lambda_y F_t]\big)}
         {\operatorname{Cov}(F_s(S_x),F_t(S_y))}
       =\frac{2\,\partial_\beta\log\rho}{\pi R^3}
                                     +O(R^{-3-\sigma}).
                 \quad}                                            \tag{7}
$$
同样在 $0\le s,t<1$ 一致。上式分子分母均按有限图正场后取极限。这里的 $P_v$ 是随机剩余表上**零场**配分的局部半径得分，已不需指定路径上的末点或停止规则。尚未证明 (7) 的积分下界。
