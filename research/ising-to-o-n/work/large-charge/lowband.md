# 一荷首态的四阶矩、真实窄谱带和硬端振幅

在任一有限连通自由截面取零场铁磁 XY，层间耦合同为 $\beta>0$。用[真实格点转移核](../lee/spectrum.md) $K$，层内权每端各计一半。荷 $q$ 扇区取 Fourier 系数非负的单位首向量 $\psi_q$，其首值为 $\lambda_q$。记
$$
 E_q=\log(\lambda_0/\lambda_q),\quad m=E_1,\quad r=e^{-m},\quad
 d\pi=\psi_0^2\,d\omega,\quad f=\psi_1/\psi_0,\quad
 B=\int |f|^4\,d\pi .
$$
$d\omega$ 是层上乘积 Haar 概率。$\psi_0$ 连续且严格正，$f$ 在每一固定截面有界，$\int |f|^2d\pi=1$。本页的四阶矩测量一荷首态，不能直接换成磁化场的四阶矩。所有能量均相对真空计。

## 结论

当 $r>1/3$ 时有
$$
 \boxed{\qquad 1\le B\le \frac{2(1+r)}{3r-1}=2+O(m)\quad(m\downarrow0).\qquad}   \tag{1}
$$
令
$$
 \epsilon=m+(2-B)_+,\qquad l=\log(1/\epsilon).
$$
存在绝对正常数 $c,\epsilon_0$。当 $\epsilon<\epsilon_0$ 时，对所有整数 $q$ 和非负整数 $k$，若 $d=|q|+2k\le cl$，则原传递核在荷 $q$ 扇区**有本征能量**满足
$$
 \boxed{\qquad |e/m-d|\le\epsilon^{1/16}.\qquad}                         \tag{2}
$$
$q=0$ 时可取关于 $\omega\mapsto-\omega$ 偶的本征函数。对于 $1\le |q|\le cl$，由荷凸性还有
$$
 |q|\le E_q/m\le |q|+\epsilon^{1/16}.
$$
(2) 给出了靠近指定数值的谱，允许在这些区间之间另有其它谱。

写 $\mathbf0$ 为全零角层，$t_n$ 为长 $n$ 的硬端相对角曲率，令
$$
 D_n=\log\frac{K^n(\mathbf0,\mathbf0)}
                  {\lambda_0^n\psi_0(\mathbf0)^2}.
$$
对任意固定 $A>0$，当 $\epsilon$ 足够小（阈值仅依赖 $A$）时，
$$
 \boxed{\quad |f(\mathbf0)|^2\ge c l,\qquad
  2\log(2)t_{2n}\ge D_{2n}\ge c_A l\qquad(n\in\mathbb N,\ 1\le n\le A/m).
 \quad}                                                               \tag{3}
$$
这三个结论只用有限截面的谱比较。回到题设 $\beta=\beta_\chi$、$B_R=[-4R,4R]^2$ 的自由侧壁，$T_*=\max_{1\le j\le R}\mathcal T_j$，则
$$
 \boxed{\begin{aligned}
 Rm\le A&\ \Longrightarrow\ Rm\,\mathcal T_R\ge c_A l,\\
 &T_*[1+\log(2+T_*)]^2\ge c l.
 \end{aligned}}                                                       \tag{4}
$$
此处仍取充分小的 $\epsilon$，常数允许依赖模型。特别地，原猜想成立将迫使一荷首态的四阶矩与复高斯值 $2$ 一致分离。反过来单有该分离尚不足以证明原猜想。

## 一步四次增量

将传递酉等价地写成 $L^2(\pi)$ 上的可逆 Markov 算子
$$
 P u=\frac{K(\psi_0 u)}{\lambda_0\psi_0}.
$$
设 $\omega,\omega'$ 为平稳一步，$F=f(\omega)$，$F'=f(\omega')$，$h=F'-F$。有 $\mathbb E(F'\mid\omega)=rF$，且 $P$ 保持整体角荷。记
$$
 U=|f|^2-1,\quad V=f^2,\quad s=r^2,\quad
 \mathcal D(w)=\langle w,(s-P)w\rangle_\pi,\quad
 \mathcal E(w)=\langle w,(1-P)w\rangle_\pi .
$$
$V$ 属于二荷空间，$U$ 属于与常数正交的中性偶空间。由[中性隙比较](neutral.md)及[整数荷凸性](../lee/spectrum.md)，$\Delta_{0,+}\ge\Delta_0\ge E_2\ge2m$，所以 $s-P$ 在两空间上都非负。若中性非常数空间为空，则取 $U=0$。

展开 $|F'-F|^4$ 并用可逆性，
$$
 \tfrac12\mathbb E|h|^4
 =(1-4r)B+2\langle |f|^2,P|f|^2\rangle_\pi+\langle V,PV\rangle_\pi .
$$
代入 $\|U\|^2=B-1,\ \|V\|^2=B$，得到恒等式
$$
 \boxed{\quad
 \tfrac12\mathbb E|h|^4+2\mathcal D(U)+\mathcal D(V)
 =(1-r)\big[2(1+r)-(3r-1)B\big].
 \quad}                                                               \tag{5}
$$
这证明 (1)。以下假设 $\epsilon$ 充分小。由 (5)，
$$
 \mathbb E|h|^2=2(1-r),\qquad
 \mathbb E|h|^4+\mathcal D(U)+\mathcal D(V)\le C m\epsilon,\qquad
 \mathbb E|h|^3\le C m\sqrt\epsilon .
$$
这也给出 $\Delta_{0,+},E_2\in[2m,2m+Cm\epsilon]$，因为 $\|U\|^2,\|V\|^2$ 都有正常数下界。

## 复高斯逼近

将 $F,h$ 视为实二维向量，用下标 $i,j$ 指分量。条件二阶矩的复数写法是
$$
 \begin{aligned}
 \mathbb E(h^2\mid\omega)&=(P-s)V+(1-r)^2 f^2,\\
 \mathbb E(|h|^2\mid\omega)&=(P-s)U+(1-r)^2|f|^2+1-s .
 \end{aligned}
$$
任意有界复函数 $H$ 满足
$$
 \left|\mathbb E\, H(\omega)[h_i h_j-(1-r)\delta_{ij}]\right|
 \le C\sqrt{m\epsilon}\sqrt{\mathcal E(H)}+C m^2\|H\|_\infty .            \tag{6}
$$
事实上，对 $(P-s)U,(P-s)V$ 在各自空间投影后用 $s-P$ 的 Cauchy 不等式，再用该空间上 $s-P\le1-P$。共轭二荷同理。其余项用 $\mathbb E|f|^2=1$ 及 $(1-s)/2-(1-r)=-(1-r)^2/2$。对复函数使用 $\mathcal E(H)=\mathbb E|H(\omega')-H(\omega)|^2/2$。

记 $\mathcal L g=\tfrac12\Delta g-x\cdot\nabla g$，范数 $\|g\|_{C^j}$ 计入零阶与至 $j$ 阶的全部上确界。Taylor 展开 $g(F')$，由 (6) 得到
$$
 \begin{aligned}
 &\left|\mathbb E H(\omega)
   \{g(F')-g(F)-(1-r)\mathcal Lg(F)\}\right|\\
 &\hspace{12mm}\le C m\sqrt\epsilon\,\|g\|_{C^3}
              \left(\|H\|_\infty+\sqrt{\mathcal E(H)/m}\right).
 \end{aligned}                                                        \tag{7}
$$
这里 $g$ 是光滑有界函数。二阶项用 (6) 时将 $H$ 换成 $H(\omega)\partial_{ij}g(F)$，其 $\sqrt{\mathcal E}$ 至多为 $C\|g\|_{C^3}(\sqrt{\mathcal E(H)}+\sqrt m\|H\|_\infty)$，由乘积差分和一步二阶矩得出。三阶余项直接用 $\mathbb E|h|^3$。右侧的 $g$ 范数实际上只用到二、三阶导数。

令 $Z$ 为标准复高斯，密度为 $\pi^{-1}e^{-|z|^2}$（此处 $\pi$ 指圆周率）。对 $g$ 取
$$
 G_t(x)=\mathbb E g(e^{-t}x+\sqrt{1-e^{-2t}}Z).
$$
按高斯密度分部积分可得 $\partial_t G_t=\mathcal LG_t$。在 (7) 中取 $H=1$，$g$ 换成 $G_t$，平稳性消去左侧的函数差。二、三阶导数分别至多为原界的 $e^{-2t},e^{-3t}$ 倍，故除以 $1-r$ 并在 $[0,\infty)$ 积分得
$$
 \left|\mathbb E g(F)-\mathbb E g(Z)\right|\le C\sqrt\epsilon\,\|g\|_{C^3}. \tag{8}
$$
有限截面上 $f$ 有界，微分及极限合法。特别以光滑函数从上控制 $\mathbf1_{\{|F|\ge b\}}$，令其在半径 $b/2$ 内为零，则
$$
 \pi\{|f|\ge b\}\le e^{-b^2/4}+C\sqrt\epsilon\qquad (b\ge1).            \tag{9}
$$

## 在原步长上定位本征值

取非负整数 $i,j$，$i-j=q$，$\min(i,j)=k$，$d=i+j$。令
$$
 H_{ij}(z)=\sqrt{i!j!}\,[u^iv^j]\,\exp(uz+v\bar z-uv).
$$
这是荷 $q$ 的多项式，$\mathcal L H_{ij}=-d H_{ij}$ 且 $\mathbb E|H_{ij}(Z)|^2=1$。前者直接对生成函数微分，后者对两个生成函数相乘积分，用 $\mathbb E e^{u Z+v\bar Z}=e^{uv}$ 比较系数。$i=j$ 时为 $|z|^2$ 的实多项式。$d=0$ 已由真空给出，以下设 $1\le d\le c l$。

令 $\chi$ 为平滑径向函数，单位圆盘内为一，半径二以外为零，$0\le\chi\le1$。取
$$
 g(z)=\chi(z/\sqrt l)H_{ij}(z),\qquad W=g(f),\qquad K_g=\max(1,\|g\|_{C^3}).
$$
可取充分小的绝对常数 $c$，使 $l$ 充分大时同时有
$$
 K_g\le\epsilon^{-1/64},\quad
 \|(\mathcal L+d)g\|_\infty\le\epsilon^{-1/64},\quad
 \tfrac12\le\|W\|_{L^2(\pi)}^2\le2.                                    \tag{10}
$$
具体地，在 $|u|=|v|=\sqrt d$ 用 Cauchy 公式，$\sqrt{i!j!}\le d^{d/2}$，故 $H_{ij}$ 及其至三阶导数的绝对值至多为 $C(1+d)^2\exp(2\sqrt d |z|+d)$。于 $|z|\le2\sqrt l$ 内取 $c$ 小到 $4\sqrt c+c<1/128$，可吸收所有固定多项式因子。$\mathcal L+d$ 作用后只有截断圆环有余项。另一方面在 $|z|\ge\sqrt l$ 时 $4\sqrt d |z|+2d\le |z|^2/2$，截断在高斯二阶矩中损失 $o(1)$。再对 $|g|^2$ 应用 (8)，误差至多 $C\sqrt\epsilon K_g^2=o(1)$。这就给出 (10)。

写 $C_a=\langle W,P^a W\rangle_\pi$，整数 $a\ge0$。在 (7) 取 $H=\overline{P^a W}$，有 $\|H\|_\infty\le K_g$ 及 $\mathcal E(H)\le\mathcal E(W)\le C m K_g^2$，前者用 Markov 性，后者用谱分解和 Lipschitz 界。由 (9)，余项 $(\mathcal L+d)g$ 的支撑在 $F$ 的分布下质量至多 $C\epsilon^{1/4}$。由 (7)、(10) 并用 $|1-d(1-r)-e^{-md}|\le C m^2(1+d)^2$，得到对全部 $a$ 一致的
$$
 |C_{a+1}-e^{-md}C_a|\le C m\epsilon^{1/5}.
$$
令 $N=\lceil1/(m(1+d))\rceil$，迭代至 $N,2N$ 得到
$$
 \|(P^N-e^{-Nmd})W\|_2^2
   =C_{2N}-2e^{-Nmd}C_N+e^{-2Nmd}C_0\le C\epsilon^{1/5}.
$$
若 $|e/m-d|\ge\epsilon^{1/16}$，因 $Nmd\le2$，有
$$
 |e^{-Ne}-e^{-Nmd}|\ge c'\epsilon^{1/16}/(1+d).
$$
故 $W$ 在此范围的谱质量至多为 $C(1+d)^2\epsilon^{1/5-1/8}=o(1)$。$P$ 紧，(10) 保证所余带内有本征值。由于 $\psi_1$ 的 Fourier 系数实，$f(-\omega)=\overline{f(\omega)}$，所以 $q=0$ 时试探函数为反射偶函数。这证明 (2)，全程没有把 $P$ 的非整数次幂当作 Markov 核。

## 硬端的代价

由[任意角边界比较 (2)](../continuity/order.md)，
$$
 \sup_\omega |f(\omega)|= f(\mathbf0)=:b_* .
$$
为说明这一用法，取截面内一点 $x$，考虑 $\frac{K^a z_x}{K^a 1}$ 的逐点值。它是固定初层、末层自由且末层内边计半的柱中 $z_x$ 的条件均值，故模在全零初层最大。乘 $e^{am}$ 再送 $a\to\infty$，由两扇区首投影趋于 $f$ 乘同一个正常数。常数正因为 $\psi_1$ 有严格正的 Fourier 系数，逐点评价可先留出一步连续核。对半权边同样可作任意角比较。

现取 $g(z)=\chi(8z/\sqrt l)$ 在 (8) 中。若 $b_*\le\sqrt l/8$，平稳期望为一，高斯期望却至多 $1-e^{-l/16}$，与误差 $O(\sqrt\epsilon)$ 矛盾。故 $b_*^2\ge l/64$。

从 $\mathbf0$ 出发运行 $P$ 共 $n$ 步。因 $P^n f(\mathbf0)=e^{-nm}b_*$，若 $n m\le A$，终点位于 $S=\{|f|\ge e^{-A}b_*/2\}$ 的概率至少为 $e^{-A}/2$。而 (9) 给 $\pi(S)\le C e^{-c_A l}$。该终点律相对 $\pi$ 的密度为
$$
 p_n(\mathbf0,\omega)=\frac{K^n(\mathbf0,\omega)}
                        {\lambda_0^n\psi_0(\mathbf0)\psi_0(\omega)},\qquad
 \int |p_n(\mathbf0,\omega)|^2\,d\pi(\omega)=e^{D_{2n}} .
$$
对 $S$ 用 Cauchy 即得 $D_{2n}\ge c_A l$。由[端角与谱矩 (4)](../lee/spectrum.md)，$D_{2n}\le2\log(2)t_{2n}$，证得 (3)。

## 临界尺度

现在取 $\beta_\chi$。若 $Rm\le A$，令 $n=(R+1)\lceil1/((R+1)m)\rceil$，则 $nm\le1+2A$。由[固定中间面](slab.md)可得 $t_{2n}\le(R+1)\mathcal T_R/n$，与 (3) 合并即证 (4) 第一行。

若 $Rm>1$，取 $n=\lfloor1/m\rfloor\le R$，由 $\epsilon$ 小知 $n$ 充分大。按[平板与有限柱的比较](force.md)，
$$
 c l\le t_{2n}(B_R)\le (8R+1)^2 s_{2n}
       \le C (Rm)^2 T_* .
$$
这里 $s_j$ 为固定端长度 $j$ 的平板极限曲率密度。再用[主文 (2)](proof.md) 在 $q=1$、长度 $2R+2,R+1$ 处的估计，
$$
 Rm\le C\left(1+\log\frac{t_{R+1}}{\mathcal T_R}\right)
   \le C'[1+\log(2+T_*)].
$$
末步用[短柱分片](../lee/spectrum.md)及[临界全尺度下界](../lee/series.md)。这一步具体使用了 $\beta_\chi$。若 $Rm\le1$，第一行直接给出 (4) 第二行。

最后，临界点上 $m\to0$ 可由[一荷轴质量](../lee/potential.md)及[临界化学势下界](../lee/series.md)推出，故 (4) 排除了在刚度有界假设下任何 $B\to2$ 子列。到目前为止尚无逆命题把假想无界纪录强制导向 $B\to2$，且本页不能从 $\beta_\chi$ 的定义独立推出 $B$ 与二之间的正间隙。
