# 自由有质量行列式在质量长度以外的相互作用

**研究推导，待复核。** 用[格点行列式](cuttail.md#结论)的无限格记号。取 $\sigma>0,\ \mu=\sqrt{2\sigma}\le1$，$q=\sum_i d_i\delta_{x_i}$ 为固定有界总荷量的整数表，$R=\min_{i\ne j}|x_i-x_j|$。这里的单荷也只读回路，不用在环面上单独放净荷。给 $D_d(\sigma)$ 如[单点项](apex.md#先送无限远距)，$G$ 为普通格点 Green 核。

## 结论

固定 $0<\alpha<1$。有
$$
  \mathcal D_\sigma(q)-\sum_i D_{d_i}(\sigma)
      =(2\pi)^2\Xi(\sigma)
                    \sum_{i<j} d_i d_j G(x_i-x_j)
               +O_{M,\alpha}\big((\mu R)^{-1-\alpha}\big),          \tag{1}
$$
其中
$$
       \Xi(\sigma)=\frac12\int_{[-\pi,\pi]^3}
                \frac{\sin^2 k_1\sin^2 k_2}
                 {(3+\sigma-\sum_j\cos k_j)^4}\frac{d^3k}{(2\pi)^3}
                     \sim \frac1{24\pi\mu}\qquad(\mu\downarrow0)
$$
按[自由极化系数](broad.md#零动量读数)。当 $\mu R\to\infty$ 时误差严格小于 $(\mu R)^{-1}$ 的阶。这个阶次不需要规定 $\mu R$ 趋于无穷的速度。

## 一枚闭桥的面积

写 $t_z=-DG\delta_z$，正向对偶键按正向格面识别。用 $b_z(x)$ 表与原格根点 $x$ 相邻、以该站为公共角的三张正向格面上 $t_z$ 的三分量，每个分量按同一个固定平移约定。对一条从 $x$ 出发的 $l$ 步闭桥，令 $\mathcal A$ 为三维有向代数面积向量。它等于整数填面逐方向求和，也等于
$$
          \tfrac12\sum_{s<l}(S_s-x)\times(S_{s+1}-S_s)
$$
按同一取向。取整数 $d$，置
$$
       W_z=e^{i\Phi_\gamma(d t_z)}-1,\qquad
       U_z=2\pi i d\, b_z(x)\cdot\mathcal A .
$$
令 $r=1+|x-z|$，$B_z=l/r^2$。对任意固定 $p<\infty$，闭桥条件下有
$$
 \begin{aligned}
        \|\mathcal A\|_p&\le C_p l,\qquad
        \|U_z\|_p\le C_{p,d} B_z,\qquad
        \|W_z\|_p\le C_{p,d}\min(1,B_z),\\
        \|W_z-U_z\|_p&\le C_{p,d}
                             B_z\min(1,\sqrt l/r).                 \tag{2}
 \end{aligned}
$$
面积界在正反两半分别用鞅估计及最大位移的各阶矩，闭合用[半程密度界](walk.md#半程与自交)。在 $r\le C\sqrt l$ 处其余界随之成立。下面只看更远处。

取根点附近半径 $c_0 r$ 的坐标立方，外荷不在其中。以 $2\pi d\, b_z(x)$ 为常场，取其线性向量势，环积分即 $-i U_z$。剩余曲率 $F$ 闭，且在距根 $u$ 的位置满足
$$
            |F|\le C_d(1+u)r^{-3},\qquad
               |\nabla F|\le C_d r^{-3},
$$
由[格点 Green 梯度及其差](dynamics.md#投影及加权估计)的二进求和，多一份差多一阶。剩余场在该盒内可用势 $a$ 表示，满足
$$
            |a|\le C_d(1+u)^2 r^{-3},\qquad
                |\nabla a|\le C_d(1+u) r^{-3}.
$$
例如将根置零，取 $a_1=0$，$a_2(x)$ 沿第一轴从零到 $x_1$ 加 $F_{12}(\cdot,x_2,x_3)$。$a_3$ 先加 $F_{23}(0,\cdot,x_3)$ 到 $x_2$，再加 $F_{13}(\cdot,x_2,x_3)$ 到 $x_1$。负坐标取反向和。直接差分并用闭性即得曲率与所列界。

在该盒退出前，每半段的剩余线积分在自由游走下的 $p$ 阶范数至多 $C_{p,d}l^{3/2}r^{-3}$。确实逐步条件均值至多 $C_d(1+u)r^{-3}$，因为正反步的和是势的一次差。鞅差用平方函数再用最大位移矩给 $C_{p,d}\sqrt l(1+\sqrt l)^2r^{-3}$。两半仍由半程比较，退出事件则有任意幂的 $(\sqrt l/r)$ 代价。非退出时剩余相位受刚才的估计，常场指数的一阶余项模至多 $|U_z|^2/2$。合并即得 (2)。

## 交叉项

把全部相位的乘积写成 $\prod_i(1+W_{x_i})$。删去各单点项，二点交叉项要取 $-E\Re(W_{x_i}W_{x_j})$。由 (2) 可将 $W$ 换成相应的 $U$。对根点求和时，每份误差代价至多
$$
     C_{M,\alpha}l^2(\sqrt l)^\alpha
           \sum_x(1+|x-x_i|)^{-2-\alpha}
                         (1+|x-x_j|)^{-2}
        \le C_{M,\alpha} l^{2+\alpha/2} R^{-1-\alpha}.              \tag{3}
$$
后式按两个半径 $|x_i-x_j|/2$ 的球和外部倍增壳求和即可。三枚或更多的项中，给每个根点取三枚含荷标号，至少一枚离根超过 $R/3$。用 (2) 的 $\min(1,B)$ 在该枚付 $C(\sqrt l/R)^\alpha$，另两枚用不加 $\alpha$ 的卷积界，其余用有界性。同一误差适用。

记 $a_l=E_{\rm br}\mathcal A_1^2$。闭桥保持立方对称，故面积的二阶矩为 $a_l I$。并且
$\sum_x b_{x_i}(x)\cdot b_{x_j}(x)=G(x_i-x_j)$，
由逐分量平移及梯度能量公式。故每一对主项正好是
$$
                    (2\pi)^2 d_i d_j a_l G(x_i-x_j) .
$$
按 $p=3/(3+\sigma)$，乘 $p^l p_l(0)/l$ 后求和，(3) 只付 $C_{M,\alpha}(\mu R)^{-1-\alpha}$，因为 $p_l(0)\le C l^{-3/2}$。系数
$$
                       \sum_{l\ge1}\frac{p^l}{l}p_l(0)a_l
                                    =\Xi(\sigma)
$$
可直接按[自由角 Hessian](polarization.md#自由标量的格步计算)读出。取沿第二轴动量 $s e_2$、沿第一轴的键平面波。每根闭桥的环积分除以 $is$ 在 $s\to0$ 时趋于第三分量的有号面积，因常量键表环积分为零。取模平方及闭桥平均，固定 $\sigma>0$ 可用 $C l^4$ 支配。故该和等于 $K_{11}^{(\sigma)}(s e_2)/(4\sin^2(s/2))$ 的极限，按[零动量读数](broad.md#零动量读数)即得。至此证明 (1)。
