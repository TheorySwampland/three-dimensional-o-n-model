# 带场折叠的平面和与临界刚度幂界

**研究推导，待复核。** 三维最近邻自由 XY，取 $\beta_\chi$。只用[普通二点的严格幂次](../../large-charge/magneticpower.md#结论)
$$
          G(x)=\langle s_0\cdot s_x\rangle_0
                    \le C(1+|x|_\infty)^{-1-\eta},
                         \qquad 0<\eta<1/2 .
$$
齐次正纵场 $h$ 下记 $m=M(h)$，$\rho=\rho(h)$ 是[零频刚度](../../infrared/stiffness.md#与正场的对接)。$L^{(h)}$ 表普通边的相位 Hessian 核，边中点 Fourier 变换记作 $\widehat L^{(h)}$。对 $0<h\le1$ 有
$$
 \boxed{\quad
       \|\widehat L^{(h)}(k)\|
            \le C\left(|k|^\eta+
                   m^{2\eta/(1+\eta)}+
                          (hm)^{\eta/(2+\eta)}\right).
       \quad}                                                       \tag{1}
$$
这给[从二点到柱曲率](../intersect/stiff.md#从磁二点的严格幂次到正场刚度与柱曲率)中三项幂次的改进。置
$$
   b=\frac{\eta(1+\eta)}{4-\eta+\eta^2},\qquad
   a=\frac{2\eta^2}{4-\eta+\eta^2},\qquad
   \delta=\frac{3\eta^2}{4-\eta}.
$$
则在全部这些场强和全部标准柱尺度，
$$
 \boxed{\qquad
   M(h)\le C h^b,\qquad \rho(h)\le C h^a,\qquad
             \mathcal T_R\le C R^{1-\delta}.
 \qquad}                                                            \tag{2}
$$
没有用全格距极限。若已有全格距极限，可对每个 $\eta<2\Delta-1$ 用上述结果。

## 正场下的整面绝对和

取第一坐标方向的角流 $j_b=\beta_\chi\det(s_{b^-},s_{b^+})$。关于键面折叠对称自由盒，沿用[有限盒中的正性与总和](../../ising-iii/current.md#有限盒中的正性与总和)的 $U,V,D$。纵场给折叠后的指数增加 $2h\sum_x U_x^1$，求和只取右侧点。所有坐标单项式的非负性保留，分部积分只在左边增添一项。令 $F=U_u\cdot V_v$，有
$$
   \sum_{b\text{ 穿面}}\langle j_b F\rangle_h
       +h\sum_{x\text{ 右}}\langle V_x^1 F\rangle_h
          =\tfrac12\langle s_u\cdot s_{\bar v}\rangle_h .
$$
两组和中每项非负，右侧用 $DU=-V/2$、$DV=U/2$ 和镜面对称。对右侧的相邻时间点 $u=(t,0),v=(t+1,0)$，将 $j_{uv}$ 与穿面键相乘时只留镜像奇部 $\beta_\chi(U_u\cdot V_v-V_u\cdot U_v)$。如[零场整面不等式](../../infrared/plane.md#平面不等式)，分别用上式并取无限体积，即得
$$
 \sum_{z\in\mathbb Z^2}|L^{(h)}_{11}(t,z)|
       \le\beta_\chi\langle s_0\cdot s_{2te_1}\rangle_h
       \le C(t^{-1-\eta}+m^2),\qquad t\ge1.                       \tag{3}
$$
最后用 $2K_h(x)\le G(x)$ 及同号二点至多 $m^2$，其中 $K_h(x)=\langle Y_0Y_x\rangle_h$。常数尾 $m^2$ 不直接对所有 $t$ 求和。

## 截尾后吸收

以下略去 $L$ 的场下标。对 $k=(\omega,v)$ 记 $c_t(v)$ 为 $\widehat L_{11}(\omega,v)$ 对 $\omega$ 的 Fourier 系数，$F(v)=\widehat L_{11}(0,v)$。由[反射正性和横向单调性](../../infrared/decay.md#一条直线足够)及[正场版本](../../infrared/stiffness.md#与正场的对接)，
$$
        c_t(v)\ge0,\quad F(v)=\sum_t c_t(v),\quad
           F(v)\text{ 随两个横向频率的绝对值分别不减}.
$$
记
$$
          p_*=\max\{m^{2/(1+\eta)},(hm)^{1/(2+\eta)}\},
       \qquad A=\sup_{k}\frac{\|\widehat L(k)\|}
                                     {|k|_\infty^\eta+p_*^\eta}.
$$
$A$ 对固定 $h>0$ 有限。$p_*$ 大于固定正数时由 $\|\widehat L\|\le\beta_\chi$ 即足够。下面设它充分小。

先记录反射正则化的直接推论，
$$
       |L_{ij}(x)|\le C A r^{-3}(r^{-\eta}+p_*^\eta),
                  \qquad r=1+|x|_\infty.                            \tag{4}
$$
在[空间正则化](../../infrared/decay.md#空间正则化)中把 $D(R)$ 换成 $r^3 |L_{ij}(x)|/(r^{-\eta}+p_*^\eta)$ 对 $|x|_\infty\le R$ 及方向的最大值。各方向的反射正压缩仍给 $O(D(C_0r)r^{-4}(r^{-\eta}+p_*^\eta))$ 的一步差分。半径 $\epsilon r$ 的平滑平均上界由 $A$ 分别给出 $C A(\epsilon r)^{-3-\eta}$ 和 $C A p_*^\eta(\epsilon r)^{-3}$ 两项。故 $D(R)\le C_\epsilon A+C\epsilon D(C_0R)$，用 $D(R)\le C A(1+R)^{3+\eta}$ 迭代，得 (4)。

对 $p_*\le p\le\pi/(2H)$，取 $\omega=Hp$，$H$ 是充分大的固定常数。写 $\mathbb E_p$ 为 $v$ 在 $[p,2p]^2$ 上的均匀平均。对 $D\ge1$，由 $c_t\ge0$，平均的长时间尾满足
$$
    \mathbb E_p \sum_{|t|>D/p} c_t(v)
      \le C p^{-2}\sum_{t>D/p}L_{11}(te_1)
      \le C D^{-2} A p^\eta .
$$
这里用全部横向频率的积分恰为同一直线上的核，再用 (4)。由 (3)，短时间的差对每个 $v$ 满足
$$
   \sum_{1\le t\le D/p} c_t(v)(1-\cos(\omega t))
      \le C_H p^\eta+C D m^2/p\le C_{H,D}p^\eta .
$$
故
$$
      F(p,p)\le\mathbb E_p\widehat L_{11}(\omega,v)
                    +C_{H,D}p^\eta+C D^{-2} A p^\eta .               \tag{5}
$$

把普通边梯度相位搬到纵场方向，写 $d_j(k)=2\sin(k_j/2)$。与[轴向 Ward 计算](../../infrared/stiffness.md#与正场的对接)相同，在任意频率有
$$
      d(k)^\top\widehat L(k)d(k)
                   =hm-h^2\widehat K_h(k)\le hm.
$$
具体地，取有限支撑顶点角 $\psi$，各场端相位为 $\psi_x$ 时的二次型为 $hm\|\psi\|_2^2-h^2\langle\psi,K_h\psi\rangle$。对普通边加 $\nabla\psi$ 给同一二次型。取 Fourier 变换即得上式。用矩阵半正定性把第一方向与余下两方向分开，
$$
   \widehat L_{11}(\omega,v)
      \le C\left(\frac{hm}{\omega^2}+
                   \frac{p^2}{\omega^2}A\omega^\eta\right)
      \le C p^\eta(1+H^{\eta-2}A).
$$
代回 (5)。在 $|v|_\infty<p_*$ 时取 $p=p_*$ 的上界，在较高频率用 $\beta_\chi$。由对角上界、坐标对称及 $\widehat L_{11}(k)\le F(v)$，
$$
         A\le C_{H,D}+C(D^{-2}+H^{\eta-2})A.
$$
以 $H,D$ 先后取大即得 (1)。

## 由行和返回柱体

正场 Ward 等式给 $\chi=\sum K_h=m/h$、$\rho=hm\xi^2$，其中 $\xi$ 为[二阶矩长度](../../large-charge/volume.md#正场二阶矩体积与自由柱刚度的有限尺度反向估计)。临界时 $\chi\to\infty$。半径 $4\xi$ 内至少有一半行和，由 $2K_h\le G$ 得 $\chi\le C\xi^{2-\eta}$。若 $p_*=(hm)^{1/(2+\eta)}$，则 $m\le h^{(1+\eta)/(3+\eta)}\le h^b$。否则 (1) 在零频率给 $\rho\le C m^{2\eta/(1+\eta)}$，所以
$$
      m/h\le C \left(h^{-1}m^{-(1-\eta)/(1+\eta)}\right)^{1-\eta/2},
$$
仍得 $m\le C h^b$。这两种情形代回 (1)，利用 $(1+b)/(2+\eta)\ge 2b/(1+\eta)$，给 $\rho\le C h^a$。最后在标准柱纪录 $T=\mathcal T_R$ 上用[单频估计 (2)](../../large-charge/frequency.md#单点估计)，
$$
             T\le C R\rho(\sqrt T/R^2)
                      \le C R^{1-2a}T^{a/2}.
$$
整理并取最后纪录得到 (2)。这仍是正幂的曲率上界，尚未给出一致常数。
