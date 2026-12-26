# 只取带外磁腿的四阶检验

**研究推导，待复核。** 接[预定磁窗的恒等式](filter.md)。在原图上使磁窗与镜面的线性相关准确为零，同时消去法向的若干阶相关。磁窗只在距报告带至少固定正距离的地方取值，且三阶、四阶检验中都用这一份磁窗，不加带内回归。允许用带号的实系数。

## 结论

用三维零场最近邻单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限。假定 W，沿[宽纪录磁链](../tensor/apply.md)的共同子列，$3/2<\rho<2$。设磁核 $G$ 的 Yukawa 谱至少有 $r+1$ 个不同支撑点，$r\ge1$ 是固定整数。记 $X_i=\sqrt2 s_i^1,\ g_R=\mathbb E X_0 X_{Re_1}$。取
$$
     \frac1{2r}<\eta<1,\qquad d=\lfloor R^{1-\eta}\rfloor,\qquad
     A=M=\log R,\qquad t=A/d,\qquad
     S=Q_{\lfloor MR\rfloor}\cap\{|i_1|\le d\}.
$$
用 $q=(\sqrt2 s_i)_{i\in S}$ 并读[常速高斯报告](filter.md#有限维恒等式)。则存在预定的实磁窗 $U_R=\sum_i f_R(i)X_i$，在每个 $R$ 都可取有限支，满足
$$
 \begin{aligned}
      \operatorname{supp} f_R&\subset\{R/2\le|i_1|\le(r+2)R\},\\
      |f_R(i)|&\le\frac{C_h}{R^3\sqrt{g_R}}(1+|i'|/R)^{-h}
                         \qquad(h\ge1),\qquad i'=(i_2,i_3).
 \end{aligned}
$$
这些窗在定标后趋于固定的光滑带外窗。对于某个 $c>0$，
$$
 \boxed{\begin{aligned}
   \liminf_R\Pr\left\{\int_0^t (t-s)
                \|\kappa_s(U_R,q,q)\|^2 ds\ge c\right\}&>0,\\
   \liminf_R\Pr\left\{\int_0^t (t-s)^2
                \|\kappa_s(U_R,q,q,q)\|^2 ds\ge c\right\}&>0 .
 \end{aligned}}                                                     \tag{1}
$$
各范数按带内所有位置和颜色取有序平方和。特别若谱有无穷多个支撑点，则每个固定 $\eta>0$、$\eta<1$ 都可用。此处没有后验选窗或正交化。

## 消掉法向导数

以 $C_n(k)$ 表原图两层相隔 $n$ 时的切向谱乘子。在 $k$ 的每个远离原点及两条坐标轴的固定紧区，由[薄带单频比较](../schur/strip.md#单一切频的带宽估计)，
$$
    D_{R,n}(k)=\frac{C_n(k/R)}{R^2g_R},\quad
      0\le D_{R,n}(k)\le D_{R,0}(k)\lesssim1,\quad
      D_{R,n}(k)\longrightarrow
       A_u(k)=\int e^{-u v}\,dm_k(v)\qquad(n/R\to u\ge0).
$$
这里 $v=\sqrt{|k|^2+\lambda}$，$dm_k=d\sigma(\lambda)/(2v)$ 推到 $v$ 轴，$\sigma$ 为 $G$ 的谱。取几乎处处的版本。$D_{R,n}$ 在这些紧区各固定阶纯坐标导数也有一致上界。事实上由[条件一维谱](../../infrared/sharpness/extension.md#条件一维谱)，在任一切频坐标 $k_j$ 上三维谱密度是
$$
        \frac{1-b^2}{(1-b)^2+2b(1-\cos(k_j/R))},\qquad 0\le b<1
$$
的正混合。无轴原子由原图二点衰减。对此式关于 $k_j$ 求任意固定次导数，绝对值至多原式乘常数，因为 $|k_j|$ 有上下正界。对法频积分时将余弦换成一，便由 $D_{R,0}$ 控制。这些纯坐标导数界按弱导数使用即可。

取非零实偶光滑切频窗 $\psi$，支在上述区域。取非零非负 $w\in C_c^\infty((-1/4,1/4))$，置
$$
               w_j(u)=w(u-j),\qquad
         v_j(u)=\tfrac12[w_j(u)+w_j(-u)]\qquad(1\le j\le r+1).
$$
取 $r$ 行 $r+1$ 列的实矩阵
$$
      B^R_{aj}(k)=\frac1R\sum_{n\in\mathbb Z}
                     v_j^{(2a)}(n/R)D_{R,|n|}(k),\qquad 0\le a<r.
$$
以 $c^R_j(k)$ 表删第 $j$ 列后的行列式乘 $(-1)^{j-1}$，故 $B^R c^R=0$。$\psi c_j^R$ 有一致的各固定阶纯坐标导数界。以 $b_j^R$ 表它在 $\mathbb R^2$ 的 Fourier 逆变换，用 $d^* k=dk/(2\pi)^2$。这些函数实值，按任意固定幂一致衰减，并连同各固定阶导数在紧区一致收敛，因 $B^R$ 由有界收敛趋向
$$
       B_{aj}(k)=\int v^{2a} e^{-j v} W(v)\,dm_k(v),\qquad
                   W(v)=\int w(u)e^{-u v}\,du>0.
$$
最后一步对法向窗分部积分。$W$ 即使随 $v$ 增长，前面的指数仍使各固定次矩有限。

取
$$
             f_R(n,i')=\frac1{R^3\sqrt{g_R}}\sum_{j=1}^{r+1}
                                 v_j(n/R)b_j^R(i'/R).
                                                                    \tag{2}
$$
先不截断。若 $p=\operatorname{Cov}_0(q,U_R)$，其余颜色的各分量均为零，下文只写第一色。在高度 $l$ 及切频 $k/R$，由离散 Fourier 变换，
$$
 \widehat p_l(k/R)=R^2\sqrt{g_R}\,\psi(k)
         \sum_j c_j^R(k)\frac1R\sum_{n\in\mathbb Z}
                 v_j((n+l)/R)D_{R,|n|}(k).
$$
在切向 Brillouin 区的其余频率取零，因为 $\psi$ 支撑固定，充分大 $R$ 时没有混叠。按 $l/R$ 作 Taylor 展开，奇次项由 $n\leftrightarrow -n$ 消失，$2r$ 次以前的偶次项由 $B^R c^R=0$ 消失。因此
$$
           \|p\|_2^2\lesssim d R^2 g_R (d/R)^{4r}                   \tag{3}
$$
由 Plancherel 得到，切向可先在整层估计。未截断时与整张零层的线性相关严格为零。

原图 $C_0=\operatorname{Cov}_0(q,q)$ 的算子范数至多 $C d M R$，这里用[滑动红外](../../large-charge/tensorhardy.md#轴值和与盒内和)的逐点 $C/(1+|i-j|)$ 在薄带逐行求和。于是按 (3) 和 $R g_R\lesssim1$，
$$
          t\|p\|_2^2+t^2 p^\top C_0p
                 \lesssim (A+A^2M)R^2(d/R)^{4r}=o(1).              \tag{4}
$$
在 (2) 截去 $|i'|>R^2$ 只损失任意负幂，因为 $1/\sqrt{g_R}$ 至多按幂增长，各点自旋有界，且 $|S|$ 只按幂增长。故 (4) 仍成立。

## 真预测的方差

写 $U_R=(U_R^++U_R^-)/2$，前者把 $v_j$ 换成 $w_j$，后者为其镜像。给定整张零层真自旋，二者条件独立同分布，条件均值记为 $m_R^*$。于是
$$
     \lim_R\mathbb E(m_R^*)^2
       =\lim_R\mathbb E[U_R^+ U_R^-]
       =\int|\psi(k)|^2\!\int
          \left|\sum_j c_j(k)e^{-j v}\right|^2 W(v)^2\,dm_k(v)
                                                       \,d^* k>0 , \tag{5}
$$
其中 $c_j$ 是 $B$ 的带符号子式。等号可直接用上面的单频收敛和有界收敛。为证严格性，取 $B$ 的前 $r$ 列。按行列式展开并对 $r$ 个积分变量对称化，得到
$$
  \det B_{\cdot,1:r}
    =\frac1{r!}\int
       \det[v_l^{2a}]_{a,l}\det[e^{-j v_l}]_{l,j}
                         \prod_{l=1}^r W(v_l)\,dm_k(v_l).
$$
两个 Vandermonde 行列式之积在互异正 $v_l$ 处恒有同一严格符号。故该子式非零，$\sum_j c_j e^{-jv}$ 是 $e^{-v}$ 乘其上的非零至多 $r$ 次多项式，无法在至少 $r+1$ 个支撑点全为零。

最后，
$$
                 \mathbb E_t U_R=m_R^*+o_{L^2}(1).
$$
确实，切向在固定紧区内时，(2) 的极限窗可以用固定有限个分离变量的光滑窗逼近。每个正侧窗都可按正负分拆再对各法向层用[薄带复原 (1)](../onset/noisy.md#平方误差及导数)，因与真面有统一的定标距离，系数在高度的固定紧区一致。具体说，该处的层间差使用正收缩谱，出盒及触面步数界对这组高度有同一常数。另一侧同理。逼近误差在二阶范数下趋零，使用固定倍率盒和 $X_R\asymp R^3g_R$、非负二点及条件期望收缩。切向远尾可先按边长 $R$ 的盒分开，每一盒的二阶范数至多为该盒上 $(1+|i'|/R)^{-h}$ 的上界乘常数，故可一致截断。相同分盒和单轴磁矩上界给出 $\sup_R\mathbb E|U_R|^4<\infty$。

在[预定窗概率下界 (3)–(4)](filter.md#概率下界)中取 $b=0$，此时 $Z_t=\mathbb E_t U_R$。由 (4) 初始两项趋零，由 (5) 末项平方有正底且一致可积，即得 (1)。这一步先在原图确定窗及切频系数，后作报告，未对任何后验图使用反射正性。若要排除多质量，还须在这样一份带外窗上控制其中一个积分。
