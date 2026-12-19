# 连接两根自由柱达一个相关长度

取三维最近邻零场铁磁 XY，$\beta=\beta_\chi$。用[主文](proof.md)的截面 $B_r=[-4r,4r]^2$、自由侧壁和原转移核 $K$。记
$$
 m=m_r=E_1(r),\qquad a_w=\langle\psi_1,z_w\psi_0\rangle,\qquad
 S_F=\sum_{w\in F}a_w^2,\qquad L_r=\log(2r),
$$
其中 $F$ 为一整条侧边，$z_w=e^{\mathrm i\theta_w}$，首向量为正 Fourier 系数的单位向量。四条侧边的 $S_F$ 相同。令 $G_0$ 为单柱无限时间自由点积，置
$$
 n=\lceil1/m\rceil,\qquad D=\{0,\ldots,n-1\}\times F,\qquad
 K_D=\big\|(G_0(u,v))_{u,v\in D}\big\|_{\ell^2(D)\to\ell^2(D)} .
$$

有只依赖于临界模型的 $c>0$ 使所有 $r\ge1$ 满足
$$
 \boxed{\quad
 m_r-m_{3r}\ge\frac{c S_F}{L_r K_D}
 \ge \frac{c' S_F}{r L_r(1+\log_+(1/(rm)))}
 \ge \frac{c''}{r^{23/4} L_r^{5/2}} .
 \quad}                                                               \tag{1}
$$
[稀疏单层接缝 (1)](../lee/sparse.md)给出了 $c m S_F/L_r^2$ 和 $c r^{-19/3} L_r^{-3}$。新估计可与它取大。特别是 $rm$ 很小时，分母中 $1/m$ 的线性损失可换为 $r$ 乘对数。下文在一整段上对**已经除去真空配分**的跨柱二点求导。再沿时间周期重复这些段，只为不同段之间的真空相互作用付费。

## 任意有限接缝的传输下界

先取两张不交的相同有限自由铁磁 XY 图，两侧标为 $A,B$，在指定的有限非空点集 $D$ 上加边 $u_Au_B$，强度同为 $s$。设 $G_s$ 是连接后归一化零场点积，$G_0$ 在单侧取原来的值。对 $x$ 在 $A$、$y$ 在 $B$，记
$$
 f_u=G_0(x,u_A),\qquad g_u=G_0(y,u_B),\qquad
 L=(G_0(u_A,v_A))_{u,v\in D}.
$$
若 $\epsilon\|L\|\le 1$，则
$$
 \boxed{\quad G_\epsilon(x,y)
  \ge \frac{\epsilon}{2}\left[
       \langle f,g\rangle - C \epsilon^2\|L\|^2\|f\|_2\|g\|_2\right].\quad} \tag{2}
$$
常数绝对。用 $f_s^\pm$ 记从 $x$ 到本侧、对侧 $D$ 的二点向量，$g_s^\pm$ 以 $y$ 为起点，本侧为 $B$。沿 $s$ 微分，每条连接边贡献
$\operatorname{Cov}_s(\cos(\theta_x-\theta_y),\cos(\theta_{u_A}-\theta_{u_B}))$。
设 $A_u=(f_s^+)_u(g_s^+)_u$，$B_u=(f_s^-)_u(g_s^-)_u$。由[温度响应的行列式下界 (1)](../infrared/sharpness/charge.md)和[复 Wick 界](../loop/overlap.md)，
$$
 2\partial_s G_s(x,y)\ge
 \sum_u\frac{(A_u-B_u)^2}{A_u+B_u}\ge
 \sum_u(A_u-3B_u).
$$
这里四点荷积分至多为 $A_u+B_u$，零分母项取零。第一项之和由 Ginibre 至少为 $\langle f,g\rangle$。

为界逆向项，在 $x$ 所在的初始图上用[带存活项的 Simon 比较 (3)](transfer.md)，取指标函数截断，得逐点不等式
$$
 f_s^+\le f+\tfrac s2 L f_s^-,\qquad
 f_s^-\le \tfrac s2 L f_s^+ .
$$
具体地，从 $D$ 上的试验点出发，保留其所属整侧，首次离开时跨越一条连接边。到达原终点的存活项只在同侧出现，离开前用单侧自由点积。$g_s^\pm$ 有相同界。于是 $s\|L\|\le1$ 时
$$
 \|f_s^-\|_2\le \tfrac23 s\|L\|\,\|f\|_2,\qquad
 \|g_s^-\|_2\le \tfrac23 s\|L\|\,\|g\|_2 .
$$
用 Cauchy–Schwarz 后积分即得 (2)。有限支撑接缝两侧可取无限时间柱，由自由穷竭和增边比较取极限。

## 一段的跨柱矩阵元

两根柱按侧面 $F$ 镜像排列，取上述 $D$。置
$$
 P=(K\otimes K)/\lambda_0^2,\quad \Psi_{ij}=\psi_i\otimes\psi_j,\quad
 V=\exp\left(\epsilon\sum_{w\in F}\cos(\theta_{w_A}-\theta_{w_B})\right),
 \qquad B=V(PV)^{n-1}.
$$
写 $b=\langle\Psi_{00},B\Psi_{00}\rangle$。则取绝对常数足够小的 $c_0>0$，使 $\epsilon=c_0/K_D\le\beta$，有
$$
 \begin{split}
 \langle\Psi_{10},B\Psi_{10}\rangle&\ge b e^{-(n-1)m},\\
 \langle\Psi_{01},B\Psi_{10}\rangle&\ge
      c b e^{-(n-1)m}\,n S_F/K_D .
 \end{split}                                                           \tag{3}
$$
第一式比较两远端同在 $A$ 的二点，增边不减。为核对第二式，取 $x=(-N,o)_A,\ y=(n-1+N,o)_B$，$o$ 为固定横向点。两柱先在时间上自由穷竭，再令 $N\to\infty$。按单柱首投影，
$$
 \begin{aligned}
 \lim_N e^{Nm} f_{(t,w)}/a_o &= e^{-tm} a_w,\\
 \lim_N e^{Nm} g_{(t,w)}/a_o &= e^{-(n-1-t)m} a_w,\\
 \lim_N e^{2Nm} G_\epsilon(x,y)/a_o^2
 &=\langle\Psi_{01},B\Psi_{10}\rangle/b .
 \end{aligned}
$$
极限中两向量的内积为 $n e^{-(n-1)m}S_F$，范数之积至多 $n S_F$。因 $(n-1)m\le1$，可取固定 $c_0$ 使 (2) 的误差至多为主项一半。对角项的极限计算相同。这里 $K_D\ge1$，若需缩小 $c_0$ 以不超过 $\beta$，只依赖于固定模型。

另有
$$
 e^{-1} n S_F\le K_D
 \le C r\big[1+\log_+(n/r)\big] .                                      \tag{4}
$$
下界用 $D$ 上每层都等于 $(a_w)_{w\in F}$ 的测试向量。对任意两层之差 $t$，点积矩阵在半正定序下支配 $e^{-|t|m}a a^{\mathsf T}$，由单柱正传递的一荷首投影即得。上界将 $G_0$ 增边到临界全格，用[红外上界](../infrared/scale.md) $C/(1+|t|+|w-w'|)$ 估计行和。距离不超过 $r$ 的二维和为 $O(r)$，较大时间差的和为 $O(r\log_+(n/r))$，其余项亦为 $O(r)$。

## 周期重复与中性代价

取整数 $k\ge16$，以 $\ell=n-1+2k$ 为周期，传递算子为
$$
 T=P^k B P^k .
$$
它自伴非负定，因为 $B=V^{1/2}(V^{1/2}P V^{1/2})^{n-1}V^{1/2}$。记 $\Lambda_j$ 为总荷 $j$ 上的首值。在 $\Phi=(\Psi_{10}+\Psi_{01})/\sqrt2$ 上用 (3) 得
$$
 \Lambda_1\ge b e^{-\ell m}(1+c n S_F/K_D).
$$
对中性值有
$$
 \log\Lambda_0\le \log b+C n r^7 e^{-c k m}.                             \tag{5}
$$
这是[单缝中性压强 (5)](../lee/sparse.md)的整段版本。具体地，在有限多个段上每次从左往右加入一个新段，把新段的 $n|F|$ 条连接边同时从零插值至 $\epsilon$。其对数增压的导数是该段所有连接边点积之和。以只有该新段时的导数为基准。两者的差非负，且至多是把前一段和新段正中间两根柱上的时间边全部切断所造成的导数损失。因为切断后各早先段不再影响新段读数，再去掉早先段并接回时间边只能增大点积。

切断用强度插值，涉及 $O(r^2)$ 条时间边。任一新连接边 $e$ 与中间边 $f$ 的点积协方差由[能量比较](../embedding/energy.md)及复 Wick 至多为
$C\max_{u\in e,v\in f}G(u,v)^2$。在 $v$ 起作半长 $\lfloor k/2\rfloor$ 的单柱时间带首次越界，带内无连接边，共 $O(r^2)$ 个出口。第一因子增边到单根无限柱后由一荷范数至多为 $e^{-m\lfloor k/2\rfloor}$，第二因子至多为一。故 $G(u,v)\le C r^2 e^{-c k m}$。求和并积分两次即得 (5) 的误差，每段至多支付一次。确切地，先取固定 $j$ 段，时间两端自由穷竭后得到
$$
 \langle\Psi_{00},T^j\Psi_{00}\rangle\le b^j \exp(C j n r^7 e^{-c k m}).
$$
各总荷扇区的 Fourier 矩阵元严格正，因 $P$ 可在各柱固定荷内连通所有配置，$V$ 可以转移任意整数荷。由中性首投影，取 $j$ 次根再令 $j\to\infty$ 即证 (5)。

## 选取间隔与临界指数损失

保留单条时间链及[虚角平摊](../lee/spectrum.md)分别给出 $c/r^2\le m\le C$ 中的上界及下界。由[最近一面估计 (5)](repulsion.md)和[距离权估计 (3)](profile.md)，
$$
 S_F\ge c r^{-3}a_*^2,\qquad
 a_*^2=\max_w a_w^2\ge c r^{-7/4}L_r^{-1/2},
$$
其中最大值取遍整个截面。故 $n\le C r^2$，由 (4) 得 $K_D\le C r L_r$，且 $n S_F/K_D$ 有一致的逆幂下界和绝对上界。取
$k=16+\lceil C_1 L_r/m\rceil$，使 (5) 的误差至多为 $\tfrac12\log(1+c n S_F/K_D)$。于是 $\ell\le C n L_r$。在相邻两段的正中间插入单位荷，时间距离取为周期的整数倍，得到一荷衰减率 $\ell^{-1}\log(\Lambda_0/\Lambda_1)$，因为中性首态经单点乘子后与一荷首态的重叠为正。整个双柱可嵌入 $B_{3r}$ 的柱，增边并将耦合补至 $\beta_\chi$ 只能降低此衰减率。故
$$
 m_r-m_{3r}\ge\ell^{-1}\log(1+c n S_F/K_D)/2
 \ge c' S_F/(K_D L_r),
$$
得到 (1)。

若 $m\le(10r)^{-1}$，还可在最后一步保留全格振幅。令 $j=\lfloor1/m\rfloor$，$H=jG(je_1)$，$G$ 是全格自由点积。[自选尺度证明 (4)–(5)](scale.md)给 $a_*^2\ge c H^{1/3} r^{-5/3}L_r^{-1/2}$，故
$$
 m_r-m_{3r}\ge
 \frac{c H^{1/3}}{r^{17/3} L_r^{3/2}(1+\log_+(1/(rm)))} .
$$
这与 (1) 可取大。接缝段共 $n$ 层，未连接轴向传播时间为每段内部的 $n-1$ 步加相邻两段之间的 $2k$ 步。

有限图的 (2) 不使用临界性。(4) 的行和上界及最后的壁上振幅下界用了 $\beta_\chi$。本论证只比较一荷在不同截面的首值。它未给出 $R\,m_R$ 的统一正下界，也未把不同截面的能量差换成同一截面上大荷的超线性代价。
