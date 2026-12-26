# 看到本环报告之前选择两份边界分布

**条件定理，待复核。** 为[低精度两项投影增量](../exit/coarse.md#参数和单场输入)给一种单环检验。它只比较按真报告一步更新的两份预测。边界分布在见到本环数据之前选择，不允许事后按该数据挑选最坏赋值。与[向内核的直径](../screen/laplace.md#一次向内的核)相比，本页允许在同一方向上仅比较一份固定赋值和一份事先混合。检测量仍强于无权平均条件总变差，尚未在临界 XY 建立。

## 单步恒等式

有限图上的真实条件通道写成 $K(x,dy,dz)$，$x$ 是进入该环的真状态，$y$ 是本环报告，$z$ 是离开时的真状态。报告边缘 $k_x(dy)$ 都取相互绝对连续，例如独立非退化高斯加噪。令 $T_x(y,dz)$ 为给定 $x,y$ 后的离开状态核。对一份概率 $\pi$ 置
$$
          k_\pi=\int k_x\,d\pi(x),\qquad
          T_\pi(y,\cdot)=\int\frac{dk_x}{dk_\pi}(y)
                                           T_x(y,\cdot)\,d\pi(x).
$$
取总变差为事件差上确界。定义
$$
       \kappa(K)=\sup_{x,\pi}
           \int k_x(dy)\,\|T_x(y)-T_\pi(y)\|_{\rm TV}.              \tag{1}
$$
$x,\pi$ 在积分号外。给两份先验 $\lambda,\pi$，有
$$
   \boxed{\quad
      \int k_\lambda(dy)\,
             \|T_\lambda(y)-T_\pi(y)\|_{\rm TV}
               \le 2\kappa(K)\|\lambda-\pi\|_{\rm TV}.
     \quad}                                                         \tag{2}
$$
这是因为左侧是以下有号测度的绝对质量的一半：
$$
     k_\lambda(T_\lambda-T_\pi)
                    =\int(\lambda-\pi)(dx)\,k_x(T_x-T_\pi).
$$
取绝对质量便得到 (2)。若只需收缩常数，也可直接用右边有号测度对 $x$ 的像直径的一半代替 $2\kappa$，即取 $\sup_{\pi,x,x'}$ 的两个像之差绝对质量的一半。允许按实际测试约束哪些 $\pi$ 可出现。

## 直接保留测试的二阶范数

设 $H$ 是高精度端点资料，$U$ 是本环以前的全部低精度报告。条件于进入状态 $X_0$，接下来经历一串 Markov 转移 $K_1,\ldots,K_n$，与 $H,U$ 独立。末端另给一批旧报告 $V$ 与新增报告 $Z$，它们可以联合依赖末态。令 $Y$ 为全部中间报告，$W=(U,Y,V)$，$F=F(H,U)$ 平方可积。则
$$
 \boxed{\quad
     \|\mathbb E[F\mid W,Z]-\mathbb E[F\mid W]\|_2^2
         \le 8\left(\prod_i 2\kappa(K_i)\right)\|F\|_2^2 .
     \quad}                                                         \tag{3}
$$
无需对 $F$ 作截断，也无需高精度阶段与低精度阶段的表相同。

取 $\lambda_0=\mathcal L(X_0\mid H,U)$，$\pi_0=\mathcal L(X_0\mid U)$。逐次在实际报告上按 $T$ 更新两者为 $\lambda_i,\pi_i$。给定 $(H,U)$ 和之前的全部报告后，第 $i$ 个新报告恰好服从 $k_{\lambda_{i-1}}$，而 $\pi_{i-1}$ 已固定。因此 (2) 可直接在这一条件下迭代，得到
$$
        \mathbb E[\|\lambda_n-\pi_n\|_{\rm TV}\mid H,U]
                                     \le\prod_i2\kappa(K_i).
$$
从末状态到 $(V,Z)$ 用同一通道，距离不增。对 $V$ 条件化后，按第一份律平均的 $Z$ 距离至多增大两倍。这由在两联合律间插入第一份 $V$ 边缘乘第二份 $Z$ 条件律立即可见。所以
$$
 \mathbb E\!\left[|F|^2
        \|\mathcal L(Z\mid H,W)-\mathcal L(Z\mid W)\|_{\rm TV}\right]
                              \le 2\|F\|_2^2\prod_i2\kappa(K_i).      \tag{4}
$$
最后令 $Q$ 为 $(H,W,Z)$ 的真联合律，$Q_0=Q_{H,W}Q_{Z\mid W}$，$G=\mathbb E[F\mid W,Z]-\mathbb E[F\mid W]$。则
$$
   \|G\|_2^2=\int F G\,d(Q-Q_0)
     \le \left(\int |F|^2\,d|Q-Q_0|\right)^{1/2}\sqrt2\,\|G\|_2 .
$$
第一积分就是 (4) 左侧的两倍，得 (3)。在不同方向应用时，$H$ 总取已有高端，$Z$ 总取要增加的低端，$V$ 可含位于新增资料旁边的一切旧资料。两次分别取内向、外向的转移即可。隐藏状态可始终取原格的真实分隔角，而不要求连续磁场满足分隔。

## 固定赋值对与似然比

若希望 (1) 中也不出现任意混合，只须测两种固定进入状态。设
$$
   \xi=\sup_{x,x'} \int k_x(dy)\|T_x(y)-T_{x'}(y)\|_{\rm TV},
       \qquad
    C_r=\sup_{x,x'}\int\left(\frac{dk_{x'}}{dk_x}\right)^r dk_x
                           \quad(r>1).
$$
则
$$
           \boxed{\quad
                \kappa(K)\le C_r^{1/p}\xi^{1-1/p},\qquad
                    p=1+\frac{(r-1)^2}{r}.
               \quad}                                               \tag{5}
$$
在 $dk_x(y)d\pi(x')$ 上，混合权为 $u_{x'}(y)=k_{x'}(y)/k_\pi(y)$。由负幂的 Jensen，对任意 $z$ 有 $\int u_z^r\,dk_\pi\le C_r$。又逐点 $\int u_{x'}d\pi(x')=1$。在 $\pi$ 下对一次和 $r$ 次矩插值，
$$
 \begin{aligned}
      \iint u_{x'}^p\,d\pi(x')\,dk_x
       &\le\int u_x\left(\int u_{x'}^r d\pi(x')\right)^{(r-1)/r}
                                                     dk_\pi
       \le C_r .
 \end{aligned}
$$
对加权的两固定端距离作 Hölder，用距离至多一，即得 (5)。特别地在本环报告的密度相对同一参考有任意固定正负阶矩时，$C_r$ 可用这些矩控制。例为[固定真外部的低精度盒](../exit/chamber.md#自然尺度盒数)，须保留真外部间隙。此处若本环含许多自然盒，比值矩可有体积的指数损失，不能默认它被两端的距离衰减吸收。

(1) 或 (5) 仍然是输入。沿一串等厚壳若 $2\kappa\le 1-c$，则 (3) 给指数衰减。沿固定几何比的若干环，若 $\kappa$ 能一致趋零，则沿用[固定比例放大](../screen/variation.md#固定比例应用)给任意幂的半径比衰减。原格磁角的普通条件总变差只控制真实进入分布的平均，尚不给 (1) 的上确界。
