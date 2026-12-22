# 两块振幅的泊松观测与不接标记的臂

**有限图推导，待复核。** 取有限铁磁球面图 $N=d+e$，$d,e\ge1$。初始半径平方为 $q_i>0$，各点自旋已含半径。第一块 $A$ 的平方振幅为 $a_i$，第二块 $B$ 的为 $q_i-a_i$。各块取一个实际坐标 $X,Y$。本页给出[筛选切口](cut.md)的又一个公共余图，后验只乘单点振幅权。对 $d,e\le2$，[临界集中估计](quiet.md)允许在任意宽二荷纪录处以自然时间计费。

## 每点一个计数

给定自旋后独立读 $K_i\sim{\rm Pois}(v_i a_i)$，$v_i\ge0$。给定报告，后验相对原图的密度正比于
$$
          \exp(-v a)\prod_i a_i^{K_i}.
$$
第一块的角度和第二块的角度在给定振幅后仍独立且各自无场。把[负平方势](tilt.md#同时给第一块加势)中的 $B$ 记作 $B(q;v,K)$，即在原始方向配分内额外插入所写密度的分子，保留 $\prod q_i^{N/2-1}$。真空报告律为
$$
    \mathcal P^q_{v,K;u}(j)=
          \left(\prod_i\frac{u_i^{j_i}}{j_i!}\right)
                 \frac{B(q;v+u,K+j)}{B(q;v,K)} .
$$
这里 $K$ 是已读表，$j$ 为新增计数，$0^0=1$。任意固定增量 $u$ 均可逐点取不同值。

## 保留路径

仍写 $\alpha:w\to b$，$\beta:w'\to b$，裸路径测度和时间见[单轴删圈 (1)](tilt.md#负二次势和两条路)。只计指定的 $X$ 臂不接入任何一枚报告的外腿。相应的两臂测度为
$$
 d\Gamma_b^{q;v,K}
   =e^{-vT_\alpha}\frac{B(q-T_\alpha-T_\beta;v,K)}{B(q;v,K)}
                                     dR_{wb}(\alpha)dR_{w'b}(\beta).
$$
于是逐项有
$$
 \boxed{\qquad
   \mathcal P^q_{v,K;u}(j)d\Gamma_b^{q;v+u,K+j}
       = e^{-uT_\alpha}d\Gamma_b^{q;v,K}
                       \mathcal P^{q-T_\alpha-T_\beta}_{v,K;u}(j).
       \qquad}                                                       \tag{1}
$$
单臂直接略去相应一项。$Y$ 臂没有显式指数。给定任意前缀时先从 $q$ 中扣除已读时间，保留后缀积分，不能直接沿用未扣除时间时的报告律。对于一个父胞，给全部 $b$ 的旧势作一次共同报告即可。固定势累积时只需叠加 $v,K$，若下一增量依赖报告，则沿同一报告在 (1) 右边保留累积的衰减。原来的后验是对自旋而言，指定路径时报告律已按相应路径的质量倾斜。

核实不接标记的含义。将 $a_i^{K_i}$ 写成 $K_i$ 份坐标平方和，沿每轴的场变量作两次偏导。按[路径的 Laplace 变换](tilt.md#负二次势和两条路)，给场时每个 $X$ 协方差给 $\tfrac12(A_v^{-1})_{ij}$，$Y$ 给 $\tfrac12(A^{-1})_{ij}$。这里 $A_v$ 采用该页记法，与第一块的字母无关。各新增外腿的全部接法都非负，反变换能逐项写成裸路径及余配分的正卷积。指定 $X$ 两端互连，$Y$ 两端必互连，就给出所写 $d\Gamma$，总质量不超过 $4\langle X_w X_bY_bY_{w'}\rangle_{q;v,K}$。有了 $K$ 不能把此上界作为等式。

## 两个磁窗和同一份保留量

为简洁取初始零报告和零势，$\langle X_f^2\rangle=\langle Y_f^2\rangle=1$，$f\ge0$。沿 $t\in[0,1]$ 以恒定强度 $v_i a_i$ 读各点计数，记 $\mathbb E_t$ 为当前后验。取
$$
     A_t=\mathbb E_t X_f^2,\qquad B_t=\mathbb E_t Y_f^2 .
$$
把单臂公式取 $w=b=f$ 并除以二，令 $S_t$ 为 $X$ 臂不接报告的质量。$Y$ 臂不接报告的质量正好为 $B_t$。只相差显式路径指数，故
$$
 \boxed{\quad
       0\le S_t\le\min(A_t,B_t),\qquad
       \mathbb E S_t=\tfrac12\int e^{-t vT}\,d\mu^q_{ff},
       \qquad \mathbb E|A_t-B_t|\le2(1-\mathbb E S_t).
       \quad}                                                       \tag{2}
$$
两条臂都在同一张带报告的图上读。特别是 $B_t$ 的变动可由横向报告控制，而 $S_t$ 相对它的损失另外计费。

当 $d,e\le2$ 时，设 $\bar a_i(t)=\mathbb E_t a_i$，则 $A_t,B_t$ 是鞅，
$$
 \begin{aligned}
 dB_t
     &=\sum_i \frac{\operatorname{Cov}_{t-}(Y_f^2,a_i)}
                            {\bar a_i(t-)}
                           \big(dK_i(t)-v_i\bar a_i(t-)\,dt\big),\\
   0&\le \int_0^1\sum_i v_i\mathbb E
                 \frac{\operatorname{Cov}_t(X_f^2,a_i)
                       \operatorname{Cov}_t(Y_f^2,-a_i)}
                            {\bar a_i(t)}\,dt
         =1-\mathbb E A_1 B_1
         \le 1-\langle X_f^4\rangle/3 .
 \end{aligned}                                                       \tag{3}
$$
第一式由跳跃时乘 $a_i/\bar a_i$、无跳时对 $e^{-t v a}$ 微分得到。$A_t$ 类似。根据[两块振幅的偏序](../../os/vector/cluster.md#振幅单调差与正链权)，振幅边缘满足 FKG 格条件，单点权不破坏它。给定振幅时 $X_f^2$ 的条件期望递增，$Y_f^2$ 的递减，故交叉平方变差的符号确定。并且 $\mathbb E A_1 B_1\ge\langle X_f^2Y_f^2\rangle=\langle X_f^4\rangle/3$。后续的[逐块估计](quiet.md)在临界点直接控制各自的平方变差，无须四阶亏损趋零。

## 可合并的计数

只记某一批报告的总数 $K$ 时，令 $D=\sum_i v_i a_i$，在这批更新的后验内插入 $e^{-D}D^K$。由对各点计数求和，(1) 原样成立。若 $\bar D=\mathbb E D>0$，报告与初始自旋的联合律相对初始自旋乘独立 $\operatorname{Pois}(\bar D)$ 的相对熵至多
$$
        \mathbb E\big[D\log(D/\bar D)-D+\bar D\big]
                    \le \operatorname{Var}(D)/\bar D .
$$
合并后振幅权一般不再分点，故不能据此沿用 (3)。也可以在每个点给计数加独立背景强度 $v_i M_i$，相应地把 $a_i^{K_i}$ 换成 $(M_i+a_i)^{K_i}$，$M_i\ge0$ 确定。显式衰减与 (1) 仍相同，且保持振幅 FKG。无论是否加背景，保留量 $S_t$ 和物理二点的差异仍须保留。
