# 亚临界峰值迫使同一自由截面的整段电荷由激发态主导

取三维最近邻 XY 模型。固定 $\beta_0>0$，先令 $\beta_0\le\beta<\beta_\chi$。对题设的所有自由方截面与长度 $2R+2$，取
$$
 T=\max_{r\ge1}\mathcal T_r(\beta),\qquad
 \mathcal T_R(\beta)=T,\qquad L=2R+2,\quad M=(8R+1)^2 .
$$
以下常数只依赖 $\beta_0,\beta_\chi$ 及固定格点几何。沿用[原始格点传递核](proof.md) $P=K_R/\lambda_0$，两端各计半层内权。$E_q$ 为 $-\log P$ 在整数荷 $q$ 扇区的最低能量。采用连续版本的正交归一本征函数 $\phi_{q,i}$，对应能量为 $e_{q,i}$，$e_{q,0}=E_q$。对 $n\ge2$ 定义
$$
 B_q(n)=\sum_i w_{q,i}\exp(-n e_{q,i}),\qquad
 w_{q,i}=\frac{|\phi_{q,i}(\mathbf0)|^2}{|\phi_{0,0}(\mathbf0)|^2},\qquad
 \Pr_{q,n}\{i\}=\frac{w_{q,i}\exp(-n e_{q,i})}{B_q(n)} .
$$
即对固定端角配分取第 $q$ 个 Fourier 系数，再除以 $\lambda_0^n|\phi_{0,0}(\mathbf0)|^2$。这是硬端的谱权，和热迹的等重计数有区别。

## 结论

存在 $\eta,c,C>0$。只要峰值 $T$ 足够大，就在这个**同一截面**上同时有
$$
 \boxed{\begin{aligned}
 \frac{c|q|^{3/2}}{R\sqrt T}\le E_q\le\frac{C |q|}R
                   &\quad(1\le|q|\le\eta T),\\
 \Pr_{q,n}\left\{\frac{cT}R\le e_{q,i}-E_q\le\frac{CT}R\right\}
                   &\ge 1-C e^{-cT}
 \qquad (|q|\le\eta T,\quad L/3\le n\le L/2).
 \end{aligned}}                                                        \tag{1}
$$
特别地，连中性扇区也须在这一能量区间内有激发，且全部所列扇区的首态在相应固定端谱中的相对权重至多 $C e^{-cT}$。在 $q=0$ 时只用角反射偶子空间，因为奇函数在 $\mathbf0$ 为零。还可取
$$
 \boxed{\quad
 \Delta_{0,+}\le \frac C R\min\left\{T,\frac{\log(2R)}{R E_1}\right\}
       \le \frac C R\min\{T,\sqrt T\log(2R)\}. \quad}                   \tag{2}
$$
这把[平板的中性损失判据](force.md)改成了有限截面的谱限制。无需先取横向热力学极限来定义所检验的谱，也不用为各个荷分别选择截面。

## 从峰值到压强

亚临界全格点积指数衰减，见[有限尺度判据](../infrared/scale.md)。将两端去掉，等效场均为 $\beta$，用横向核随纵场增加下降及无场点积增边比较，得 $\mathcal T_r\le C_\beta (8r+1)^4 e^{-c_\beta r}$，故最大值存在。若临界上界失效，有限体积连续性和增边单调性允许取 $\beta_j\uparrow\beta_\chi$，使峰值 $T_j\to\infty$。反之临界上界若成立，所有这样的峰值一致有界。选取峰值后，以下比较不再用指数衰减率。$T\le\beta M/L$ 保证 $T$ 大时 $R$ 大。

写 $g_\beta(v)=\sup_r|B_r|^{-1}\sup_q(vq-E_q(r))$，其中 $B_r$ 在面积符号中指方截面。在[化学势压强 (5)](../lee/potential.md)取长度 $\lceil1/|v|\rceil$，有
$$
 g_\beta(v)\le C T |v|^3 \qquad (|v|\le1/32).                           \tag{3}
$$
这里只用所有半径的峰值上界，角差和分片常数在所取温区一致。对当前截面取 $v=c_0\sqrt{q/(MT)}$，$1\le q\le T$，固定 $c_0$ 充分小，得 $E_q\ge vq-Mg_\beta(v)\ge vq/2$。另一方面，由[主文 (6)](proof.md)的纪录增量界 $E_q\le C q/R$ 对 $1\le q\le\eta_0 T$ 成立。其常数可在该温区一致取定，因为迭代只用固定虚角及有界阶的单边 Bessel 比。负荷用角反射。这证明 (1) 首行。

## 同一截面上的对数损失

记 $t_n$ 为本截面长度 $n$ 的固定端曲率，$D_n=\log\sum_q B_q(n)$。用[相对角与谱矩](../lee/spectrum.md)及[端角平均](force.md)得到
$$
 0\le\log B_0(n)\le D_n\le 2\log(2)t_n,\qquad
 D_n-\log B_0(n)\le \log(2\pi)+\tfrac12\log(1+t_n).
$$
对 $L/7\le n\le L$，有 $t_n\le C T$。事实上将该截面平铺到大截面，$t_n\le M s_n$，再按[有限侧壁与平板比较](force.md)有 $n^2s_n\le C\mathcal T_{\lfloor n/8\rfloor}\le C T$。这里 $R$ 足够大。

取 $k=L/2$，$A$ 为固定的小正数。按[主文的虚角求和](proof.md)及[整数流的二倍比较](../continuity/cumulant.md)，
$$
 \tfrac12 A^2 T\le
 \log\frac{Z_L(-\mathrm i A)}{Z_L(0)}
 \le D_k-D_L+(L-k)M g_\beta(A/(L-k))
 \le D_k-D_L+C T A^3 .
$$
中间一步直接对每个 $q$ 用 $B_q(L)\le e^{-(L-k)E_q} B_q(k)$。先取 $A$ 使三次项至多为左端一半，再取 $T$ 大以消耗 $O(\log(2+T))$ 的角平均误差，有
$$
 \log B_0(k)-\log B_0(L)\ge c_1 T .                                    \tag{4}
$$
这一损失只由中性、角反射偶激发产生。

## 同时控制全部所列扇区

对所有 $q$，有
$$
 e^{-nE_q} B_0(n)\le B_q(n)\le B_0(n).
$$
右边用正配分的 Fourier 系数比较。左边为[固定面串接 (7)](quadratic.md)，将长 $an$ 的柱在每个整倍数层分别接成共同角，端点第 $q$ 次余弦矩增大，上界等于 $(B_q(n)/B_0(n))^a$，取 $a$ 次根送 $a\to\infty$ 即得。由于 $n\le k$ 时 $B_0(n)\ge B_0(k)$，由 (4) 可得
$$
 \begin{aligned}
 \mathbb E_{q,n}\exp(-(L-n)(e_{q,i}-E_q))
 &=e^{(L-n)E_q} B_q(L)/B_q(n)\\
 &\le \exp(L E_q-c_1T)\le \exp(-c_1T/2),
 \end{aligned}
$$
最后固定 $\eta\le\eta_0$ 足够小。故 $e_{q,i}-E_q\le cT/R$ 的概率对充分小的 $c$ 至多为 $e^{-c_1T/4}$。取 $j=\lfloor n/2\rfloor$，$n\ge L/3$ 时 $j\ge L/7$，同理
$$
 \mathbb E_{q,n}\exp((n-j)(e_{q,i}-E_q))
 \le B_q(j)/B_q(n)\le \exp(D_j+nE_q)\le e^{C_2 T}.
$$
因 $n-j\ge L/6$，取大常数便给出上尾，证毕。

## 中性偶隙的第二个上界

(1) 对 $q=0$ 已给 $\Delta_{0,+}\le CT/R$。另一方面令 $m=E_1$，由 (1) 有 $c/\sqrt T\le Rm\le C$。固定大常数 $A_0$，取
$$
 q_*=\lceil A_0/(Rm)\rceil .
$$
当 $T$ 足够大时 $q_*\le C_{A_0}\sqrt T\le\eta T$。按 (1) 的能量上界，先选 $A_0$ 足够大，便有 $E_{q_*}\le m q_*^2/2$。于是[二次荷谱窗 (1)](quadratic.md)强制
$$
 \frac{\min(1,\Delta_{0,+})}{m\log(2M)}
 \le C q_*^2\le \frac{C'}{(Rm)^2}.
$$
所用常数可在固定温区一致取定，软端证明中的温度依赖只通过 $m\ge c/M$。因 $T\le C R$，所得上界 $C\sqrt T\log(2R)/R$ 趋零，故可去掉截顶，得到 (2)。

因此要排除无界临界刚度，已足以在这些亚临界峰值截面上排除 (1) 的谱集中，甚至只须对中性偶空间在某个 $L/3\le n\le L/2$ 证明低于 $o(T/R)$ 的硬端谱权至少为 $\exp[-o(T)]$。目前没有这样的下界。这里先固定温度和截面作谱分解，最后才取趋临界的峰值列。(1) 首行的下界带有 $\sqrt T$ 损失，且逆温度随峰值变化，不能在固定荷极限中把它当作临界的超线性下界。
