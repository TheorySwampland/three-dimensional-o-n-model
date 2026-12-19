# 贯穿路径的线性最大估计和同档访问集中

三维最近邻 XY 取 $\beta_\chi$。令 $T=\mathcal T_R$ 为纪录，原柱长度 $2R+2$，横截面 $[-4R,4R]^2$，侧面自由，两端各全固定。沿用[后缀响应](enhancement.md)的有限环带和场。具体地，置 $Q_j=[-j,j]^3\cap\mathbb Z^3$，$r=\lfloor R/16\rfloor$，
$$
 D=Q_{4r}\setminus Q_r,\quad
 D_*=\{3r/2\le |z|_\infty\le 5r/2\},\quad
 I=\{7r/4\le |z|_\infty\le 9r/4\}.
$$
在 $D$ 上用内外固定端场 $u,v$，每条出界边贡献 $\beta_\chi$，再加 $w=h\mathbf1_{D_*}$。取 $0<h\le1$ 且 $R\rho(h)\le c_0 T$，$c_0>0$ 充分小。$M,\chi=M/h,\xi,\rho=hM\xi^2,Q=hM\xi^3$ 是[全格自由极限的正场量](frequency.md)，$G$ 是全格自由零场点积。

用[横向开路](deletion.md)的 $u$ 至 $v$ 归一化路径律，场为 $u+v+w$。记第 $n$ 次到达 $z_n$ 后抽取标记之前的参数为 $p^n$，普通边带因子 $p_x^np_y^n$，场带因子 $p_x^n$。包括停止位置在内，只计真实到达时刻。写
$$
 K_n(x,y)=\langle\sin\theta_x\sin\theta_y\rangle_{p^n},\qquad
 U_n(f)=(K_np^nf)_{z_n},\quad U_n=U_n(v),\quad
 m_n=\langle\cos\theta_{z_n}\rangle_{p^n},\quad H=\frac{T}{h R^3}.
$$
乘 $p^n$ 表示逐点相乘。以下常数与纪录半径和路径长度无关。

## 不要求二阶矩体积有界的线性估计

任给 $0<\epsilon<1$。以至少 $1-\epsilon$ 的概率，同时对所有支撑于 $z_n\in I$ 的非负权 $d_n$ 有
$$
 \boxed{\quad
 \sum_n d_n m_n\le C_\epsilon
 \left(H\sum_n d_n+
 \sqrt{\sum_{n\le k}d_n d_k K_n(z_n,z_k)}\right).
 \quad}                                                               \tag{1}
$$
可在看到整条路后再选权，包括重访。可将根号内的核换成 $G(z_n-z_k)/2$。例如在每个径向层选一个 $m_n$ 最大的时刻，空层取零，由轴向压缩得到
$$
 \sum_{l:\,\{z:|z|_\infty=l\}\subset I}
 \max_{n:\,|z_n|_\infty=l}m_n
 \le C_\epsilon\left(RH+\sqrt{R\big(1+\sum_{j=1}^R G(je_1)\big)}\right).
$$

**证明。** 记 $K=K_0$，$F=u^{\mathsf T}K v$。由[硬端及软场比较](enhancement.md)和两端分别作[缩盒比较 (2)](budget.md)，
$$
 F\ge cT,\qquad (u+v)^{\mathsf T}K w\le CT,\qquad
 \sup_{z\in I} (K(u+v))_z\le CH .
$$
从到达状态开始按[开路递推](deletion.md)展开。给定历史，下一步的条件概率是公共传递权乘下一步的 $U_{n+1}$ 再除以 $U_n$。故 $U_n(w)/U_n$ 在停止后延为零给出非负上鞅，取条件期望只去掉了当场以 $w$ 停止的项。初始期望为 $u^{\mathsf T}K w/F\le C$。由最大不等式以及 Ward 恒等式，高概率下在所有步上同时有
$$
 m_n=U_n(u)+U_n(v)+U_n(w)\le C_\epsilon(U_n(u)+U_n(v)).
$$
分别以 $u,v$ 对其余标签读取整条删减历史的角曲率损失 $D_u,D_v$，包括最后一次标记。[整段历史 (4)–(5)](../lee/suffix.md)给出 $\mathbb E(D_u+D_v)\le C$，故同时可要求 $D_u+D_v\le C_\epsilon$。两次失效概率之和可取不超过 $\epsilon$。

置 $B_n=\sum_{k\ge n}d_k K_n(z_n,z_k)$。在该事件上，对 $f=u,v$ 和任意 $t>0$，[整段历史 (2)](../lee/suffix.md)给出
$$
 \sum_n d_n\frac{(U_n(f)-tB_n)_+^2}{m_n+tB_n}
 \le C_\epsilon/t+CH\sum_n d_n .
$$
若 $m_n>C'_\epsilon t B_n$，则两项中至少一项的分式下界为 $c_\epsilon m_n$。其余项直接付 $C'_\epsilon t B_n$。相加后优化 $t$ 即得 (1)。

## 改换终点时去掉最后的削弱因子

令 $\mathcal F_n$ 为第 $n$ 步抽标记之前的信息。在任一存活时刻和任一点 $y$，
$$
 \boxed{\quad
 \mathbb E\left[\left.\sum_{k\ge n}\frac{\mathbf1_{\{z_k=y\}}}{U_k}
      \right|\mathcal F_n\right]\le C\frac{K_n(z_n,y)}{U_n},
 \qquad
 \mathbb E\sum_{n:z_n\in I}\frac1{U_n}\le \frac Ch.
 \quad}                                                               \tag{2}
$$
第二式是对未指定起点的版本，直接将下面的前段估计从初图对 $u$ 加权求和，再用 $u^{\mathsf T}K w/F\le C$ 得到。

为证第一式，从当前状态 $(p,x)$ 展开所有到达 $y$ 的前段，只保留传递权，不加后缀。首次到达的总权至多 $C K_p(x,y)$。确实，该次到达时 $p_y$ 尚未改变，展开 $p_y K_p(x,y)$ 时立即停止的权至少是 $c p_y$。因每点耦合和场有固定上界，局部配分比一致离零。所有实际参数几乎处处严格正。

剩下只须从任意 $(p,y)$ 出发，证明全部回到 $y$ 的前段总权至多 $C$，包括零步。按已从 $y$ 出发 $j$ 次分类。把终点的即时停止权除以初始 $p_y$ 乘回去，所得正是 $K_p(y,y)$ 的相应部分 $L_j$。此权至少为 $c\prod_{a=1}^j\sqrt{s_a}$，其中 $s_a$ 是历次从 $y$ 出发时的标记。对固定顶点序列和其余标记，前段中涉及 $s_a$ 的显式幂次为 $j-a+1/2$，来自此次返回和随后的 $j-a$ 次往返。配分比连乘约消，末图中只改变 $y$ 的参数会使它至多相差固定倍数。因此去掉停止权所得第 $j$ 类总权至多为
$$
 C L_j\prod_{b=0}^{j-1}\frac{b+2}{b+3/2}\le C(4/3)^j L_j .
$$
将 $y$ 的所有入射边耦合加倍，完整路的显式边因子乘 $2^{2j}$，配分比改变仍在固定倍数内。新图的横向核对角元至多一，故 $\sum_j 4^j L_j\le C$。这就证明了前段总权上界。乘回真实后缀 $U_k$ 再除以 $U_k$ 恰好抵消，条件归一化为 $U_n$，从而得到 (2)。

## 二阶矩体积有界时的二择一

现在假定 $Q$ 在零附近有界。由[单步谱降幅 (1)](exponent.md)，有 $1/2<\alpha<1$ 使
$$
 G(x)\le C(1+|x|_\infty)^{\alpha-2}.
$$
取固定的充分小常数 $a>0$，置 $b=R/(aT)$，令 $hM(h)=b^{-3}$。对每个二进数 $A=2^j$，$j\in\mathbb Z$，记
$$
 J_A=\{n:z_n\in I,\ A\le U_n<2A\},\quad N_A=|J_A|,\quad S_A=\frac{A}{hR}.
$$
只在 $S_A\ge1$ 的档内，考察从尺度 $S_A^{1/\alpha}$ 开始的球内访问数。定义
$$
 \mathcal C=1\vee\sup_{\substack{S_A\ge1,\ x\in D,\ d=2^k\\
                                  S_A^{1/\alpha}\le d\le 2R}}
 \frac{\#\{n\in J_A:z_n\in x+Q_d\}}{S_A d}.
$$
空上确界取零。令 $e=(1-\alpha)^2/(2\alpha-1)>0$。对任意 $0<\epsilon<1$，以至少 $1-\epsilon$ 的概率有
$$
 \boxed{\qquad T^{3+\alpha+e}
      \le C_\epsilon (\log(2R))^{C_\alpha}
             R^\alpha\mathcal C^{2\alpha-1}.\qquad}                       \tag{3}
$$
常数另可依赖 $Q$ 的界及所用点态界。若沿一列纪录半径有不趋零的概率下界使 $\mathcal C\le R^{o(1)}$，该列就有 $T\le R^{\alpha/(3+\alpha+e)+o(1)}$。反之，在 $T\ge R^{\alpha/(3+\alpha)-o(1)}$ 的纪录上，任给 $\delta>0$，
$$
 \Pr\left(\mathcal C\ge R^{\alpha e/((3+\alpha)(2\alpha-1))-\delta}\right)\longrightarrow1 .
$$
所以要接近[单频率 (4)](frequency.md)给出的幂，贯穿路须在某个档和球上有多项式的访问集中。这里未排除这种集中。

### 正场选择与球内计数

写 $Y=\chi/b$，$P=1/(h^2R^3)$，$\theta=2-1/\alpha\in(0,1)$。由[单频率 (4)](frequency.md)，$b$ 至少按 $R$ 的某一正幂增长，故先固定 $a$，再沿纪录让 $R$ 趋大时 $h\to0$。因 $\xi\le C b$，有 $R\rho\le CaT$。取 $a$ 使该值低于[单频率二择一](frequency.md)中第一项所需的阈值，也符合上面的环带比较。于是 $h^2 R^4\le C T$。代入 $h^2=b^{-3}/\chi$ 得到
$$
 cT^3\le Y\le C b^\alpha,\quad P\asymp bY/T^3,\quad
 \frac H{hR}\asymp Y/T^3.                                               \tag{4}
$$
上界用 $\chi\le X_{\lceil4\xi\rceil}$ 和点态估计，$X_j=\sum_{x\in Q_j}G(x)$。下文只须考虑足够大的 $T$，阈值可依赖 $\epsilon$。由[后缀响应的两尺度代入](enhancement.md)，$W=\langle\cos\theta_0\rangle^+_{Q_{\lfloor r/32\rfloor}}\le CM$。去掉其余场再用零角固定边界和 Ginibre 比较，$U_n\le W$ 于 $I$。故非空档满足 $S_A\le CY/T$。

以下有限次高概率事件交集的总失效概率可取小于 $\epsilon$。由 (2)，可要求 $\sum_{z_n\in I}1/U_n\le C_\epsilon/h$，从而同时有
$$
 N_A/R\le C_\epsilon S_A .
$$
又因 $h\ge b^{-3}$，只有 $O_\epsilon(\log(2R))$ 个预先指定的档需要计入，$A$ 在 $c_\epsilon b^{-3}$ 与 $1$ 之间。给定 $n\in J_A$ 与 $z_n\in x+Q_d$，由 (2) 得此后同档同球的条件期望次数至多为
$$
 C\frac A{U_n}\sum_{y\in x+Q_d}G(z_n-y)\le C d^{1+\alpha}.
$$
在首次满足条件及以后每隔 $\lceil 2C d^{1+\alpha}\rceil$ 次满足条件的时刻重用 Markov 不等式，得到指数尾。对全部档、$x\in D$ 及二进 $1\le d\le2R$ 取并集，故可同时要求
$$
 \#\{n\in J_A:z_n\in x+Q_d\}\le C_\epsilon \log(2R)\, d^{1+\alpha}.        \tag{5}
$$
在 $S=S_A\ge1$ 的档内，对 $d<S^{1/\alpha}$ 有 $d^{1+\alpha}\le Sd$，其余尺度用 $\mathcal C$。由 (5) 和二进壳求和，
$$
 \sup_{x\in D}\sum_{n\in J_A}G(z_n-x)
 \le C_\epsilon\log(2R)\sum_{d\ge1\text{ 二进}}
 d^{\alpha-2}\min\{d^{1+\alpha},\mathcal C S d\}
 \le C_\epsilon\log(2R)(\mathcal C S)^\theta .
$$
最后在 $(\mathcal C S)^{1/\alpha}$ 处分开两个几何级数。用 (1) 取 $d_n=\mathbf1_{J_A}(n)$，若 $A>C'_\epsilon H$，则第一项可吸收，平方并消去 $N_A$ 得
$$
 \frac{N_A}{R}\le C_\epsilon\log(2R)\,\mathcal C^\theta P S^{-1/\alpha}
 \quad(S\ge1,\ A>C'_\epsilon H).                                         \tag{6}
$$

### 径向首达与代入

独立均匀选 $15r/8\le l\le17r/8$ 的一个整数。记 $F_l=\{x:|x|_\infty=l\}$，$\tau$ 为首次到达时刻，$i=z_\tau$。按[改换终点前的鞅估计](enhancement.md)，以高联合概率同时有
$$
 H_n^{(l)}=U_n(\mathbf1_{F_l})\le C_\epsilon U_n/(hR)\qquad(n\le\tau).
$$
对给定路径，每个档和二进 $1\le d\le 2R$，$||z_n|_\infty-l|\le d$ 的同档次数对 $l$ 平均至多 $C dN_A/R$。由 Markov 及并集估计，可要求同时至多 $C_\epsilon \log^2(2R)\, dN_A/R$。

按[正场层 (7)–(8)](layer.md)，在该证明中保留 $G(i-z_n)$，不把它放大成轴向值。局部盒半径取 $\lfloor r/8\rfloor$，计入的时刻全在 $I$。取 $s=\lfloor c b\rfloor$，固定 $c>0$ 充分小。由[后缀响应末节](enhancement.md)，中央平面点积和 $Y_s\ge c' s\chi/b^2$，可吸收 $C s^2(W+M)^2$，余下至少为 $c''Y$。故
$$
 Y\le C H_\tau^{(l)}+
 C\sum_{n<\tau:\,|z_n-i|_\infty\le\lfloor r/8\rfloor}G(i-z_n)H_n^{(l)} .
$$
首项至多 $C_\epsilon Y/T$，可吸收。按档及以 $i$ 为中心的二进壳求和，每球同时使用 (5) 与刚才的径向次数界，得到
$$
 Y\le C_\epsilon \log^2(2R)
 \sum_A S_A\sum_{d\ge1\text{ 二进}}d^{\alpha-2}
       \min\{d^{1+\alpha},d N_A/R\}
 \le C_\epsilon\log^2(2R)\sum_A S_A(N_A/R)^\theta .                     \tag{7}
$$
最后一步对 $N_A/R<1$ 也成立，此时只用第二项即可。

若 $S_A<1$ 或 $A\le C'_\epsilon H$，由 (4) 有 $S_A\le C_\epsilon Y/T^3$。这些档的和至多 $C_\epsilon(Y/T^3)^{1+\theta}$。若它们已提供 (7) 右侧所需的一半，由 $Y\le C b^\alpha$ 得
$$
 T^{3+3/\theta}\le C_\epsilon(\log(2R))^{C_\alpha} b^\alpha ,
$$
这蕴含 (3)。否则在余下各档中用 (6)，写 $\gamma=1-\theta/\alpha=(1-\alpha)^2/\alpha^2>0$。由 $S_A\le CY/T$ 得
$$
 Y\le C_\epsilon(\log(2R))^{C_\alpha}\mathcal C^{\theta^2}
          (bY/T^3)^\theta(Y/T)^\gamma.
$$
因 $1-\theta-\gamma=\theta(1/\alpha-1)>0$，用 (4) 的**下界**得到
$$
 T^{3-2\gamma}\le C_\epsilon(\log(2R))^{C_\alpha}
                       \mathcal C^{\theta^2}b^\theta .
$$
取 $\alpha/\theta$ 次幂并代入 $b=R/(aT)$，即为 (3)。最终结论与 $l$ 无关，故联合概率下界也适用于路径边缘律。所有球内计数均在原有限环带完成，没有先取无限路径极限。
