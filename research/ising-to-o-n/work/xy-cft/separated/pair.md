# 一对带迹应力的对称接触

**条件定理，研究推导待复核。** 使用[唯一的带迹应力](unique.md)，不假设共形。令 $F$ 为固定光滑磁窗乘积，$\Omega$ 为与其支撑正距分离的有界开集。记
$$
       M_{kl}(y)=\langle T_{kl}(y)F\rangle,\qquad
       \theta_F(y)=\operatorname{tr}M(y).
$$
以下只延拓 $x,y\in\Omega$ 两个应力的碰撞，$F$ 保持远离。在[共形后的应力接触](../stress/swap.md)中两点迹已经去除。这里保留两端全部对称分量，直接用散度的相容性确定接触。

## 两端 Ward

存在实分布 $H_{ij,kl}(x,y)$，在 $x\ne y$ 为 $\langle T_{ij}(x)T_{kl}(y)F\rangle$，每对指标对称且两端可交换。设 $u$ 光滑紧支于 $\Omega$，$(\nabla u)_{ja}=\partial_a u_j$，$R_u=((\nabla u)-(\nabla u)^{\mathsf T})/2$，则
$$
 \boxed{\quad
   \int \partial_i u_j(x) H_{ij,kl}(x,y)dx
       =\big[u\cdot\nabla M+ [M,R_u]+(\operatorname{div}u)M\big]_{kl}(y).
   \quad}                                                          \tag{1}
$$
给定此约定后，$H$ 在下面指定的接触阶数内唯一。若 $u$ 在 $y$ 附近是共形速度，右侧正是维数三张量的普通一次变换。式 (1) 是对两槽分布的约定，未把这个变换当成全场的对称性。

### 真空部分

先把 $F$ 分成常数和中心化两项。常数部分单用[应力二点分解](curl.md#精确伸缩的情形)的球对称有限部乘 $E F$。对任一 $|r|^{-6}$ 乘光滑偶角函数的核，$r=x-y$，去掉 $|r|\le\epsilon$ 后，扣去零次和二次 Taylor 项产生的 $\epsilon^{-3}$ 和 $\epsilon^{-1}$ 发散系数。奇次球平均为零，故有限部存在。这也可在两个变量的中点坐标作出。沿相对位置平移等价，收缩一槽与另一槽的次序都给同一分布。

真空部分守恒。对 $\partial_i u_j$ 在球外积分只得边界，阶数为 $\epsilon^{-4}$ 乘一枚法向量及光滑速度的角积分。速度的四次齐次项为偶，故常数系数为零。其余负次幂按有限部扣掉，正次幂趋零。因此这一项满足 (1)，因为单点真空期望为零。以下只讨论 $E F=0$。

### 初始延拓

以 $r=x-y$、中点 $z=(x+y)/2$ 为坐标。两点核的偶部为 $O(|r|^{-5+\eta})$，奇部为 $O(|r|^{-4+\eta})$，某个 $\eta>0$。由[相对坐标反演估计](unique.md#相对坐标反演)，只须把两个单位插入放在 $\pm n/2$，整体反演仍交换两位置。用[减常数的偶奇延拓](unique.md#二阶法向接触消失)得 $H^0$，关于两槽交换对称。使用分割即可在 $\Omega\times\Omega$ 贴合。允许的后续修改为 $L_{ij,kl}(y)\delta(r)$，两对指标各自对称，且 $L_{ij,kl}=L_{kl,ij}$。

由同一奇偶估计，$\partial_{x_i}H^0_{ij,kl}$ 只含零阶和一阶法向接触。故对某个 $B$，
$$
      \int\partial_i u_j H^0_{ij,kl}\,dx
         =u\cdot\nabla M_{kl}+(\partial_a u_j) B_{aj,kl}.
$$
首项由局部平移 Ward 得到。对局部旋转用同一公式，给 $B(X)=[M,X]$ 当 $X$ 反对称，其中 $B(X)_{kl}=X_{ja}B_{aj,kl}$。确实，在固定分离的壳上作用另一枚应力的平移和旋转，可先在磁窗多项式上作有限距离、有限角度的积分，再用局部近似及[分离多槽极限](../stress/trace.md)，最后求导，如[两类旋转配对](collision.md#旋转可作用于另一插入)。平移测试也可先取在 $y$ 邻域平移、远处截止的速度，在固定壳上取有限平移差，再对第二应力的中心作位置导数。初始延拓对刚性梯度无局部贡献。

## 为什么可以把两端同时改成 (1)

定义
$$
                 B_*(X)=[M,(X-X^{\mathsf T})/2]+(\operatorname{tr}X) M.
$$
差 $D=B-B_*$ 只作用于对称矩阵，故在两对指标上都对称。证明它关于两对交换也对称。取 $u,v$ 均紧支于 $\Omega$，记 $X=\nabla u,Y=\nabla v$。由 $H^0$ 的交换性，
$$
     \int \partial_k v_l\big(u\cdot\nabla M_{kl}+ B(X)_{kl}\big)dy
$$
不变于交换 $u,v$。将 $B$ 换为 $B_*$ 时也有这一性质。事实上，分部积分并用 $\partial_k M_{kl}=0$，得
$$
      \int \partial_k v_l\big(u\cdot\nabla M_{kl}
                              +(\operatorname{div}u)M_{kl}\big)dy
                     =\int M:(YX)\,dy .
$$
令 $X=E+R,Y=G+Q$，$E,G$ 对称、$R,Q$ 反对称。再加 $Y:[M,R]$ 后，积分内等于
$$
                  M:(GE+QR+QE+RG).
$$
因 $M$ 对称，交换 $u,v$ 后 $GE,QR$ 只转置，另两项互换。故若 $D'_{aj,kl}=D_{aj,kl}-D_{kl,aj}$，则
$$
                        \int D'_{aj,kl}\partial_a u_j\partial_k v_l=0.
$$
取 $u_j=f e^{it p\cdot y}$、$v_l=g e^{-it p\cdot y}$，其余分量零，比较 $t^2$ 系数，得到 $D'$ 关于 $a,k$ 反对称。即使 $D'$ 是分布，该多项式比较也成立。它关于 $k,l$ 对称，故由[三个指标的换位](collision.md#双散度相容性)为零。这就证明 $D$ 两槽交换对称。

于是置 $H=H^0-D\delta(r)$ 即得 (1) 且保持两槽对称。若再加同阶接触而 (1) 不变，则用 $u$ 任意一阶射流知该接触为零。

## 取一槽的迹

设 $g\in C_c^\infty(\Omega)$，定义
$$
        L_{ij}(x;g)=\int H_{ij,kk}(x,y)g(y)dy .
$$
由 (1) 取迹，再对 $y$ 分部积分，
$$
          \boxed{\qquad \partial_{x_i}L_{ij}(x;g)
                            =(\partial_j g)(x)\,\theta_F(x) .\qquad} \tag{2}
$$
特别地，若 $g_a(y)=y_a$ 在一小球内，则在该球中 $L_{ij}(\cdot;g_a)$ 的散度为 $\delta_{ja}\theta_F$。这个表达式依赖球外的 $g_a$，没有证明它是维数二的**局部**读数，不能只据镜奇谱隙令它为零。它给出一个可以进一步检验的原函数问题。
