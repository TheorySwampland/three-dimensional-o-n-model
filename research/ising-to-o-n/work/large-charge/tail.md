# 任意纪录强迫自然场值下的慢谱权重

本页将[虚角放大](amplify.md)用于**长度可调的柱子**。关键是先从原截面的低荷能量读出压强，再用压强迫使长平板的虚角增量随长度增长。这样可以把虚角放大的代价分摊在更长的区间，且无需假定正场二阶矩体积有界。

## 结论

取题设三维最近邻铁磁 XY，$\beta=\beta_\chi$，
$T=\mathcal T_R=\max_{1\le r\le R}\mathcal T_r$，横截面 $B_R=[-4R,4R]^2$ 侧壁自由。全格正场读数为
$$
 K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,\quad
 M(h)=\langle\cos\theta_0\rangle_h,\quad
 \chi_h=\sum_x K_h(x)=M(h)/h,\quad A(h)=hM(h).
$$
按[平面反射谱](../lee/goldstone.md)，用概率 $\pi_h$ 表示一维边缘，
$$
 \sum_{x_1=j}K_h(x)=\chi_h\int
  \frac{1-e^{-E}}{1+e^{-E}} e^{-E |j|}\,d\pi_h(E).
$$
记 $\mathcal S_h(v)=\chi_h\,\pi_h\{E\le v\}$，这是质量不超过 $v$ 的部分对磁化率的贡献。允许 $E=\infty$ 对应集中在 $j=0$ 的分量。

存在只依赖模型的 $c,C>0$。对所有充分大的纪录 $T$，令 $h_R>0$ 由
$$
 A(h_R)=T/R^3
$$
唯一确定。则对**同一场值**及所有实数 $a\ge1$ 同时成立
$$
 \boxed{\qquad
 \mathcal S_{h_R}\!\left(\frac C R\left(1+\frac{\log R}{a}\right)\right)
       \ \ge\ c R\, e^{-C a} .
 \qquad}                                                            \tag{1}
$$
特别地，只要纪录发散，取 $a=\max(1,(\log R)/T^{1/6})$，就有
$$
 \boxed{\qquad
 \mathcal S_{h_R}\!\left(C T^{-1/6} A(h_R)^{1/3}\right)
       \ge c R\,\exp[-C(\log R)/T^{1/6}]=R^{1-o(1)} .
 \qquad}                                                            \tag{2}
$$
右端的幂只描述下界。也可将质量窗写为 $C T^\theta/R$，把指数分母改为 $T^\theta$，其中 $0<\theta<1/3$ 任意固定。$a=1$ 给出 $O(\log R/R)$ 窗内至少 $cR$ 的贡献。即使 $T$ 比 $\log R$ 的任意正幂增长得慢，这些结论也成立。

因而原题有如下充分条件。只需存在固定 $\delta>0$ 和 $0<\epsilon<1$，使充分小的 $h>0$ 满足
$$
 \boxed{\qquad
 \mathcal S_h(\delta A(h)^{1/3})\le C_\epsilon A(h)^{-(1-\epsilon)/3}.
 \qquad}                                                            \tag{3}
$$
事实上若纪录无界，$T\le CR$ 由均摊给出，故 $h_R\to0$。在 (2) 取 $C T^{-1/6}<\delta$，而 (3) 的右端至多为 $C_\epsilon R^{1-\epsilon}$，矛盾。由[压强等价定理](../lee/potential.md)，(3) 还将给出 $g_{\beta_\chi}(\mu)=O(|\mu|^3)$。该条件容许在很小的质量上存在谱，甚至容许这部分磁化率本身发散。**这里没有证明 (3)。**

## 从有限截面到任意长的平板

令 $g=g_{\beta_\chi}$ 仍按题设自由截面定义。对任何预先给定的大常数 $D$，存在固定 $b=b(D)$ 使
$$
 g(b/R)\ge D T/R^3 .                                                 \tag{4}
$$
实际上由[原截面的边际能量估计 (6)](proof.md)，取 $q=\lfloor c_0 T\rfloor$ 有 $q\ge c_0 T/2$ 且 $E_q(R)\le C q/R$，只需在 $g$ 中取这一项，并使 $b$ 足够大。此步直接使用题设的真实转移。

现在取整数 $N=\lceil 32aR\rceil$，另取自由截面 $B_r$，面积 $M_r$。以下先固定 $R,a,N$，再令 $r\to\infty$。用 $\Phi_N(z)$ 表示长 $N$ 两全固定端在相对虚角 $\mathrm i z$ 时的对数增量，除以 $M_r$ 并取此极限。由[平板比较 (6)](slab.md)，取 $z=Nb/R$ 有
$$
 \Phi_N(z)\ge N g(b/R)\ge DNT/R^3 .                                  \tag{5}
$$
固定端只是这次读取压强的工具。没有断言长 $N$ 平板的零角曲率仍和原来一样大。

## 以原半径的厚度替代长柱两端

两组场 $U,V$ 的相对虚角对数增量记为 $F(U,V;z)$，全同向实场下的直接读数记为
$B(U,V\mid W)=U^\mathsf T K_{U+V+W}V$。在 $[0,N]$ 柱中，令 $L_0,L_N$ 为两硬端，$U_H,V_H$ 为分别在 $[2R,4R]$ 和 $[N-4R,N-2R]$ 上各点强度 $H$ 的场。无场处端层可以使用自由权。硬端由有限强度趋于无穷得到，端层内边半权或全权只差常数。取
$$
 H=e^{K a}\sqrt T/R^2
$$
其中 $K$ 是稍后选定的常数。由[虚角扭矩比较 (1)](terminal.md)，先将 $V_H$ 并到 $L_N$ 再去掉 $L_N$，对另一端重复，得到
$$
 F(L_0,L_N;z)\le F(U_H,V_H;z)
   +(\cosh z-1)\big[B(L_0,L_N\mid V_H)+B(L_0,V_H\mid U_H)\big].
                                                                         \tag{6}
$$

证明 (6) 时可用横向方环面。对固定 $N,H,z$，任一虚角增量除以 $M_r$ 后在两种侧壁下有相同极限或相同的上、下极限。为核实这一点，时间上取有限柱，新增普通边在实角零时的对数导数绝对值至多一。在两组虚角 $0,z$ 下该导数也有只依赖 $z$ 的上界。由[非对称源的局部比较 (2)](taper.md)，两种方向的单边指数读数均至多 $1+e^{2z}$。故闭合侧壁总误差为 $O_{N,z}(r)$，对有限硬端强度一致，极限仍成立。对原硬端也可先去掉固定层而只保留内邻层场。

以下在此环面上证明
$$
 B(L_0,L_N\mid V_H)+B(L_0,V_H\mid U_H)
 \ \le\ C M_r(T/R^2)e^{-2Ka/3}                                       \tag{7}
$$
对足够大的 $r$ 成立，常数与长宽之比 $N/R$ 无关。

第二项先把 $V_H$ 的最近层加到无穷。由 $K_{u+v}v=\langle\cos\theta\rangle_{u+v}-K_{u+v}u$ 及横向核比较，这只增大第二项。锁定后可截去后方，详见[软带替代 (3)–(4)](casimir.md)。因此反射后两项均为硬端 $L,J$ 之间放一条宽 $2R+1$ 的场带 $W$，带到两个端的距离都至少 $2R$。置 $S=T/R^2$。

在带中心及其下一层各放强度 $v$ 的辅助场，记为 $w$。有
$$
 B(L,J\mid W)\le B(L,J\mid w)+L^\mathsf T K_{L+W} w
 \le C M_r\left(\frac{S^2}{v^2}+\frac{v S}{RH}\right).                \tag{8}
$$
第一步是将 $w$ 并到 $J+W$ 增加曲率，再对核去场。为明确第二步的常数，在环境图上任一整层到相隔至少 $R/4$ 的一侧场组，曲率至多 $C M_r S$。把整层拆成 $O(M_r/R^2)$ 片，每片半径 $\lfloor R/64\rfloor$，把外盒锁到对侧，按[六面比较](rim.md)每片至多 $6T$。这个上界没有按纵向长度分片。

对第一项将双层间的边共同由零加至 $\beta_\chi$。全程在双层上两个硬端的单点响应 $K_{L+J+w}L,K_{L+J+w}J$ 均至多 $C S/v$，因为去掉对端、恢复普通边后两标签曲率至多 $C M_r S$，且横向平移等价。积分[双端导数上界 (2)](derivative.md)即得第一项。对第二项用[软带平移平均 (6)](casimir.md)，只在完整普通边上将宽 $\lfloor R/4\rfloor$ 的子带在带内平移，两侧相应往内固定新的硬层并截断，平均后的两个硬层分别距子带至少 $R/4$，故每点 $K_{L+W}L\le C S/(RH)$。这给出 (8)。取 $v=(SRH)^{1/3}$ 即得 (7)。

先固定 $D,b$，再取 $K$ 大到使 (6) 的误差除以 $M_r$ 后至多为 (5) 右端的四分之一，因为 $z\le33 b a$。换回自由侧壁，有
$$
 \liminf_{r\to\infty}M_r^{-1} F(U_H,V_H;z)
 \ge \tfrac34 D NT/R^3 .                                               \tag{9}
$$

## 降到自然场值

写 $h=h_R$。由[临界横向削弱](../lee/transverse.md)有 $M(h)\ge c h^{1/3}$，所以
$$
 T/R^3\le h\le C (T/R^3)^{3/4}\le C'\sqrt T/R^2 .
$$
最后用 $T\le C R$。这一步和选取无界纪录的反证均在 $\beta_\chi$ 进行。增大 $K$ 可保证 $H\ge h$。取
$$
 s=\operatorname{arcosh}(H/h),\qquad y=z+2s,\qquad
 y\le C_{D,K}(a+\log R),\qquad h^2 e^y\le 4 e^z H^2 .
$$
由[放大不等式 (2)](amplify.md)，
$$
 F(U_h,V_h;y)\ge c_1 F(U_H,V_H;z)
$$
其中 $c_1$ 为绝对正常数。事实上放大比较首先控制的是包含同向混合压强的量，该压强非负且在 $y\ge1$ 时至多为虚角增量的 $4\log2$ 倍。

将 $[2R,4R]$ 上的角参数取 $y$，到该区间的距离增至 $N/4$ 时线性降为零，其余为零，横向截在 $B_r$ 内。扩图并补足全格齐次场 $h$，再用[虚角开路上界](../lee/screen.md)。如[放大估计 (5)](amplify.md)的受控收敛，先在固定 $r$ 送外部自由盒至全格，再送 $r\to\infty$。对每个轴向位移，非零贡献的时间点至多 $C N$，得到
$$
 D T/R^3\le C_2 h^2\sum_x K_h(x)
       [\cosh(y\min(1,4|x_1|/N))-1] .                                \tag{10}
$$
$C_2$ 是绝对常数，特别与 $D,b,K$ 无关。

## 读出谱权

记 $u=4y/N$。由于 $a\ge1$，对充分大的 $R$ 一致有 $u\le1$。对质量 $E\ge 2u$ 的几何分量，去掉角截断，由 $p=e^{-E}$ 得
$$
 \mathbb E_E[\cosh(u j)-1]
 =\frac{2p(\cosh u-1)}{(1-pe^u)(1-pe^{-u})}
 \le C_3 u^2/E^2\le C_3 .
$$
这里只用 $1-pe^{\pm u}\ge(1-p)/2$ 及 $p/(1-p)^2\le E^{-2}$。所以快速部分在 (10) 右端至多贡献 $C_2 C_3 h^2\chi_h=C_2 C_3 T/R^3$。最初取 $D>2 C_2 C_3$ 即可吸收，与后来确定的 $b,K$ 没有循环依赖。

慢速部分保留截断。由 (10) 得到
$$
 c T/R^3\le h^2 e^y\mathcal S_h(2u)
 \le C e^{C a}(T/R^4)\,\mathcal S_h(2u).
$$
由 $2u\le C(1+\log R/a)/R$，即得 (1)。

如在有序相运用相同的有限图不等式，正场很小时完全可能有很大的低质量磁化率。(1) 是假想无界纪录的必要条件，不能反向排除有序相。尚需在临界点证明慢谱不可能承载 (2) 所要求的权重。
