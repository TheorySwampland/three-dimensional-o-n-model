# 正场横向开路的吸收概率和轴向质量

取三维自由穷竭的最近邻铁磁 XY 模型，单边耦合 $\beta>0$，指数中加 $h\sum_i X_i$，$h>0$，$X_i=\cos\theta_i$，$Y_i=\sin\theta_i$。记
$$
 M=M_\beta(h)=\langle X_0\rangle_h,\qquad
 K_h(x)=\langle Y_0Y_x\rangle_h,\qquad
 \chi_T=M/h,\qquad
 m_T(h)=\sup\{s\ge0:\sum_x e^{s|x_1|} K_h(x)<\infty\}.
$$

## 结论

设 $D=6\beta$。对一切 $s\ge0$ 满足 $D\chi_T(e^s-1)<1$ 有
$$
 \boxed{\displaystyle
 \sum_x e^{s|x|_1}K_h(x)
 \le \frac{\chi_T}{1-D\chi_T(e^s-1)},\qquad
 m_T(h)\ge \log\left(1+\frac1{D\chi_T}\right).
 }\tag{1}
$$
这给出约为 $1/\chi_T$ 的质量下界，并同时控制这个量级内的指数矩。事实上同一上界还可把距离换成开路走过的总步数，重复访问也计入。常数不依赖盒子大小，所有正场及正逆温度均可用。

## 保留削弱历史的概率转移

先在有限自由盒 $\Lambda$ 中取 $0<h<\infty$。允许非负耦合 $J_{ij}$，暂写 $D=\max_i\sum_j J_{ij}$，$M_*=\max_i m_{\mathbf1}(i)$。这里 $p\in[0,1]^\Lambda$ 表示把键改为 $p_i p_j J_{ij}$、场改为 $p_i h$，所得均值和横向核记作 $m_p(i),K_p(i,j)$。以 $p'$ 表示将 $p_i$ 替换为 $p_i\sqrt u$，$0\le u\le1$，$R=Z_{p'}/Z_p$ 为配分比。对 $f\ge0$，写
$$
 U_f(p,i)=h\sum_j K_p(i,j)p_j f_j.
$$
由[首击递推 (1)](../lee/phase/stop.md) 或[逐步削弱 (4)](../lee/transverse.md)，
$$
 U_f(p,i)=B(p,i) f_i+
 \sum_j\int_0^1 L(p,i;j,u)U_f(p',j)\,du,
\quad
 B(p,i)=\frac{h p_i}2\int_0^1 R\,du,
\quad L(p,i;j,u)=\frac{p_i p_j J_{ij}}2 R .\tag{2}
$$
该公式在点 $i$ 对 $Y_i$ 用单位圆盘积分分部，将导数落在观测量上得到第一项，落在邻边上得到第二项。若目标点也是 $i$，余段的 $Y_i$ 额外带一个 $\sqrt u$，恰由 $U_f(p',j)$ 的末端 $p'_i$ 计入。不限制 $h$ 的上界。

取 $f\equiv1$，由整体旋转的 Ward 恒等式，$U_1(p,i)=m_p(i)$。于是
$$
 m_p(i)=\frac{p_i}2\int_0^1 R
     \left(h+\sum_j p_j J_{ij}m_{p'}(j)\right)du
 \le B(p,i)\left(1+\frac{D M_*}{h}\right).\tag{3}
$$
只用到 Ginibre 给出的 $m_{p'}(j)\le M_*$。关键是每次削弱后的磁化都在同一个号数的不等式内，配分比在局部项和传播项中相同。无需假设削弱后的横向核随普通耦合增加。

从状态 $(p,i)$ 出发，以概率 $B(p,i)/m_p(i)$ 停在 $i$，其余按
$$
 \frac{L(p,i;j,u)m_{p'}(j)}{m_p(i)}\,du
$$
转移至 $(p',j)$。从 $p=\mathbf1$ 开始时 $m_p(i)>0$，零磁化状态的流入概率为零。由 (3)，任一历史后的停止概率至少
$$
 \delta=\frac{h}{h+D M_*}.
$$
若 $N$ 是停止前的转移次数，$Z$ 为末点，则 $\Pr(N\ge n)\le (1-\delta)^n$。又因 $0\le U_f\le\|f\|_\infty m_p$，(2) 除以 $m_p(i)$ 再展开 $n$ 步，余项不超过 $\|f\|_\infty(1-\delta)^n$，故
$$
 \Pr_{\mathbf1,i}(Z=j)=\frac{h K_{\mathbf1}(i,j)}{m_{\mathbf1}(i)}.
$$
特别地，$e^{s|Z-i|_1}\le e^{sN}$。对 $s\ge0$ 有
$$
 \mathbb E e^{sN}
 =1+(e^s-1)\sum_{n\ge1} e^{s(n-1)}\Pr(N\ge n)
 \le \frac1{1-(D M_*/h)(e^s-1)}
$$
只要分母严格为正。回到自由盒，用 $M_*\le M$、$D\le6\beta$，取原点为初点，乘 $m_{\mathbf1}(0)/h$。固定 $h>0$ 先让自由盒穷竭，由 Fatou 和横向核逐点极限即得 (1)。用同一界在一个小的正 $s$ 控制尾和，令 $s=0$ 可取等号，即在全空间也有 $\sum_x K_h(x)=\chi_T$。

## 临界应用

在 $\beta=\beta_\chi$，由[临界自由二点上界](../infrared/scale.md)及[自由态与正边界的比较](../continuity/current.md)，正边界磁化为零。把外部全锁到正向、固定盒后送 $h\downarrow0$、最后扩大盒子，就有 $M(h)\to0$。又由磁化率发散和有限盒线性响应，$\chi_T(h)\to\infty$。因此
$$
 \liminf_{h\downarrow0}\chi_T(h)m_T(h)\ge\frac1{6\beta_\chi},
 \qquad \frac{m_T(h)}h\longrightarrow\infty .\tag{4}
$$
这比[割线比较](../lee/slit.md)给出的线性下界多出发散因子 $1/M(h)$。由[屏蔽判据 (4)](../lee/screen.md)，亦有
$$
 g_\beta(\mu)\le hM(h)/6
 \quad\text{若}\quad
 2|\mu|\le\log(1+h/(6\beta M(h))).
$$
但 (1) 尚不足以在临界点推出三次上界。实际上所需的质量尺度为 $(hM)^{1/3}$，与 $1/\chi_T$ 的比是 $(M^4/h^2)^{1/3}$，由[临界磁化下界](../lee/transverse.md) $M\gtrsim h^{1/3}$ 可知这个比值发散。这里的概率转移每一步都带有过去的削弱记录，尚无可在整个历史上一致使用的扩散上界。
