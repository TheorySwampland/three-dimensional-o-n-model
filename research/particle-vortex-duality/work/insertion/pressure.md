# 正场二阶矩长度与化学势增压

**原格推导，待复核。** 三维最近邻铁磁 XY。先固定任意 $0<\beta<\infty$，用[正场刚度的记号](../../../ising-to-o-n/work/lee/stiffness.md)。令 $P(h)$ 为齐次正场单位体积压强增量，$M(h)=P'(h)$，$g(\mu)$ 为[无场化学势增压](../../../ising-to-o-n/work/lee/potential.md)，$D(\mu,h)$ 为保留 $h$ 后的化学势增压。写
$$
  K_h(x)=\langle \sin\theta_0\sin\theta_x\rangle_h,\quad
  \chi(h)=\sum_x K_h(x)=M(h)/h,\qquad
  \xi(h)^2=\frac1{2\chi(h)}\sum_x x_1^2K_h(x).
$$
取 $h>0$，$\rho(h)=h M(h)\xi(h)^2$。在正场横向质量 $m_T(h)$ 与 $\xi(h)$ 之间，不假定有反向比较。

## 三线与二次下界

有
$$
 \boxed{\qquad
  \frac{\mu^2}{2}\rho(h)
   \le D(\mu,h)
   \le (1-\lambda)P\left(\frac{h}{1-\lambda}\right)-P(h)
                          +\lambda g\left(\frac{\mu}{\lambda}\right),
                    \qquad 0<\lambda<1 .
 \qquad}                                                              \tag{1}
$$
对于上界，先在自由横截面、周期时间的有限柱上用[三线式 (1)](interpolation.md#有限环面)。该式只沿时间分半步，横截面不必周期，指数 $2N$ 中的 $N$ 是时间长度。静态的同一 $\mu$ 在每层相同，故压强项正是全柱在 $\mu/\lambda$ 下的无场增压。先令时间长度趋于无穷，再取横截面极限。

下界在有限图的带磁源流上由[双定向的二次比较](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)给出。可在有限周期柱取 $\mu$ 及任意 $0<u<|\mu|$。具体当 $|\mu|/u$ 为二的整数次幂时，
$$
       D_{\rm box}(\mu,h)/\mu^2\ge D_{\rm box}(u,h)/u^2.
$$
所有磁源通过公共幽灵点加入。先送上述两个体积极限，再沿 $u=2^{-j}|\mu|$ 趋零。[屏蔽比较与正场刚度](../../../ising-to-o-n/work/lee/stiffness.md#正场刚度)给 $D(u,h)/u^2\to\rho(h)/2$，得左式。无需在无隙的极限上交换二次微分与取极限。

取 $\lambda=1/2$，由 $M(h)/h$ 不增有 $P(2h)\le4P(h)$，故
$$
               \mu^2\rho(h)\le 2P(h)+g(2\mu).
$$
以 $\mu=2/\xi(h)$ 代入，$P(h)\le hM(h)$，得到
$$
 \boxed{\quad
      g(4/\xi(h))\ge2hM(h),\qquad
      Q(h):=hM(h)\xi(h)^3
       \le32\,\frac{g(4/\xi(h))}{(4/\xi(h))^3} .\quad}                 \tag{2}
$$
相对于[平均位移估计 (6)](../../../ising-to-o-n/work/lee/stiffness.md#正场平均位移)，这里同时去掉对数损失并使用二阶矩长度。特别地，若 $g(\mu)=O(|\mu|^3)$，则 $Q(h)$ 在小场有界。即使 $\xi$ 不趋于无穷，$\xi$ 有界的部分也由 $M(h)\le1$ 即可。这给出[正场矩判据](../../../ising-to-o-n/work/large-charge/momentwindow.md)中二阶条件的必要性。没有在此证明其充分性。

## 一个半径的磁压强

令 $X_R=\sum_{|x|_\infty\le R}\langle s_0\cdot s_x\rangle_0$，$R\ge1$。对所有 $h>0$ 一致有
$$
 \boxed{\qquad P(h)\le hM(h)
                 \le C h^2 X_R+\tfrac12 g(1/R).\qquad}                \tag{3}
$$
事实上若 $hM(h)>g(1/R)/2$，由 (2) 及 $g$ 在正半轴不减知 $\xi(h)<4R$。按立方对称，归一核 $K_h/\chi$ 的 $\ell^2$ 距离平方均值为 $6\xi(h)^2$。故取固定大倍的盒时其中至少有一半质量，$2K_h\le G_0$ 及[粗倍增](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)给 $\chi(h)\le C X_R$。另一种情形已有最后一项。

还有一个直接的局部版本。对任意非负有限支撑 $H$，写 $F(H)=\log\langle\exp(\sum_x H_xs_x^1)\rangle_0$。沿 $H\wedge t$ 积分，Ginibre 单调性给
$$
 \begin{aligned}
 F(H)&=\int_0^\infty\sum_{x:H_x>t}\langle s_x^1\rangle_{H\wedge t}\,dt
       \le\sum_x P(H_x)\\
     &\le C X_R\sum_x H_x^2+\tfrac12 g(1/R)\,|\operatorname{supp} H| .
 \end{aligned}                                                        \tag{4}
$$
先在有限自由盒逐点与全格齐次场比较，再送自由极限。任意实向量外场的压强由各点取模并对齐控制，按角 Fourier 展开可见。

因此若在任意一列孤立尺度上有
$$
                          R^3g(1/R)\le C_0,                             \tag{5}
$$
则在该尺度可使用[磁板估计](interpolation.md#磁能量及强局域性)。只须把该处式 (5) 的占据盒数换成 $R^{-3}|\operatorname{supp}H|$，后者还可更小。实际逆温不超过给出 (5) 的上端时，$g$ 按增边不减，$X_R$ 则可直接用实际温度的值。这个结论只关于磁板。它还没有给出相同列上的非恒定流模指数矩。

在同一列置 $h_R=(R^3X_R)^{-1/2}$，[局部磁压强下界 (1)](../../../ising-to-o-n/work/lee/equation.md#两个方向的比较)和 (3) 给
$$
        M(h_R)\asymp\sqrt{X_R/R^3},\qquad P(h_R)\asymp R^{-3}.
$$
若 (5) 中的 $1/R$ 换成任一固定 $c/R$，$c>0$，则用 $R/c$ 后[固定倍数盒和比较](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)仍给同一结论，常数可以依赖 $c$。例如在[单周期条件 (1)](single.md)下取单个绕数的固定小指数，用[横向平铺 (5)](../../../ising-to-o-n/work/embedding/cover.md#从小指数矩到三次增压)，就得到该种 (5)。此处只用一个周期，$g(\mu)$ 对所有小 $\mu$ 的三次界更强。

## 临界点与无序侧

在 $\beta=\beta_\chi$，采用[临界等温线严格幂下界 (1)](../../../ising-to-o-n/work/xy-cft/amplitude/thermal.md)中的某个 $\eta>0$，有
$$
        \boxed{\quad
         g(1/R) X_R^{(4+\eta)/(2+\eta)}\ge c,\qquad
         R^3 g(1/R)\le C_0\ \Longrightarrow\
                        X_R\ge c_{C_0}R^{3(2+\eta)/(4+\eta)} .
        \quad}                                                        \tag{6}
$$
在 (3) 取 $h=c' X_R^{-(3+\eta)/(2+\eta)}$，将 $C h^2 X_R$ 吸收到 $hM(h)\ge c h^{(4+\eta)/(3+\eta)}$ 中即可。第二式的指数严格大于 $3/2$。没有仅由该尺度上的 $X_R$ 下界推出相邻尺度的比值下界。

在 $\beta<\beta_\chi$ 设 $m_\beta$ 是[无场轴向磁质量](../mass/threshold.md)。由[化学势零压区](../../../ising-to-o-n/work/lee/potential.md#零压区与一个温度判据)，$0<\mu<m_\beta$ 时 $g(\mu)=0$。给定任意温度列若 $\inf_R Rm_{\beta_R}>0$，就可取同一个 $c>0$ 使 $g_{\beta_R}(c/R)=0$。因此 (4) 给磁板，完全不需要临界点的附加输入。同时由 (2) 得 $\xi(h)\le4/m_\beta$，由 (3) 再令 $h\downarrow0$，即有无场磁化率与 $X_{\lceil 2/m_\beta\rceil}$ 同阶。这后一项也可由原无场正转移谱直接读出。
