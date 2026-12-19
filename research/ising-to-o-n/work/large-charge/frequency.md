# 直接在一个场值和一个频率读取纪录

取三维最近邻 XY，$\beta=\beta_\chi$，原柱为 $[0,2R+2]\times B_R$，$B_R=[-4R,4R]^2\cap\mathbb Z^2$，侧面自由、两端各全固定。设相对角在零点的对数配分负二阶导 $T=\mathcal T_R$ 为历次最大值。令
$$
 V_h(t)=h^2\sum_x K_h(0,x)(1-\cos(t x_1)),\qquad
 K_h(0,x)=\langle\sin\theta_0\sin\theta_x\rangle_h
$$
采用全格自由极限的齐次正场。沿用[分批减弱](adaptive.md)的 $A,\chi,\xi,\rho,Q,X_b$。本页的 $h$ 不用反解状态方程。

## 单点估计

存在只依赖模型的 $c,C>0$，对所有充分大的纪录半径及**所有** $h>0$，
$$
 \boxed{\qquad R^3 V_h(1/R)\ge c\min\{T,h^2 R^4\}.\qquad}                 \tag{1}
$$
特别地，取 $h_R^*=\sqrt T/R^2$，则
$$
 \boxed{\qquad
 T\le C R^3 V_{h_R^*}(1/R)\le C R\rho(h_R^*),\qquad
 T\le C R^{1/4} Q(h_R^*).
 \qquad}                                                               \tag{2}
$$
由此只须查看特定的正场值，且第一式只读取单一非零频率。无需对邻近场取上确界或把指数质量与二阶矩长度等同。更一般地，给定常数 $C_*>0$，若只要求 $\mathcal T_j\le C_*T$ 对 $R/512\le j\le R$ 成立，则 (1)–(2) 仍成立，常数可依赖 $C_*$。

## 把混合扭角估计截在观测尺度

先说明对于 $r\asymp R$，在固定盒 $Q_{4r}$ 的[软硬混合扭角 (1)](arm.md)中可以用 $C R^3 V_h(1/R)$ 替代 $r\rho(h)$，其中 $Q_a=[-a,a]^3\cap\mathbb Z^3$。证明中给两个相距至少 $2r$ 的软块赋速度 $0,1$，其间延拓的 $f$ 满足 $0\le f\le1$，支撑在 $Q_{7r}$ 内，Lipschitz 常数不超过 $1/r$。按该文证明，增场到全格齐次 $h$ 后，两个软块之间的曲率至多
$$
 \tfrac12 h^2\sum_{y,x} K_h(0,x)(f(y+x)-f(y))^2
 \le C R^3 h^2\sum_x K_h(0,x)\min\{1,|x|_2^2/R^2\}.
$$
对 $0\le t\le1/R$ 平均 $1-\cos(t x_1)$，所得 $1-\sin(x_1/R)/(x_1/R)$ 按连续性取值，并下界 $c\min\{1,x_1^2/R^2\}$。由[轴向反射正性谱](../lee/goldstone.md)或[二荷响应末节](harmonic.md)，$V_h(t)$ 在 $[0,\pi]$ 不减。结合立方对称可将上式控制为 $C R^3 V_h(1/R)$。其余反射和对数优化步骤原样成立。没有把单一频率的余弦差在格点上直接以下界替换。

于是[任意集中场 (1)](budget.md)在总量 $\sum w_i\le hR^3$ 时加强为
$$
 \mathsf T_J(u,w)+\mathsf T_J(v,w)
 \le C T/[1+\log_+^2(T/(R^3 V_h(1/R)))] .                              \tag{3}
$$
这里 $u,v$ 是两个端场，右边的比较只需 $r=\lfloor R/256\rfloor$ 及 $8r$ 的纪录条件。此式也适用于把原横截面两对边各添一排耦合 $\beta_\chi$ 所成的方环面，且普通边允许减弱。确实，先分片，在各片中心嵌入半径 $32r$ 的盒，半径远小于环面半周长，将盒外都锁到所选硬端后即是普通欧氏格点固定盒。因此用的仍是自由侧壁原柱的 $T$。这一步只为使切口上横向各点等价，不取周期模型的谱极限。

## 在相邻两层间切断

记横截面面积为 $B=(8R+1)^2$。先向原柱添加横向闭合边，按[相位单调性](../lee/phase/rayleigh.md)此时曲率至少 $T$。在中间相邻两层 $R,R+1$ 施加软场 $w$，每点 $hR^3/(2B)$。以 $s\in[0,\beta_\chi]$ 表示这两层之间的全部时间边的共同强度。记 $K$ 为 $u+v+w$ 背景下当前图的横向核，
$$
 F(s)=u^\mathsf T K v,\qquad U=K u,\qquad D=K v .
$$
若 $R^3 V_h(1/R)\ge c_0 T$，(1) 已成立。否则取 $c_0$ 固定得足够小，(3) 的右侧至多 $T/4$。由新增场接到 $v$ 及横向核比较，
$$
 F(\beta_\chi)\ge3T/4,\qquad
 w^\mathsf T(U+D)\le T/4\quad(0\le s\le\beta_\chi).
$$
由横向平移对称，在两切口层的每一点均有 $U_i+D_i\le C T/(hR^3)$。另一方面 $F(0)=0$，因为这时左右独立，各自正弦均值为零。用[双端导数界 (2)](derivative.md)得到
$$
 3T/4\le F(\beta_\chi)-F(0)
 \le C B\beta_\chi\, [T/(hR^3)]^2 .
$$
故 $h^2 R^4\le C T$。至此证明的是二择一
$$
 R^3 V_h(1/R)\ge c_0 T\quad\text{或}\quad h^2 R^4\le C T .
$$
取 $h_1=C_1\sqrt T/R^2$，$C_1^2>C$，则第一项成立。若 $h\le h_1$，$V_h/h^2$ 随 $h$ 不增由横向核比较给出。若 $h\ge h_1$，直接用二择一的第一项。合并即得 (1)。

由 $1-\cos v\le v^2/2$，(2) 的第一组比较随即成立。临界点有 $M(h)^2\le C\rho(h)$ 对充分小的 $h$ 成立，见[临界红外行和估计](volume.md)。$T\le C R$ 保证 $h_R^*\to0$。在此场值，
$$
 Q(h)^2=\frac{\rho(h)^3}{h M(h)}\ge c\frac{\rho(h)^{5/2}}h
       \ge c\,T^2/\sqrt R .
$$
这就得到 (2) 末式。有限频率比较 (1) 本身在其它固定正逆温度也成立，在一般有序相不能代入这一临界行和论证。

## 与严格幂次的合并

假定 $Q(h)$ 在零附近有界。按[单步谱降幅 (1)](exponent.md)存在 $0<\eta<1/2$ 使 $X_r\le C r^{2-\eta}$。在 $h=h_R^*$ 处 $\chi\le X_{\lceil4\xi\rceil}$，由横向行和的二阶矩及 $2K_h\le G$ 得出。因临界 $\chi\to\infty$，有 $\xi\to\infty$。所以
$$
 \rho=h^2\chi\xi^2\le C h^2 \xi^{4-\eta},\qquad
 \xi=Q/\rho .
$$
若只知上述 $X_r$ 界而没有 $Q$ 上界，仍可得 $T^{4-\eta}\le C R^{1-\eta} Q(h_R^*)^{4-\eta}$。若 $Q$ 有界，取此前最大纪录并作[压强和对偶比较](adaptive.md)，有
$$
 \boxed{\begin{aligned}
 \mathcal T_R&\le C R^{(1-\eta)/(4-\eta)},\\
 g_{\beta_\chi}(\mu)&\le C|\mu|^{(11-2\eta)/(4-\eta)},\\
 E_q(R)&\ge c|q|(|q|/|B_R|)^{(4-\eta)/(7-\eta)}
                 \qquad (1\le|q|\le |B_R|).
 \end{aligned}}                                                        \tag{4}
$$
压强式取充分小的 $|\mu|$，最后取 $\mu$ 等于 $\operatorname{sgn}(q)$ 乘充分小的常数和所示密度幂。常数允许依赖 $Q$ 的界。第一行的幂严格小于 $1/4$，但第三行在固定荷时的尺寸幂仍大于一。尚缺无条件排除无界纪录的估计。
