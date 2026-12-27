# 任意局部原格读数的整面反射向量属于物理真空空间

**原格推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。用[任意阶条件秩](../surplus/row.md)、[加权两壁转移](../twoleg/matrix.md)及[有限能量上的局部压缩](../cofinal/family.md)。无需 W。下文 $Q_r=[-r,r]^3\cap\mathbb Z^3$，$S_r$ 为它的真角壁，$\Pi$ 为时间零的整张面，$D_R=Q_R\cap\Pi$，$\Omega$ 为真空，$p$ 为全格自由律。整数取整在固定余量内处理。

## 结论

若 $Z$ 为 $Q_r$ 内的有界复读数，用
$$
                 m_r(Z)=E^{\rm free}_{Q_{4r}}|E_p[Z\mid S_r]| .
$$
允许上确界任意依赖原格。将其平移至时间 $-t$，$t\ge16r$，记平移后的读数为 $Z_{-t}$，置
$$
       \psi_t=E_p[Z_{-t}\mid\Pi]\in L^2(p_\Pi).
$$
在[真实平方根态分解](../energy/plane.md#一个任意增长的有限外部)中，对向量 $\xi$ 记 $\rho^{\rm out}_R(\xi)$ 为在 $D_R$ 内作偏迹、保留整个外因子的算子。则某个 $\gamma>1/2$ 给出
$$
 \boxed{\quad
       \|\psi_t\|\le C m_r(Z),\qquad
       \big\|\rho^{\rm out}_R(\psi_t)-
                   \|\psi_t\|^2\rho^{\rm out}_R(\Omega)\big\|_1
              \le C(t/R)^\gamma m_r(Z)^2
                      \qquad(R\ge t).
       \quad}                                                       \tag{1}
$$
特别地，若格距 $1/N$ 下 $m_r(Z)\le1$ 且 $t/N$ 在固定正紧段，则沿任一磁聚点列
$$
                  \boxed{\qquad [\psi_t]\in\mathcal K_{\rm loc}.\qquad}       \tag{2}
$$
这里 $\mathcal K_{\rm loc}$ 是局部有界量子压缩生成的**完整物理真空空间**。它被包含在整个真面超积的有限物理能量闭包 $\mathcal K_{\rm f}$ 内。(2) 允许读数 $Z$ 依格距变化，也允许其支撑的物理宽度趋零。不要求它本身是量子制备或有共同二阶范数。

## 外量子切口朝内预测

记 $u_l,v_l$ 为在 $4l,\lfloor l/2\rfloor$ 处分别删去穿界边后，$S_l$ 边缘相对 $p$ 的密度。取 $8l\le R$，令 $Y$ 为 $D_R$ 外任意有限点集 $X\subset\Pi$ 上的量子收缩，先用连续有限秩核。按[整数插入](../energy/band.md#整数插入的欧氏块)取外切口 $Z_X(Y)$，令 $g_l=E_p[Z_X(Y)\mid S_l]$。有
$$
                \boxed{\qquad E_p[v_l |g_l|]\le C .\qquad}           \tag{3}
$$
常数同外点的个数、半径、核秩无关。先在关于 $\Pi$ 对称的大自由盒中删去穿过 $Q_{\lfloor l/2\rfloor}$ 的边，记所得律为 $\pi$。给定 $S_l$ 后，外部的条件律不受这次删边影响。在 $\pi$ 中用 $Z_0$ 表 $\Pi\setminus X$ 的真角。$S,T$ 分别为 $S_l$ 的开上、下半壁。赤道由 $Z_0$ 读出。记
$$
    P_z(dx)=\pi(X\in dx\mid Z_0=z),\qquad
    K_z(x,s)\,ds=\pi(S\in ds\mid Z_0=z,X=x).
$$
这里和下文也用 $X$ 表该点集的真角。则有
$$
        E_{\pi}\left(\int\|K_{Z_0}(\cdot,s)\|_{L^2(P_{Z_0})}\,ds\right)^2
                                                              \le C. \tag{4}
$$

具体地，先把内半壁 $S$ 作近端，$X$ 作远端，用[条件联合律 (1)](../surplus/row.md#条件联合律)。预读 $Z_0$ 仅是一张面上的子集，两端之间例如 $Q_{6l}\setminus Q_{2l}$ 的环完整。因此给定 $Z_0$ 的联合律有任意阶的平均一阶有限秩逼近。将秩分解转置，再用[先取初始端的矩 (5)](../surplus/row.md#先取初始端的矩)的证明，此次以 $X$ 为行变量，矩阶取二，行总变差至多二，即得 (4)。为免转置时的绝对连续性疑问，有限图中所有真实边缘都有严格正连续密度，构造的有限秩核由有界函数乘真实联合律后投影得到。亦可先将 $S$ 细分箱，将每份有号近似对 $X$ 的边缘取关于 $P_z$ 的绝对连续部，不增秩与误差，再依所引证明逐行缩入一阶单位球。递增分箱恢复 (4)。

按[切口振幅的公式](../twoleg/slit.md#结论)，给 $Y$ 用 $P_z$ 的密度平方根换图，所得收缩记 $Y_z$。则切口插入在 $Z_0,S,T$ 的测度是
$$
       \langle K_z(\cdot,t'),Y_z K_z(\cdot,s)\rangle_{P_z}
                         \,d\pi_{Z_0}(z)\,ds\,dt' .
$$
这里 $t'$ 仅表下半壁取值。用 Cauchy 和 (4)，其总变差至多 $C$。先对模至多一的 $S_l$ 测试取自由极限，内删只是一次有限边集的重权，故得到 (3)。

## 远端偏迹

置 $\theta$ 为关于 $\Pi$ 的反射，$A=Z_{-t}\overline{\theta Z_{-t}}$。由整面 Markov 性
$$
        E_p A=\|\psi_t\|^2,\qquad
        \langle\psi_t,Y\psi_t\rangle=E_p[A Z_X(Y)] .
$$
第二式仍由整数插入，$Z_{-t}$ 与镜像同零面有严格距离。对 $A$ 中两枚读数在各自的 $r$ 壁先换为预测，再同时切出两只四倍盒。按[固定比例的删边比较](../stress/volume.md#一张切口的代价)，
$$
                   |E_p A|+m_{4t}(A)\le C m_r(Z)^2 .                \tag{5}
$$
第二项可先乘任意模至多一的 $S_{4t}$ 上测试，整个计算用 $Q_{16t}$ 自由图。此处切盒只作用在各自壁预测取模之后，避免把 $m_r(Z)$ 换成 $E|Z|$。同样的两枚估计也给 $\|\psi_{\lfloor t/2\rfloor}\|\le C m_r(Z)$。

因而 (1) 只须证 $R/t$ 充分大时的偏迹估计。取 $l=\lfloor R/8\rfloor$，$b=\lfloor l/256\rfloor$，$a=1024t$。写 $f_a=E_p[A\mid S_a]$。用[两壁同点两权 (1)](../operator/wall.md#两个删边权)给 $S_{4t},S_a$，以及 $S_b,S_l$，由 (3)、(5) 得
$$
          |f_a|\le C v_a m_r(Z)^2,\qquad |g_b|\le C u_b .
$$
两次都只须将已经预测过的函数再向另一壁作条件平均。由 $E_p[u_jv_j]\le C$，
$$
   \|f_a\|_{L^2((u_a/v_a)dp)}\le C m_r(Z)^2,\qquad
   \|g_b\|_{L^2((v_b/u_b)dp)}\le C.
$$
记 $T_{ab}$ 为从 $S_a$ 至 $S_b$ 的条件平均，$\mathbf E$ 为真空均值。用[两荷与偶部的转移 (6)](../twoleg/matrix.md#真壁上的迹类读数)以及[原格两阶接线 (1)–(2)](../aperture/kernel.md#两阶接线)，有
$$
   \|T_{ab}-\mathbf E\|_{L^2((u_a/v_a)dp)\to L^2((u_b/v_b)dp)}
        \le C\sqrt{G_\infty(be_1)/G_\infty(ae_1)}
        \le C(a/b)^\gamma,\qquad\gamma>1/2 .
$$
这里 $G_\infty$ 是全格磁二点，首荷取该文有界首腿的范数即可。用真壁分隔，
$$
 \left|\langle\psi_t,Y\psi_t\rangle-
                 \|\psi_t\|^2\langle\Omega,Y\Omega\rangle\right|
     =\left|E_p[g_b(T_{ab}-\mathbf E)f_a]\right|
                      \le C(t/R)^\gamma m_r(Z)^2 .
$$
先在任一有限点集内用有限秩核强逼近，再按[整个外因子的强稠密性](../action/recovery.md#输入及两类结论)，可取全部外收缩，得到 (1)。这里的外端测试既可任意纠缠，支撑半径也没有统一限制。

## 从全体低能回到局部真空空间

固定 $m_r(Z)\le1$ 及 $t/N$ 在正紧段的列。由 (5) 后的半时范数和真实整面转移，
$$
       \psi_t=T^{t-\lfloor t/2\rfloor}\psi_{\lfloor t/2\rfloor}
$$
有统一的高能指数尾，故 $[\psi_t]\in\mathcal K_{\rm f}$。对 $R=\lceil Mt\rceil$ 用[纯化的单向量形式](../action/recovery.md)，在 $D_R$ 内有真实酉 $U_N$ 使
$$
       \big\|\psi_t-\|\psi_t\| U_N\Omega\big\|^2
                       \le C M^{-\gamma}+o_N(1).
$$
事实上两份偏迹质量相等，非零时可同时除以该质量，用保真度的迹距离下界和纯化重叠的上确界，再乘回质量。零质量时结论直接成立。

对固定 $M$，$D_R$ 在一个固定有界物理方片内，故 $[U_N\Omega]$ 在 $\mathcal K_{\rm f}$ 上的投影就是局部压缩作用于真空，属于 $\mathcal K_{\rm loc}$，见[局部压缩的能量截断 (2)](../cofinal/family.md#一个共同的嵌入)。将两份向量同时正交投影，误差只小。令 $M\to\infty$ 即得 (2)。这里没有使用随 $N$ 无界增长的物理支撑来定义局部网。

同一结论还适用于在有正间隔的几个有限盒中分别放置固定个数的读数，外加它们之外模至多一的联合角测试，整个团在固定物理盒内。只须各读数在小壁上的 $m$ 有界、相应四倍盒互离且同该测试和团的外壁留足固定比例余量。按 (5) 的证明先把各小盒切出，给整个团取得共同的 $m$ 上盖即可。
