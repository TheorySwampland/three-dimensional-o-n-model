# 两段正场与整个低能带的荷分布

取三维最近邻 XY，侧壁为自由方截面 $B=B_R$，$N=|B|$，时间为原格点方向。令 $A=K/\lambda_0$，$\psi_0$ 是正的单位中性首向量，$Q$ 是整体旋转荷。每个本征值写为 $e^{-E}$，连同所属电荷 $q$ 记入联合谱。以 $P(h)$ 记全格齐次正场 $h>0$ 相对于零场的单位体积压强增量，并写
$$
 M(h)=\langle\cos\theta_0\rangle_h,\qquad
 K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,\qquad
 \rho(h)=\frac{h^2}{2}\sum_x x_1^2 K_h(x).
$$
这些读数均用自由穷竭。在层上令 $V_h$ 乘以 $\exp(h\sum_{x\in B}\cos\theta_x)$，定义
$$
 w=V_h(AV_h)^{r-1}\psi_0,\qquad r\ge1 .
$$
即从真空出发连续 $r$ 层施场。也允许各点各层使用任意 $0\le h_{t,x}\le h$，从右至左替换对应乘算子。设 $\mathcal P_{b,L}$ 是联合谱中 $|q|\ge b,\ E\le L$ 的正交投影，$b>0,\ L\ge0$。

## 谱带估计

对每个整数 $n\ge1$ 和实数 $u\ge0$，有
$$
 \boxed{\displaystyle
  \frac{\langle w,A^n e^{uQ} w\rangle}{\langle w,A^n w\rangle}
    \le \exp\!\left\{\frac{N\rho(h)}n(\cosh u-1)\right\}.}                  \tag{1}
$$
因而，设 $D=N\rho(h)/n$，
$$
 \boxed{\begin{aligned}
 \|\mathcal P_{b,L}w\|^2
 &\le 2\exp\{2rNP(h)+nL-I(b,D)\},\\
 I(b,D)&=b\,\operatorname{arsinh}(b/D)-\sqrt{b^2+D^2}+D .
 \end{aligned}}                                                        \tag{2}
$$
特别地 $I(b,D)\ge b\log(1+b/D)-b$。这里控制整个谱投影的平方范数，无需限制能带的简并度或估计周期热迹。两式对所有固定 $0<\beta<\infty$ 成立。

## 补场和有限斜坡

在有限自由柱内取两段互为时间镜像的场，第一段的末层在时间零，第二段的首层在时间 $n$。第二段源给纯虚偏移 $u$，即每个正负荷源系数分别乘 $e^{u}$、$e^{-u}$。第一段偏移零。施场区域外先留两侧等长的无场自由延伸。延伸长度趋于无穷，固定 $B,r,n,h,u$，带偏移和不带偏移的配分比即为 (1) 左侧。事实上无场延伸给真空投影，偏移按总荷守恒移至中间的 $n$ 步传递；反向约定给 $-u$，由共轭对称完全相同。$A^n e^{uQ}$ 可按共同谱定义，虚偏移后的单步核在有限截面有界且连续，故这种移位也可由 Fourier 正项展开验证。

在取延伸极限前，为整个柱子的点指定源偏移
$$
 v(t)=u\min(1,\max(0,t/n)).
$$
把每个源强度增到 $h$。由[纯虚偏移的增边增场比较](../lee/potential.md)，配分比只会增加。再由[源间开放路径上界 (1)](../lee/screen.md)，新比值的对数至多
$$
 \frac{h^2}2\sum_{i,j} K_{h,\mathrm{cyl}}(i,j)
                 \big[\cosh(v(t_i)-v(t_j))-1\big].
$$
这里每个 $K$ 都在无偏移的实场下计算。先使延伸无穷，得到固定截面的无限时间柱横向核 $K_{h,B}$。为说明传极限的支配，固定时间差 $d$ 时至多 $n+|d|$ 个起始层有非零差，角因子至多 $\cosh u-1$，且同页的固定场指数衰减在有限自由柱上一致。无需假设横向核随普通边增加而增加。

对 $|w'|\le u$ 有 $\cosh w'-1\le (w'/u)^2(\cosh u-1)$，$u=0$ 单独处理。把 $v(t+d)-v(t)$ 分成 $|d|$ 个相邻差，由 Cauchy 不等式，
$$
 \sum_{t\in\mathbb Z}\big[\cosh(v(t+d)-v(t))-1\big]
 \le\frac{\cosh u-1}{u^2}\,d^2
       \sum_t [v(t+1)-v(t)]^2
 =\frac{d^2}n(\cosh u-1).
$$
所以 (1) 右侧暂时使用
$$
 \rho_B(h)=\frac{h^2}{2N}\sum_{x,y\in B}\sum_{d\in\mathbb Z}
                  d^2 K_{h,B}((0,x),(d,y)).
$$

有 $\rho_B(h)\le\rho(h)$。为看清比较方向，先给固定 $B$ 的有限自由时间柱每根正时间边施加相同的纯虚偏移 $\mu$，所有点加齐次场 $h$。由场的角度变换，零偏移处对数配分比的二阶导数恰是
$\tfrac12 h^2\sum_{i,j}(t_i-t_j)^2 K_{h,\mathrm{cyl}}(i,j)$。可用[标记路径公式](../lee/screen.md)的二阶项直接读出。将该有限柱平铺于任意大自由盒，接回各边时沿时间仍使用同一偏移，其余边偏移为零。由纯虚单调性在原点比较二阶项，单位体积读数不超过自由穷竭的极限 $\rho(h)$。最后固定 $B,h$ 增大原柱长度，由同一指数支配和深内点收敛得 $\rho_B(h)\le\rho(h)$，证明 (1)。

## 取谱投影

将 $\langle w,A^n w\rangle$ 展为两段实场的配分比。把这两段按层计入，间隔内的无场传递是收缩。具体地，吸收首尾的 $A^{1/2}\psi_0=\psi_0$ 后，整式是两段逐层因子 $A^{1/2}V_{h_{t,\cdot}} A^{1/2}$ 中间夹 $A^{n-1}$ 的真空矩阵元。因场非负，可先在有限柱增至各施场层上的齐次 $h$，由 Ginibre 单调性得到上界。于是
$$
 \langle w,A^n w\rangle
 \le\|A^{1/2}V_h A^{1/2}\|^{2r}\le e^{2rNP(h)} .
$$
最后一步将带场增压在横向平铺，接边用 Ginibre，见[正场算子](mass.md)。在 (1) 左侧按荷与能量展开，保留 $|q|\ge b,E\le L$ 部分，正负荷权重相同，$\cosh(ub)\ge e^{ub}/2$。得到 (2) 中的指数，其中 $I$ 可取 $\sup_{u\ge0}[ub-D(\cosh u-1)]$。代入极值点即得所列公式。

## 临界纪录上的二择一

令 $T=\mathcal T_R\to\infty$ 沿任意刚度纪录列，取
$$
 h M(h)=T/R^3,\quad r=n=R,\quad
 b=\delta T,\quad L=C_1 T/R
$$
其中 $\delta,C_1>0$ 固定。因 $T\le C R$，$h\to0$，场的选取可由磁化连续性与单调性完成。由 $P(h)\le hM(h)$，(2) 给出一致上界
$$
 \boxed{\displaystyle
 \frac1T\log\|\mathcal P_{\delta T,C_1 T/R}w\|^2
 \le C_{\delta,C_1}
     -\delta\log\!\left(1+\frac{c\delta T}{R\rho(h)}\right).}               \tag{3}
$$
由[主文 (6)](proof.md)在 $\delta$ 充分小、$C_1$ 充分大时该投影包含整批低荷首态中的 $q\in[\delta T,2\delta T]$。若 $R\rho(h)=o(T)$，所有上述施场轮廓制得的向量在这整个谱带上的投影均为 $\exp[-\omega(T)]$ 量级的上界，即对每个固定 $c'>0$ 最终都小于 $e^{-c'T}$。反之，若沿某子列有一种轮廓使投影范数至少 $e^{-C_2T}$，则同列 $R\rho(h)\gtrsim T$。用
$$
 \xi(h)^2=\frac{\sum_x x_1^2 K_h(x)}{2\sum_x K_h(x)},\qquad
 \rho(h)=h M(h)\xi(h)^2
$$
可见后一情形强迫 $\xi(h)\gtrsim R$ 和 $hM(h)\xi(h)^3\gtrsim T$。

有限柱比较和二择一本身不区分有序相。只有应用到目标温度时才可另外引用[零刚度](../continuity/onset.md)的临界结论 $\rho(h)\to0$，这仍允许 $R\rho(h)\gtrsim T=o(R)$。在 $\beta_\chi$ 尚未排除低能谱带的所有这类正场投影都过小，也未证明不可出现 $hM(h)\xi(h)^3$ 无界。
