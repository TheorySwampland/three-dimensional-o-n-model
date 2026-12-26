# 用割面上的普通梯度计量定荷能量

**研究推导，待复核。** 固定有限 $N\ge2$，取零场球面铁磁，正方形周期截面 $B$，面积 $A$，纵边同强度 $\beta>0$。用[定荷能量](../../continuity/density-energy.md)的真空首值 $\lambda_0$、荷 $q$ 首值 $\lambda_q$ 和 $E_q=\log(\lambda_0/\lambda_q)$，不除截面积。选取产生荷的 $X,Y$ 平面。这里把[割面上的布朗桥](../onset/seam.md#沿每条边连续读取)用在一对首态上，积分的是平方范数的**对数导数**。代价恰为 $E_q$，不要求总能量小。最后给一个只须控制旋转向量场的充分条件。

## 整步的梯度恒等式

令 $W(s)$ 是一层内部作用，$d\sigma$ 为球面概率乘积。时间一步
$$
          K(s,s')=\exp\{W(s)/2+\beta s\cdot s'+W(s')/2\}.
$$
取 $L^2(d\sigma)$ 中单位首向量 $\psi_0>0,\psi_q$，令 $F=\psi_q/\psi_0$。真空平稳一步 $s,s'$ 的联合律为 $\lambda_0^{-1}\psi_0(s)K(s,s')\psi_0(s')\,d\sigma(s)d\sigma(s')$。取独立标准正态列 $\xi$，在 $t\in\mathbb R$ 观察
$$
        y=a s+b s'+\xi,\qquad
               a=\sqrt\beta e^{-t},\qquad b=\sqrt\beta e^t.
$$
记 $p_t$ 为 $y$ 相对 Lebesgue 的密度，$m_t(y)=\mathbb E[F(s)\mid y]$，
$D_t=\int |m_t|^2 p_t$，$u_t=m_t/\sqrt{D_t}$。有
$$
 \boxed{\begin{aligned}
       &-\tfrac12(\log D_t)'=\int|\nabla u_t|^2 p_t,\qquad
       \int_{-\infty}^{\infty}\int|\nabla u_t|^2 p_t\,dt= E_q,\\
       &\int_{-\infty}^0\int|\nabla u_t|^2 p_t\,dt
        =\int_0^\infty\int|\nabla u_t|^2 p_t\,dt=E_q/2 .
       \end{aligned}}                                                \tag{1}
$$
$\nabla$ 是所有 $NA$ 个实坐标上的普通梯度。每个 $u_t$ 在共同旋转下仍有荷 $q$。

设 $d\gamma$ 为标准高斯概率，置
$$
   B_{a,j}(y)=\int e^{a y\cdot s-a^2 A/2+W(s)/2}
                                      \psi_j(s)\,d\sigma(s),\qquad j=0,q .
$$
$ab=\beta$ 恰好消去原来两层间的作用。于是
$$
      p_t\,dy=\lambda_0^{-1} B_{a,0} B_{b,0}\,d\gamma,\qquad
                        m_t=B_{a,q}/B_{a,0}.
$$
按[半图热流](../onset/create.md#同一组-mehler-演化)，$\partial_t B_{a,j}=\mathcal L B_{a,j}$，$\partial_t B_{b,j}=-\mathcal L B_{b,j}$，其中 $\mathcal L=\Delta-y\cdot\nabla$。对复函数 $H$ 和严格正函数 $P$ 同按正向方程计算，
$$
       (\partial_t-\mathcal L)(|H|^2/P)=-2P|\nabla(H/P)|^2.
$$
取 $H=B_{a,q}, P=B_{a,0}$，乘 $B_{b,0}$ 积分。伴随项相消得到 (1) 的微分式。固定有限截面及紧 $t$ 区间，函数和有限次导数至多按 $|y|$ 指数增长，$B_{a,0}$ 的倒数也有同类界。

在 $t=0$，$D_0=\lambda_q/\lambda_0$。当 $t\to-\infty$，$y/a\to s$ 依概率，$F$ 有界连续，故 $D_t\to1$。当 $t\to+\infty$，交换两侧。给定 $y$ 后 $s,s'$ 独立，且 $m_t$ 是左侧单独积分，$a\to0$，$a y\to \beta s'$。在给出 $s,s',\xi$ 的空间中，$m_t\to e^{-E_q}F(s')$，由首态方程。故 $D_t\to e^{-2E_q}$。这也证明所有有限 $t$ 下 $D_t>0$。

## 保留一根横轴的整数

$N\ge3$ 时可另择一根轴 $Z$，写 $s_i=(v_i,Z_i)$，其中 $v_i$ 含 $X,Y$。只对 $v$ 作上节的高斯观测，把纵边因子 $e^{\beta Z_i Z'_i}$ 展开，保留实际非负整数 $k_i$。记
$$
    B_{a,j,k}=\int e^{a y\cdot v-a^2|v|^2/2+W(s)/2}
             \psi_j(s)\prod_i\frac{\beta^{k_i/2} Z_i^{k_i}}{\sqrt{k_i!}}
                                                    \,d\sigma(s).
$$
在 $\sum_i k_i$ 为偶数的记录上定义
$$
       p_t(y,k)\,dy=\lambda_0^{-1}B_{a,0,k}B_{b,0,k}\,d\gamma(y),
                    \qquad m_t=B_{a,q,k}/B_{a,0,k}.
$$
仍以 $D_t=\int |m_t|^2p_t,\ u_t=m_t/\sqrt{D_t}$ 归一，此后积分包括对 $k$ 求和。则
$$
      \boxed{\quad
       \int_{-\infty}^0\int|\nabla_y u_t|^2p_t\,dt\le E_q/2 .
       \quad}                                                       \tag{2}
$$
具体的荷态可取[单平面荷首向量](../../continuity/charge-wave.md#一在纵边中间作用)中关于余轴反射不变的一个。奇总数两侧均给零。偶总数下两份真空因子严格正。

说明一个归一化细节。对给定 $v$，取 $Z_i$ 符号的正交 Walsh 基，标号为 $\eta\in\{0,1\}^B$。写 $P$ 为该基中乘 $e^{W/2}$ 的矩阵，$C$ 为纵边一步核。$P$ 对称正定，元素非负，因为逐横边展开 $Z_i Z_j$ 的指数即可。截面连通，在同奇偶块上几乎处处逐项正。$C$ 在此基上对角分块，$v,v'$ 间各块的核为正，纵边的 $Z$ 因子按 $\eta_i$ 分别用双曲余弦和双曲正弦。故 $\psi_0$ 在偶块各坐标严格正，亦可从常函数反复正转移得到。置
$$
              L_j=P\psi_j,\qquad R_j=P^{-1}\psi_j,
                  \qquad C L_j=\lambda_j R_j .
$$
$R_0>0$ 在偶块逐项成立。每个 $k$ 的半积分是对 $\eta=k\bmod 2$ 的 $L_j$ 作同一正核积分。由 Cauchy 不等式，恢复另一半后
$$
     D_t\le\lambda_0^{-1}\int\sum_{\eta}
                  \frac{|L_{q,\eta}|^2}{L_{0,\eta}}(C L_0)_\eta
           =\int\sum_{\eta}|L_{q,\eta}|^2\frac{R_{0,\eta}}{L_{0,\eta}}
            \le1 .
$$
积分是 $v$ 的球面投影先验。最后一步逐 $v$ 取 $D=\operatorname{diag}(R_0/L_0)$。正定非负矩阵 $D^{1/2}P^2 D^{1/2}$ 有严格正本征向量 $D^{-1/2}R_0$，本征值为一，故 $P^2 D P^2\preceq P^2$。应用于 $R_q$，再积分得 $\langle R_q,P^2 R_q\rangle=1$。

在 $t=0$ 仍有 $D_0=\lambda_q/\lambda_0$。按每个固定 $k$ 用 (1) 的微分计算，先积分于有限区间，再以非负梯度平方求和。上面的界给 (2)，其中无须交换无穷和与导数。这里的 $p_t$ 是割面上的概率，未将固定奇偶后的半图符号权看成自旋概率。

## 旋转向量场的充分条件

两种记录均可用。令 $J$ 在每个 $X,Y$ 平面取正转九十度，在其余轴取零，$\omega_t=\operatorname{Im}(\bar u_t\nabla_y u_t)$。逐点的荷恒等式给
$$
          q=\int Jy\cdot\omega_t\,p_t .
$$
给定 $t$ 和记录，$H$ 是实反对称矩阵场。写 $(\delta H)_i=-p_t^{-1}\sum_j\partial_j(p_t H_{ij})$，此处 $i,j$ 枚举所有实记录坐标。取足够光滑有界的 $H$，也可用截断逼近，只需各式可积。令
$$
       d_t=\int|\nabla_y u_t|^2p_t,\qquad
       r_t(H)=A^{-1}\int |Jy-\delta H|^2 |u_t|^2p_t.
$$
由反对称性，分部时 $\nabla^2u_t$ 项完全消去，故
$$
       |q|\le \|H\|_{\mathrm{op},\infty} d_t+
                                         \sqrt{A\,r_t(H)d_t}.        \tag{3}
$$
事实上 $\partial_j\omega_i$ 中的另一项正是 $\operatorname{Im}(\partial_j\bar u_t\,\partial_i u_t)$。最简单的选择 $H=J$ 得
$$
                 Jy-\delta J=J\nabla_y\log(B_{a,0}B_{b,0}),
$$
第二种记录中真空因子需带 $k$。这两种情况下右边每点都至多 $a+b$，第二种用正的 Walsh 积分。因此 (3) 至少可恢复 $|q|/A\lesssim E_q/A+\sqrt{E_q/A}$。

设 $0<\mu\ll1$，取使 $\mu q-E_q$ 最大的一枚荷，故 $E_q\le\mu q$。在 $-1<t<0$ 总能选到 $d_t\le E_q$ 的时刻。若在这样的某一时刻能取到
$$
             \|H\|_{\mathrm{op},\infty}\le 1/(2\mu),
                          \qquad r_t(H)\le D ,
$$
则 $q/A\le 4\mu D$，因而该截面的增压至多 $4\mu^2 D$。只要求在任意充分大截面上成立。故 $D\lesssim\mu^\epsilon$ 足以给出体化学势增压的严格幂改进，$D\lesssim\mu$ 足以给出[三次上界](../onset/chemical.md)。这一条件仍需证明。它用的是**按荷态模平方改权**的误差，只在真空概率下控制误差不能直接代入。
