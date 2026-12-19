# 带标号边副本的三个访问矩

## 有限图的关系

沿用 [单位流](flow.md) 中有限图的记号。给定重数 $k$ 及净出量 $h=\delta_x-\delta_y$，在均匀定向与均匀配对下考察开迹 $\gamma$。令 $p_c(k)$ 是一个带编号边副本 $c$ 落在开迹上的概率，$j_c(k)$ 为该副本方向的条件均值。对 $e=(u,v)$，写 $A=G_{xu}G_{yv}$，$B=G_{xv}G_{yu}$，$F_{xy;uv}=\langle z_xz_y\bar z_u\bar z_v\rangle$，$z_w=e^{i\theta_w}$。则

$$
\boxed{\begin{aligned}
\mathbb E_{xy}\sum_{c\in e} p_c &=\frac{J_e}{2G_{xy}}(A+B),\\
\mathbb E_{xy}\sum_{c\in e} j_cp_c &=\frac{J_e}{2G_{xy}}(A-B),\\
\mathbb E_{xy}\sum_{c\in e} p_c^2 &=\frac{J_e}{2G_{xy}}F_{xy;uv}.
\end{aligned}}                                                               \tag{1}
$$

左边是先给定总重数，取条件期望后才乘；并非一次实际配对的乘积。与 [温度导数](flow.md) 的 $\mathbb E_{xy}\sum_{c\in e}j_c^2=J_e\partial_{J_e}\log G_{xy}$ 合用，Cauchy–Schwarz 正好给 [行列式下界](charge.md)。外腿重合时均按标签计数。

**证明。** 设 $c$ 是指定副本，删除它只留下两个额外带号端头。余下重数记为 $n=k-\mathbf e$。记 $d=\delta_u-\delta_v$，$a=\delta_x+\delta_y-\delta_u-\delta_v$，$A_q$ 仍是给定重数后独立公平定向的净出量概率。则

$$
2A_h(k)=A_{h-d}(n)+A_{h+d}(n),\qquad
2A_h(k) j_c=A_{h-d}(n)-A_{h+d}(n).
$$

还有

$$
2A_h(k) p_c=A_a(n).                                                          \tag{2}
$$

可在原图中给 $x,y$ 加上两个相反的外腿使入出平衡，再把副本 $c$ 在两个端点改为外腿，保留所有局部无向配对。此时四条外腿的三个无向端点配对为 $xy|uv,xu|yv,xv|yu$。每种配对权重为闭圈的二选一定向数除以各点半度阶乘的乘积。原来 $c$ 位于开迹上，恰好是后两种配对。对这两种配对，各自恰有一种 $c$ 的方向与端头符号相容。反之，把 $x,y$ 取同号、$u,v$ 取另一个同号时，允许的也恰是这两种配对，权完全相同。最后自由定向的总数在删除一个副本后减半。等价的四端计数见 [定向数分解](../../switch/identity.md)。因此 (2) 成立，包括 $A_h(k)=0$ 时右边也必为零。

利用 $k_eW(k)=2J_eW(n)$，对三项分别用两份定向的 Fourier 恒等式，即得 (1)。

## 在柱体上的精确化

取 [一荷柱体](cylinder.md)，$E_R=\log(\lambda_0/\lambda_1)$，$a_s=\langle\psi_1,z_s\psi_0\rangle$，横坐标为 $s\in B_R$。写

$$
B_s=\lambda_1^{-1}\langle\psi_1,z_s K_{\rm tr} z_s\psi_{-1}\rangle,
\qquad A_R=\sum_s a_s^2,\qquad B_R^{(2)}=\sum_s B_s ,
$$

其中 $K_{\rm tr}$ 是时间一步的传递核，$\psi_{-1}=\overline{\psi_1}$。$B_R$ 仍记横截面，$B_R^{(2)}$ 是单独定义的非负标量。

则

$$
\boxed{\begin{aligned}
W_R&=\beta\cosh(E_R)A_R,\\
\mathbb E\sum_{c\in\mathcal C_0} j_cp_c
 &=\beta\sinh(E_R)A_R=\tanh(E_R)W_R,\\
\mathbb E\sum_{c\in\mathcal C_0} p_c^2&=\tfrac\beta2 B_R^{(2)}.
\end{aligned}}                                                               \tag{3}
$$

推导取时间 $-n,n$ 的外腿在同一横坐标 $o$，端层内部权重各半。对中央垂直边 $u=(0,s),v=(1,s)$，式 (1) 中 $A/G_{xy},B/G_{xy}$ 分别趋于 $a_s^2 e^{E_R},a_s^2 e^{-E_R}$。例如 $A$ 中两段一荷传播长度为 $n$ 和 $n-1$，分母长度为 $2n$，端向量的最大特征投影消去。$F_{xy;uv}$ 在左、右长段分别以 $-1,+1$ 荷传播，中间一步由 $z_s K_{\rm tr}z_s$ 连接两个扇区（也可取整体复共轭）。故 $F_{xy;uv}/G_{xy}\to B_s$。概率一侧取同一个重数上两次条件独立的定向和配对。由于单位割在过去和未来各出现无穷多次，中央边是否位于贯穿迹可在最近两个单位割之间判断。先限制所需窗口、再放宽，由平稳流极限及有限柱中央箭头数的一致二阶矩，三项都收敛。二阶矩的一致性可对固定中央步把耦合乘上常数并用连续传递核的范数界，或用 [有限荷的移荷估计](charge.md)。

令 $H_R=-\partial_{\log\beta}E_R$，由 (3) 有

$$
H_R B_R^{(2)}\ge 2\beta\sinh^2(E_R)A_R^2,\qquad
\partial_\beta\coth(E_R)\ge 2A_R^2/B_R^{(2)} .                              \tag{4}
$$

第一式还可将 $H_R$ 换成仅微分纵边耦合的版本。若 $\beta_\chi\le\beta<\beta_m$，由 [内壳微分界](../../os/temperature.md) 与 [柱体的必要条件](cylinder.md)，$\tanh(E_R)W_R=o(1)$。因此在假设的中间温区内，用另一次配对的通行读数 $p_c$ 作为测试时，只靠 (3) 的第二式不能逼出正的净流比例。真正待控制的是条件定向的二阶矩 $H_R$，或电荷二的 $B_R^{(2)}$。这个区别在 (4) 中仍然保留。
