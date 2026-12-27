# 沿圆球三维中心积分后的标量势

**条件推导，待复核。** 在[磁场轨道](orbit.md)的同一假设下。把[全尺度积分](../isolation/period.md#泛函)中的欧氏中心换成大圆球的全部中心。对每个尺度只取一份标量势，由四形式的三个中心槽产生。该势有三种估计，分别在普通二阶、共形群生成元，以及以另一份独立磁场为方向的导数上。最后一种用一列逼近的势陈述，不假设磁场概率下的方向导数可闭。

## 一形式的有界逆

取 $K=SO(4)$，$G=SO^+(4,1)$，[四个生成元](orbit.md#磁场概率空间上共形群的零次和一次谱隙)仍记 $X_i$，$\partial f=(X_i f)_i$。用 $P_K$ 表 $K$ 平均，$A_s=U(\exp sX_1)$，在 $K$ 不变部分置
$$
             J=P_K A_\ell P_K,\qquad
             \mathcal T v=-\int_0^\ell P_K A_s v_1\,ds .
$$
选固定充分大的 $\ell$，则
$$
                \|J\|_{\mathcal H^K}\le\tfrac12,\qquad
                  \mathcal T\partial f=(I-J)f.                              \tag{1}
$$
由[标量球函数 (5)–(6)](orbit.md#标量)及标量谱隙即可。取独立同律的 $\Phi'$，在 $(\Phi,\Phi')$ 上作同一群作用。在**每份分别为奇**的联合二阶空间的 $K$ 不变部分，同一 $\ell$ 也给 $\|J\|\le1/2$。确实，稠密测试用两份分别奇的磁词乘积，每份与远移试验至少留一条跨边，相乘仍给[矩阵元 (3)](orbit.md#光滑试验的球矩阵元)的 $e^{-2\Delta t}$，随后同一标量证明适用。

取场上的光滑实一形式 $\beta$，在同时变换基点和方向时 $K$ 不变、内部半周不变。写
$$
        v_i=\beta_\Phi(X_i\Phi),\qquad
               b(\Phi,\Phi')=\beta_\Phi(\Phi').
$$
这里 $X_i\Phi$ 指作用于场的无穷小搬运。$b$ 分别为奇，$v$ 为等变四元组，因而每一分量均值零。设涉及的导数和读数有二阶矩。下式的 $Y,Z$ 遍历固定的旋转基，假设
$$
 \sum_{Y,Z}\|(d_\Phi\beta)(Y\Phi,Z\Phi)\|_2+\sum_{i,j}\|(d_\Phi\beta)(X_i\Phi,X_j\Phi)\|_2+
             \|(d_\Phi\beta)(X_1\Phi,\Phi')\|_2\le e .              \tag{2}
$$
取
$$
        f_N=\sum_{j=0}^{N-1} J^j \mathcal T v,\qquad
                      f=(I-J)^{-1}\mathcal T v .
$$
则
$$
 \boxed{\begin{aligned}
       \|f\|_2+2^N\|f-f_N\|_2 &\le C\|v\|_2,\\
       \|\partial f-v\|_2 &\le C_\Delta e,\\
       \|(d_\Phi f_N)(\Phi')-b(\Phi,\Phi')\|_2
                           &\le C e+2^{-N}\|b\|_2 .
 \end{aligned}}                                                     \tag{3}
$$
第一行直接由 (1)。为证第二行，$\beta(Y\Phi)$ 在 $Y\in\mathfrak k$ 方向的大小还须控制。对 $Y,Z\in\mathfrak k$，不变性给
$$
         (d_\Phi\beta)(Y\Phi,Z\Phi)=\beta([Y,Z]\Phi).
$$
因此 $\|\partial v\|\le C e$，因为 $[X_i,X_j]$ 在 $\mathfrak k$ 内且每枚基元都是两旋转的交换子。由[一次谱隙 (2)](orbit.md)有 $f_*$ 满足 $\|v-\partial f_*\|\le C_\Delta e$。为在 $f-f_*$ 上再求一次 $\partial$，给出 $\mathcal T$ 的一个恒等式。对任意余闭等变 $w$，$\partial^*w=0$，有
$$
                          P_K A_s w_1=0 .
$$
事实上对任意 $K$ 不变光滑标量 $u$，$a(s)=\langle u,A_s w_1\rangle$ 满足 $a'+3\coth s\,a=0$，由[横向导数 (7)](orbit.md#标量)直接得到。零点有界故恒零。可先限制到有界谱段再取极限。因此若 $f_*$ 取为梯度正交投影的原函数，便有 $f=f_*$，并且
$$
           \|\partial(f-f_N)\|\le 2^{-N}\|v\| .
$$
最后一式用 $J$ 在标量上是中心算子的函数，梯度平方范数就是该算子的一阶矩。

为证 (3) 第三行，对路径 $s\mapsto T_{\exp sX_1}\Phi$ 求导，同时把 $\Phi'$ 作同一搬运。由场方向和 $s$ 的微分交换，
$$
  (d_\Phi \mathcal T v)(\Phi')=(I-J)b+\varepsilon,\qquad
                                      \|\varepsilon\|_2\le\ell e .
$$
确切地，$s$ 导数作用在 $\beta$ 对所搬方向的读数上，减去 $d_\Phi$ 对 $v_1$ 的导数，差为 $d_\Phi\beta$ 的这两个槽。支撑于有限群区间的积分与求导可交换。对 $J^j$ 求方向导数正好得到两份场上同时搬运的 $J^j$。逐项求和，误差用两份场的 (1)，即得第三行。

## 平移中心取完整圆球

以 $S_R^3$ 表半径 $R$ 的圆球，用单位四元数 $q$ 标号，度量乘 $R^2$。用立体图
$$
      j_R(y)=
      \frac{(1-|y|^2/(4R^2),\,y/R)}{1+|y|^2/(4R^2)} .
$$
原点对应单位元。取[普通平滑窗](../isolation/period.md#泛函)的四形式 $\alpha$，在内部取不变投影，在空间按行列式取投影。可先取光滑柱四形式再作此平均。设 $H$ 为报告支撑半径，$w=e^\tau$，$R\ge 10Hw$。以
$$
                   y\longmapsto q j_R(wy)
$$
搬运真窗，带共形权，报告噪声保持原值。记在 $(\tau,q,\Phi)$ 上拉回 $\alpha$ 并平均噪声后的四形式为 $\Omega$。沿 $q\in S_R^3$ 积分，得到 $(\tau,\Phi)$ 上的一形式
$$
            \int_{S_R^3}\Omega=F_w\,d\tau+\beta_w .                 \tag{4}
$$
约定三个纤维槽排在末尾。圆球无边界，故
$$
  d_\Phi\beta_w,\qquad \partial_\tau\beta_w-d_\Phi F_w
$$
恰为同样拉回 $d\alpha$ 后对应的两项。$\beta_w,F_w$ 在 $K$ 下不变，因圆球上的旋转由四元数的左右乘生成，右乘在局部图中另有一次三维常旋转，已由 $\alpha$ 的投影消去。对 $F_w$ 减去均值，仍记 $F_w$。

令 $\mathcal L=1+R+H+w+w^{-1}$。任意固定 $p>2$ 有
$$
 \begin{aligned}
  \|F_w\|_2+\|v_w\|_2+\|b_w\|_2
        &\le C_p\mathcal L^C \|\alpha\|_p,\\
   e_w+\|(\partial_\tau\beta_w-d_\Phi F_w)(X_i\Phi)\|_2
        &\le C_p\mathcal L^C \|d\alpha\|_p .                        \tag{5}
 \end{aligned}
$$
这里 $v_w,b_w,e_w$ 由 (2)–(3) 定义，包括两个旋转方向的项。将局部图上的中心速度、共形速度换到原窗时，向量场是一组固定共形生成元的线性组合，系数只付 $\mathcal L$ 的固定幂。作用于归一化窗及其一阶导数仍是固定幂。$\Phi'$ 的槽按原窗同分布。固定阶矩用 Wick，三个纤维槽按正交方向读，体积 $O(R^3)$。对报告上的形式先作 Hölder，再积噪声即得 (5)，幂不依赖 $p$。对一般柱投影的极限可以在报告的对应图范数下取极限。

以 $f_w$ 表 (3) 的零均值标量。给定 $w_1<w_2\le R/(10H)$，$\mathcal L_*$ 取区间上的最大值，则
$$
      \boxed{\quad
      \left\|\int_{w_1}^{w_2}F_w\,\frac{dw}{w}
                            - f_{w_2}+f_{w_1}\right\|_2
          \le C_p \mathcal L_*^C \|d\alpha\|_p .
      \quad}                                                       \tag{6}
$$
事实上 $\partial_\tau v_w-\partial F_w$ 由 (5) 控制，沿参数积分后作有界的 $(I-J)^{-1}\mathcal T$，再用 (1)。此式对场变量给出二阶误差，尚未与任何测试配对。特别可以先用二阶或略高阶报告逼近再合计。

同一证明还给 $F_w$ 和 $\partial_\tau f_w$ 的逐尺度二阶差。用 (3) 时，$N$ 仅须按所需误差取对数级。有限次积分中的最大群距离为 $O(N)$，故原来各报告与速度在最小、最大空间尺度上仍只付相应的固定幂。在 (3) 中没有将 $d_\Phi f_N$ 的极限当作一个预先存在的闭导数。
