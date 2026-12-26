# 截断荷的真空尾与四流的非高斯性

**条件推导，待复核。** 取[共同局域理论](strong.md)或[磁场表示上的压缩流](projection.md)。磁场有非零分离二点。这里只用实磁场的强局域性、磁矩的欧氏 Wick 上界、谱锥和一枚局部酉群在磁场上实现内部旋转。无需磁场伸缩协变、应力张量或状态计数。

令 $Q$ 为实时间自伴算子，$e^{\mathrm is Q}$ 在一枚非空双锥 $D$ 的磁代数上实现角 $s$ 的旋转，并与某个较大有界区类空补内的磁场强交换。例如取[截断荷](strong.md#电荷的局部酉实现)，甚至不需要假定 $e^{2\pi\mathrm iQ}=1$。记 $\nu_Q$ 为 $Q$ 在真空的谱分布。则存在常数 $C$ 及一列 $u_l\to\infty$ 使
$$
           \boxed{\quad\nu_Q\{|q|>u_l\}\ge
                          \exp(-C u_l^{3/2}).\quad}                    \tag{1}
$$
特别地，$Q$ 不能有高斯真空分布。对流的时间分量，这还排除了**全部分离四点**的 Wick 分解。

## 一列小窗的实时间四矩

记 $G(r)>0$ 为实磁分量 $\Phi^1$ 在欧氏距离 $r>0$ 的二点核。正谱表示给出单调性和严格正性。格点的非负二点和固定磁窗界使 $G(|x|)$ 在局部可积，故 $r^4 G(r)\to0$。允许另有接触质量。取 $r\downarrow0$ 的一列，使
$$
        G(sr)/G(r)\le\max(1,s^{-4})\qquad(s>0).
$$
具体可在每个 $(0,1/n]$ 内取 $v^4G(v)$ 的最大点。记
$$
 X_r(f)=G(r)^{-1/2}\Phi^1(r^{-3}f(\cdot/r)),
$$
其中 $f$ 为实时间的固定实紧支光滑测试。在所选列上
$$
             \sup_r\|X_r(f)^2\Omega\|<\infty .                         \tag{2}
$$

为证 (2)，先看同一定标的欧氏场。按[单色 Wick 上界](../../../ising-to-o-n/work/os/cluster.md)，在互异点上 $n$ 阶矩绝对值至多
$$
              n!\,d^{-2n},\qquad
             d=\min(1,\min_{i\ne j}|x_i-x_j|).
$$
确实奇阶为零，偶阶至多有 $n!$ 种配对，一对付 $d^{-4}$。对碰撞处平坦的联合 Schwartz 测试，沿最近点对平移其中一点至重合，再作 $2n$ 阶 Taylor 估计即可消掉 $d^{-2n}$。这段位移至多一，把测试权重改到原位置只多 $C^n$。积分时用 $\prod_i(1+|x_i|^2)^{-2}$ 作上盖，故以[增长半范数](reconstruction.md#阶数增长)计，
$$
                   |S_{n,r}(F)|\le C^n n!\,|F|_{6n}.
$$
对 $d=1$ 直接估计。这里从一开始只在平坦测试上读欧氏数据。

因此对任意可数凸组合 $\sum p_r S_{n,r}$，仍有 $E0'$、欧氏不变、反射正性和对称性。反射正性可先在严格有序紧支测试上看，再由一致增长界延拓。组合不必聚簇。按 [OS II，§IV.2](https://doi.org/10.1007/BF01608978)，$E0',E1,E2$ 已给温和 Wightman 边界值，[OS I，§4.3](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-31/issue-2/Axioms-for-Euclidean-Greens-functions/cmp/1103858969.pdf#page=12) 给正性。聚簇仅在另一步使用。不对组合要求唯一真空。

于是每个这种组合的实时间四矩 $W_4(f^{\otimes4})$ 都有限且非负。对**有限**凸分解，这个数关于欧氏数据仿射，由有序欧氏区域上的解析唯一性和分布边值线性即得。若 (2) 失败，取递减子列 $r_l$ 上的四矩大于 $4^l$，权 $p_{r_l}=2^{-l}$。把组合拆成前 $m$ 项和一份归一的尾项，尾项的四矩非负，故组合四矩至少 $\sum_{l\le m}2^l$，矛盾。这个论证无需先知道重构映射对输入连续。

## 局域单位荷算子

写 $\lambda_r$ 为 $X_r$ 在放缩坐标中的真空二点正谱测度，能量变量 $E$ 对应物理能量乘 $r$。由上述距离一和二分之一处的欧氏二点，
$$
             \int e^{-E}\,d\lambda_r=1,\qquad
             \int e^{-E/2}\,d\lambda_r\le16 .
$$
故有固定 $L$ 使 $E\le L$ 内质量至少 $1/2$。选光滑非负实窗 $f$，积分一，支撑够小，使其 Fourier 变换在 $|p|\le E\le L$ 上模至少 $1/2$。令 $\Pi_r=\mathbf1_{[0,L/r]}(H)$，则
$$
                   \|\Pi_r X_r(f)\Omega\|\ge c>0 .
$$
内部角荷 $+1,-1$ 在这个向量中各占一半平方范数，因为 $\Phi^1=(z+\bar z)/2$，内部反射交换两者。用 $\alpha_\theta^{\rm int}$ 表内部作用，取局域收缩
$$
          C_r=\frac1{2\pi}\int_0^{2\pi} e^{-\mathrm i\theta}
            \alpha_\theta^{\rm int}\!\left(e^{\mathrm is\overline{X_r(f)}}\right)d\theta.
$$
它有荷 $+1$。真空上常数项消失，一阶项给上述荷 $+1$ 分量乘 $\mathrm i s$，余项范数由谱定理至多 $s^2\|X_r(f)^2\Omega\|/2$。由 (2)，可固定足够小的 $s>0$ 使 $\|\Pi_r C_r\Omega\|\ge c'>0$。

用固定的非负短时间窗 $h$，积分一，$|\widehat h|\ge1/2$ 于 $[0,L]$，令
$$
       A_r=\tfrac12\int h(t)\alpha_{rt,0}(C_r)\,dt,\qquad
       B_r=(1-A_r^*A_r)^{1/2}.
$$
所有平均可在强算子意义取。两者支在半径 $C_0r$ 的双锥内，分别有荷 $1,0$。时间平均对平移群的导数可移到核上，差商按 $L^1$ 收敛，故 $A_r$ 的时间导数按算子范数存在。又 $\|A_r\|\le1/2$，平方根的算子幂级数可逐项求导。因此
$$
 \begin{aligned}
  &A_r^*A_r+B_r^*B_r=1,\qquad  \|A_r\Omega\|^2\ge p_0>0,\\
  &\|[H,A_r]\|+\|[H,B_r]\|\le C/r .                                   \tag{3}
 \end{aligned}
$$
对易子按有界延拓理解，算子保持 $\operatorname{Dom}H$。导数仍局域于稍大的同阶双锥。

## 在两维空间放置多个单位荷

在 $D$ 的同一时间片上取 $m\asymp r^{-2}$ 个中心，间隔为足够大的 $r$ 的固定倍，使 (3) 的平移副本连同时间导数两两跨中心类空。各中心分别记 $X_{i,1}=A_{r,i}, X_{i,0}=B_{r,i}$，对 $\sigma\in\{0,1\}^m$ 写
$$
        T_\sigma=\prod_i X_{i,\sigma_i},\qquad
        q_\sigma=\sum_i\sigma_i,\qquad
        w_\sigma=\|T_\sigma\Omega\|^2 .
$$
乘积是荷 $q_\sigma$ 的局域收缩。跨中心交换和 (3) 给出
$$
 \sum_\sigma w_\sigma=1,\qquad
 \sum_\sigma w_\sigma q_\sigma=m\|A_r\Omega\|^2\ge p_0 m .
$$
同时有
$$
 \begin{aligned}
  \sum_\sigma\langle T_\sigma\Omega,H T_\sigma\Omega\rangle
    &=\sum_{i,b}\langle\Omega,X_{i,b}^*[H,X_{i,b}]\Omega\rangle\\
    &\le C m/r.
 \end{aligned}
$$
第一行将 $H$ 移到右端，只对被微分的那个中心保留两项，其余中心逐个求和为一。不要求各中心在真空下统计独立。

故 $q_\sigma\ge p_0m/2$ 的权重至少 $p_0/2$。其中再去掉单位范数平均能量超过 $C' m/r$ 的项，取 $C'$ 够大，仍剩至少 $p_0/4$ 的权重。总共只有 $2^m$ 项，因此其中某个 $T=T_\sigma$ 满足
$$
    q=q_\sigma\ge p_0m/2,\qquad
    w=\|T\Omega\|^2\ge (p_0/4)2^{-m},\qquad
    \langle T\Omega,H T\Omega\rangle\le C' m^{3/2}w .
$$
由正谱测度的 Jensen 不等式，
$$
          \langle T\Omega,e^{-2H}T\Omega\rangle\ge e^{-C m^{3/2}} .      \tag{4}
$$

## 从类空平移比较真空尾

取两个固定实区间 $I_+,I_-$，分别在充分大的正、负数附近，令实 $x_\pm\in I_\pm$。平移
$$
     u=(x_++x_-,\,x_--x_+,\,0)
$$
把 $D$ 移到 $Q$ 的外区。于是 $T^*\alpha_u(T)$ 在 $e^{\mathrm is Q}$ 作用下取得相位 $e^{-\mathrm i qs}$。用 $E_q=\mathbf1_{[-q/3,q/3]}(Q)$，谱平移给
$$
       E_q T^* \alpha_u(T) E_q=0,\qquad
       |\langle\Omega,T^*\alpha_u(T)\Omega\rangle|
                   \le 2\sqrt{\nu_Q\{|q'|>q/3\}} .
$$
后一式对两个区间内的全部平移成立，常数和区间与 $m$ 无关。

以 $P_1$ 记第一空间动量，采用 $U(t,x)=e^{\mathrm itH-\mathrm ix\cdot\mathbf P}$。函数
$$
   F(z_+,z_-)=\langle T\Omega,
               e^{\mathrm iz_+(H+P_1)}e^{\mathrm iz_-(H-P_1)}T\Omega\rangle
$$
在两上半平面乘积有界全纯，模至多一，连续至实边界，因 $H\pm P_1\ge0$。令 $a$ 为上一式右端与一的较小值。对每个实 $x_-\in I_-$，先用上半平面两常数定理得到 $|F(\mathrm i,x_-)|\le a^{\omega_+}$，其中 $\omega_+>0$ 是从 $\mathrm i$ 看 $I_+$ 的调和测度。再对第二变量做同一件事，得
$$
                      |F(\mathrm i,\mathrm i)|\le a^{\omega_+\omega_-}.
$$
左边就是 (4)。取 $u_l=q/3\asymp m$，得到 (1)。特别地，对任意 $\epsilon>0,\ b>3/2$，$\int e^{\epsilon |q|^b}\,d\nu_Q=\infty$。这里未断言 $3/2$ 为最优幂。

## 四点已经能检验

取 $J=j_M^0$ 或 $J=k^0$。若所有严格有序欧氏四点都满足 Wick 公式，则对 Wightman 四点也成立。每项配对用不交变量，故管域内可直接相乘，边值为相应张量积分布。只比较严格有序数据即可，不需要指定时间排序接触项。

这个假设使
$$
     D(f,g)=[J(f),J(g)]-
              \langle\Omega,[J(f),J(g)]\Omega\rangle\,1
$$
满足 $\|D(f,g)\Omega\|^2=0$。事实上在四点中反对称化一对以后，跨这对的两份配对正好抵消。取紧支测试，$D(f,g)$ 还杀掉与两支撑同时类空的任意局部词作用于真空的向量。这些向量稠密，由正谱管域唯一性即得。$D(f,g)$ 在共同不变图域上有稠定义的形式伴随，所以可闭，遂在该域为零。压缩版本只用磁词也足够。

接着归纳证明所有 $J$ 的 Wightman 矩都为 Wick 矩。均值为零。若低于 $n$ 阶已成立，将 $n$ 阶减去 Wick 矩。交换相邻两槽时，真矩与 Wick 矩的变化都是二点交换子乘剩余 $n-2$ 阶真矩，故差分布完全对称。谱条件和对称性使每个单槽动量同时在闭正锥与闭负锥内，因此全 Fourier 支撑为原点。差是多项式。取每槽紧支测试后的单槽实时间平移，因可把该槽换到最左，所得多项式由酉性有界，故不依赖这个时间平移。而对该平移取 Cesàro 平均时，真矩和 Wick 矩都趋零。确实零能量投影由谱锥和真空唯一性等于真空投影，最左单槽均值为零。因此差在各测试上为零，归纳完成。

任选按[局部实现](strong.md#电荷的局部酉实现)取的 $Q=J(g\chi)$。其实测试的幂在真空上有定义，矩由 Wick 给出高斯矩，因高斯矩确定，真空谱分布必为高斯，与 (1) 矛盾。于是时间分量的分离四阶连通核非恒零。对原格点极限还有[任一非梯度窗上的严格四阶正性](fourth.md)。
