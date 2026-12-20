# 用两个高斯中点控制跨两步代价

沿用[层边缘变分式](../center-kernel/action.md)的配平代价 $S$。以下不要求横层为球面乘积，也不对三份边缘假设一致的三角不等式。代价的核为
$$
       C(x,y)=\exp(-\beta|x-y|^2/2),\qquad x,y\in E\subset\mathbb R^d,
$$
其中 $E$ 紧，$\beta>0$。核乘上任意两侧相同的严格正连续单边因子不改变 $S$ 和最优耦合。记 $p,q,r$ 为 $E$ 上概率，$\Gamma_{pq}$ 为 $C$ 的熵正则最优耦合。给定 $(X,Y)\sim\Gamma_{pq}$，加一份独立标准高斯向量 $G$，记
$$
             B_{pq}=\operatorname{Law}(\sqrt\beta(X+Y)+G).
$$
这是[层间布朗桥](../center-kernel/heat.md#一连续切口)半步处的真实边缘乘 $2\sqrt\beta$，并且 $B_{pq}=B_{qp}$。定义 $W_2$ 使用普通欧氏距离。

**定理。** 有无维数损失的不等式
$$
 \boxed{\quad S(p,r)\le S(p,q)+S(q,r)
                  +\tfrac38 W_2^2(B_{pq},B_{qr}).\quad}                \tag{1}
$$
对[真实三层](../center-kernel/action.md#结论) $p=p_{j-1},q=p_j,r=p_{j+1}$，第二个变分不等式给
$$
       V(p_j)-V(p_0)\le \tfrac38 W_2^2(B_{pq},B_{qr}).                 \tag{2}
$$
这里 $p_0$ 为柱中心边缘，$j$ 是到中心的距离。故要跨过一步，额外需要的量可只取相邻两张**中点**边缘的输运距离。它们使用了实际相邻层耦合，与[单层各加独立噪声](../center-kernel/gaussian.md)不同。

## 平分熵

记 $\varphi$ 为标准高斯概率，写
$$
          k(x,t)=\exp(\sqrt\beta\,x\cdot t-\beta|x|^2),\qquad
          \int k(x,t)k(y,t)\,d\varphi(t)=C(x,y).
$$
记 $\alpha_p$ 为自耦合的配平测度，即 $\Gamma_{pp}=C\,\alpha_p\otimes\alpha_p$。置
$$
       v_p(t)=\int k(x,t)\,d\alpha_p(x),\qquad
       A_p^t(dx)=k(x,t)\alpha_p(dx)/v_p(t).
$$
于是 $B_{pp}=v_p^2\varphi$。对 $(X,T)$ 的联合律，设 $T\sim\rho$，写
$$
  L_p(X,T)=\int D(\operatorname{Law}(X\mid T=t)\Vert A_p^t)\,d\rho(t)
                              +\tfrac12 D(\rho\Vert B_{pp}).
$$
这里 $D$ 为相对熵。若 $X\sim p$、$Y\sim q$ 且给定 $T$ 后二者独立，则
$$
                        S(p,q)\le L_p(X,T)+L_q(Y,T).                  \tag{3}
$$
事实上右边为 $(X,T,Y)$ 的联合律相对
$k(x,t)k(y,t)\alpha_p(dx)\alpha_q(dy)\varphi(dt)$
的广义相对熵 $\int\log(d\mu/d\nu)\,d\mu$。删去中点，再用[配平最小性 (6)](../center-kernel/action.md#一配平和单层代价)即得。若以 $\Gamma_{pq}$ 抽两端再按定义补高斯中点，(3) 取等号。两端相对于 $\alpha_p\otimes\alpha_q$ 的密度是 $C(x,y)$ 乘两侧的正函数之积，故加中点后确有条件独立性。此处也可直接在严格正连续核上按[配平构造](../periodic-threshold/balance.md)对两种不同边缘交替归一化。

展开以后，若 $T\sim\rho$，记 $\lambda_t$ 为给定 $t$ 后 $X$ 的条件律，则
$$
 L_p(X,T)
    =\int \log\frac{d\lambda_t}{k(\cdot,t)d\alpha_p}(x)
                       \,d\lambda_t(x)d\rho(t)
            +\tfrac12 D(\rho\Vert\varphi).                            \tag{4}
$$
第一项中的归一化因子 $v_p$ 正好消去。

## 中点之间的位移

取两份达到 (3) 等号的三元组
$$
           (X,T,Y_1),\qquad (Z,U,Y_2)
$$
分别对应 $(p,q)$、$(r,q)$，记 $\rho=B_{pq},\sigma=B_{rq}$。把 $T,U$ 按平方距离最优耦合，再各自按原条件分布独立抽两组端点。记
$$
   W=(T+U)/2,\quad D_0=T-U,\quad w=\mathbb E|D_0|^2,\qquad
   l_\rho=\log(d\rho/d\varphi)
$$
并同样定义 $l_\sigma$。下列两条估计只用欧氏熵的位移凸性，
$$
 \begin{aligned}
 D(\operatorname{Law}(W)\Vert\varphi)
       &\le \tfrac12[D(\rho\Vert\varphi)+D(\sigma\Vert\varphi)]-w/8,\\
 \mathbb E[D_0\cdot(\nabla l_\rho(T)-\nabla l_\sigma(U))]&\le w .
 \end{aligned}                                                       \tag{5}
$$

为说明这里所用的具体形式，取 $W_a=(1-a)T+aU$。最优耦合可由紧性取到，其支撑循环单调，否则可取有限个近邻中等小质量的限制律循环互换第二边缘，严格节省平方代价。于是有凸函数 $\psi$ 使支撑上 $U\in\partial\psi(T)$。直接构造时固定一对 $(t_0,u_0)$，对从这对开始的任意有限支撑点链取
$\sum_{i=0}^{k-1}u_i\cdot(t_{i+1}-t_i)+u_k\cdot(t-t_k)$
的上确界。闭合到 $t_0$ 给在各支撑第一坐标处的有限上界，再续一点即得次梯度条件。

$0<a<1$ 时，$T$ 是 $W_a$ 的 Lipschitz 函数。它是强凸函数 $(1-a)|t|^2/2+a\psi(t)$ 的共轭函数的梯度。$U$ 有对称结论。两端都有光滑正密度，所以 $W_a$ 也绝对连续，因为其零体积集在上述 Lipschitz 映射下像仍为零体积集。这两个映射在共同的满测集上一一对应到各自端点，由凸函数几乎处处可微可见。记其导数为 $P,Q$，几乎处处半正定对称且 $(1-a)P+aQ=I$。由面积公式，按 $W_a$ 平均时，两端 Lebesgue 熵 $\int f\log f$ 分别为 $W_a$ 的 Lebesgue 熵减去 $\mathbb E\log\det P$、$\mathbb E\log\det Q$。这些式子也可先逐点用密度变换，再用二阶矩有界和端点熵有限积分。由 $\log\det$ 凹得到 Lebesgue 熵不超过两端线性插值。加回高斯二次项就给第一式及一般 $a$ 时的改进 $-a(1-a)w/2$。

在 $a=0$ 端用非负相对熵得
$$
 D(\operatorname{Law}(W_a)\Vert\varphi)-D(\rho\Vert\varphi)
                    \ge\mathbb E[l_\rho(W_a)-l_\rho(T)] .
$$
$l_\rho$ 的梯度有界，因为它是紧支高斯移位混合对标准高斯密度比的对数。两边除以 $a$，用刚证的上界，令 $a\downarrow0$。加上另一端的对应式就得 (5) 第二行。

## 省去中间一层

给定 $W$ 就确定 $T,U$。将 (3) 用于 $X,W,Z$，由 (4)、(5) 得
$$
 S(p,r)\le L_p(X,T)+L_r(Z,U)
           +\frac{\sqrt\beta}2\mathbb E[D_0\cdot(X-Z)]-\frac w8 .      \tag{6}
$$
对 $\rho,\sigma$ 求对数梯度，分别给出
$$
 \nabla l_\rho(T)=\sqrt\beta\,\mathbb E[X+Y_1\mid T],\qquad
 \nabla l_\sigma(U)=\sqrt\beta\,\mathbb E[Z+Y_2\mid U].
$$
因而 (6) 最后两项至多为
$$
             \frac38 w-\frac{\sqrt\beta}2\mathbb E[D_0\cdot(Y_1-Y_2)] .
$$
对后一项，无需两个 $Y$ 条件均值之间的 Lipschitz 界。给定 $T=t,U=u$，设 $Y_1,Y_2$ 的条件律为 $\lambda,\zeta$。由
$\log(d A_q^t/d A_q^u)(y)=\sqrt\beta(t-u)\cdot y+\log(v_q(u)/v_q(t))$
得
$$
 \begin{aligned}
 -\sqrt\beta(t-u)\cdot(\lambda Y_1-\zeta Y_2)
   &=D(\lambda\Vert A_q^t)+D(\zeta\Vert A_q^u)
          -D(\lambda\Vert A_q^u)-D(\zeta\Vert A_q^t) .
 \end{aligned}
$$
取平均并代入，可保留如下加强，
$$
 \begin{aligned}
 S(p,r)&+\tfrac12\big[D(\rho\Vert B_{qq})+D(\sigma\Vert B_{qq})\big]\\
       &+\tfrac12\mathbb E\big[D(\lambda\Vert A_q^t)+D(\zeta\Vert A_q^u)
                      + D(\lambda\Vert A_q^u)+D(\zeta\Vert A_q^t)\big]\\
       &\le S(p,q)+S(q,r)+\tfrac38 w .
 \end{aligned}                                                        \tag{7}
$$
这证明 (1)。

## 柱上的一个充分条件

设在距中心 $j$ 步处，对于两边的真实中点 $\rho,\sigma$ 都有
$$
       W_2^2(\rho,B_{qq})\le C_j D(\rho\Vert B_{qq}),
       \qquad W_2^2(\sigma,B_{qq})\le C_j D(\sigma\Vert B_{qq}).        \tag{8}
$$
只要求指定的这两份律。由 (3) 的等号版，
$D(\rho\Vert B_{qq})+D(\sigma\Vert B_{qq})\le2(s_j+s_{j+1})$。
用 $W_2$ 的三角不等式与 (7)，得
$$
             S(p,r)\le \max(1,3C_j/2)(s_j+s_{j+1}).
$$
于是若有与 $L$ 无关的 $C$、$c>0$，每个充分大的 $L$ 都有
$$
           \sum_{\substack{2\le j<L/2\\ C_j\le C}} \frac1j
                                    \ge c\log L ,
$$
则由[跨两步比较的累积](../center-kernel/action.md#三跨两步比较的累积)与[端部上界](../ising-ii/center.md)，普通居中自由柱的局部聚点沿柱方向平移不变。也可以直接使用 $w\le C(s_j+s_{j+1})$。

还可将 (8) 换成给定共同自旋层 $Y$ 后的比较。给定 $Y$ 时，自耦合中点的核为
$$
            B_q^Y(dt)= k(Y,t)v_q(t)\varphi(dt)/(C\alpha_q)(Y).
$$
它是 $\sqrt\beta(Y+Y')+G$ 的律，其中 $Y'$ 取自耦合的另一层条件律。若相对这份核，两个实际中点条件律都满足 (8) 型界，则积分所需的两个条件相对熵之和至多为 $2(s_j+s_{j+1})$。例如
$$
  D(\operatorname{Law}(Y_1,T)\Vert q(dy)B_q^y(dt))
   = D(\rho\Vert B_{qq})+\mathbb E D(\lambda\Vert A_q^t)
   \le 2L_q(Y_1,T).
$$
给定共同 $Y$ 后分别耦合，再积分，故 $w\le4C_j(s_j+s_{j+1})$。条件耦合也可先在有限网格上优化，再取二阶矩极限。

以上均未在临界点对这些中点证明统一输运常数。即使已知[任意两侧条件下的平面混合](layer.md)，给定一侧时另一侧仍须积分，不能把只适用于固定两侧的估计直接用于 $B_q^Y$。
