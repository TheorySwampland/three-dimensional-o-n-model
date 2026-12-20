# Q1　普通路径长度的符号与闭环补偿的精确主项

沿用[奇偶子格](alternating.md)的零场偶周期盒，$V=L^3$。按全盒均匀两个 $Y$ 标签展开，图期望为 $\mathbb E$，自旋期望为 $\langle\cdot\rangle$。$I$ 为异子格端点指标，$S=1-2I$，$R=\mathbb E S$。路径普通格边步数为 $\ell$，闭环步数为 $B_0=K-\ell$，均不含自环修正。取
$$
 M=V^{-1}\sum_i s_i,\qquad W=V^{-1}\sum_i\epsilon_i s_i,\qquad
 G_+=\langle M_Y^2\rangle,\quad G_-=\langle W_Y^2\rangle,\quad R=G_-/G_+ .
$$

## 一　结论

若 $\beta_L\to\beta$ 有序，写 $m=m_*(\beta)$，$a,b$ 为正向纯态的单点、近邻纵横差，$d=3\beta b>0$。记该纯态在动量 $\boldsymbol\pi=(\pi,\pi,\pi)$ 的纵横结构因子为 $H_\pi,K_\pi$，用归一化 Haar 测度定义谱密度。下文说明点值的含义。令
$$
      \Upsilon=H_\pi+(N-1)K_\pi,\qquad
      \eta=(K_\pi-H_\pi)/\Upsilon .
$$
有 $\Upsilon>0$，$0\le\eta\le1/(N-1)$，且
$$
 \boxed{\begin{aligned}
    VR&\longrightarrow\Upsilon/m^2,\\
    \frac{\mathbb E\ell}{V}&\longrightarrow\frac{2d}{N+2},
       &\frac{\mathbb E[S\ell]}{RV}&\longrightarrow-\eta\frac{2d}{N+2},\\
    \frac{2\operatorname{Cov}(I,\ell)}{RV}
         &\longrightarrow(1+\eta)\frac{2d}{N+2},
       &\frac{2\operatorname{Cov}(I,B_0)}{RV}
         &\longrightarrow-(1+\eta)\frac{2d}{N+2}.
 \end{aligned}}                                                       \tag{1}
$$
因此充分大偶盒中原始步数的穿越响应严格为正，闭环响应严格为负。体积阶指除以 $R$ 后的量。

## 二　交错频率与全盒方向

令 $\mu_+$ 和 $\mu_-$ 为按 $M_Y^2/G_+$ 与 $W_Y^2/G_-$ 倾斜的自旋律。两密度在任意正逆温紧区间均有一致 $L^2$ 界。低频用[荷源式 (2)](charge.md)及平面转动平均得 $\langle M_Y^4\rangle\le3G_+^2$。高频用[周期高斯支配](../continuity/endpoint.md)得 $\langle W_Y^4\rangle\le C/V^2$，而 $G_-\ge c/V$ 由给定半个子格后的条件方差得到。

对任意固定实向量 $t$ 将原律乘 $e^{t\cdot M}$ 再归一化，即每点加均匀场 $t/V$。由[全盒方向与经验态](loop.md#局部与整盒的磁化方向)，局部极限为纯态 $\nu_u$ 按 $e^{m t\cdot u}d\sigma(u)$ 归一化的混合，$\sigma$ 为单位球面概率。对此倾斜，$Y$ 分量的有限体积结构因子 $F_L(k)$ 为两点的离散 Fourier 和。它在 $\boldsymbol\pi$ 的值仍收敛，不要求两点绝对可和。

确实固定另两个频率，沿一轴用对称转移算子（场分给相邻转移各半）。插入层 Fourier 均值和它的共轭，迹的谱展开给非负权乘两特征值的幂。两种次序可由横向反射对称或同时平均相反横频取得。两特征值均非负，提出较大特征值的 $L$ 次幂，余下是 $\lambda^j+\lambda^{L-j}$，$0\le\lambda\le1$。在非零轴频 $p$ 上其 Fourier 和为
$$
      \frac{(1-\lambda^L)(1-\lambda^2)}
           {1-2\lambda\cos p+\lambda^2},
$$
$\lambda=1$ 时为零。故每轴之比在 $p$ 靠近 $\pi$ 时介于 $1$ 与 $1+C|p-\pi|^2$，零项可略。逐轴比较得
$$
      F_L(\boldsymbol\pi)\le F_L(k)
       \le (1+C|k-\boldsymbol\pi|^2) F_L(\boldsymbol\pi)
$$
在固定小邻域成立。谱测度总质量至多一，故点值一致有界。以小邻域内归一化光滑平均替换点值，误差为邻域半径的平方阶。固定邻域后由局部收敛知谱测度弱收敛，再缩小邻域即得极限。

纯态的 $Y$ 分量谱测度由轴对称分解成权为 $u_Y^2,1-u_Y^2$ 的纵横两份。取 $t=0$ 和 $t$ 沿 $Y$ 非零，两个混合权不同（按 $\cosh(m |t|u_Y)$ 重加权严格提高 $u_Y^2$ 均值）。故两份谱在 $\boldsymbol\pi$ 的光滑平均也分别趋于唯一值，即本文 $H_\pi,K_\pi$。从而
$$
 V\langle W_Y^2 e^{t\cdot M}\rangle\longrightarrow
    \int e^{m t\cdot u}[K_\pi+(H_\pi-K_\pi)u_Y^2]\,d\sigma(u).       \tag{2}
$$
取 $t=0$ 给 $VG_-\to\Upsilon/N>0$。由紧集上矩母函数唯一性，$\mu_-$ 下方向律的极限密度为方括号乘 $N/\Upsilon$。

## 三　代回路径

令 $u=M/|M|$（零集上任取），$Q_0=V^{-1}\sum_i s_i s_i^{\mathsf T}$，$Q_1=(3V)^{-1}\sum_{i\sim j}\operatorname{sym}(s_i s_j^{\mathsf T})$，每边一次，对称化取平均。由[全盒方向](loop.md#局部与整盒的磁化方向)，在原律 $L^2$ 中，
$$
    Q_0=c_0\,\mathrm{Id}+a\,uu^{\mathsf T}+o(1),\qquad
    Q_1=c_1\,\mathrm{Id}+b\,uu^{\mathsf T}+o(1).
$$
$c_0,c_1$ 是纯态对应横向均值。因为 $m>0$，方向投影在极限支撑上连续，且这些矩阵有界。故两种倾斜下的 $L^1$ 误差也趋零。

在 $\mu_+$ 下 $u_Y^2-u_Z^2$ 的均值为 $2/(N+2)$，在 $\mu_-$ 下由 (2) 与球面四阶矩知极限为 $-2\eta/(N+2)$。由[删边公式](alternating.md#二带号测试与删去一条副本)，
$$
 \frac{\mathbb E[S\ell]}{RV}
              =3\beta_L\,\mu_-(Q_{1,YY}-Q_{1,ZZ}),
 \qquad
 \frac{\mathbb E\ell}{V}
              =3\beta_L\,\mu_+(Q_{1,YY}-Q_{1,ZZ}).
$$
同理，对该文加入访问修正的 $T$，第一式右端换成两个矩阵纵横差之和乘 $3\beta_L$。所以
$$
       0\ge\frac{\mathbb E[ST]}{RV}
             =-\frac{6\beta(a+b)}{N+2}\eta+o(1).
$$
$a+b>0$ 给 $\eta\ge0$，上界由定义。于是 (1) 除闭环外均成立。未将修正项单独假设为非负。

## 四　总响应的误差

令 $s=\log\beta$，$U=\sum_{i\sim j}s_i\cdot s_j$，下标 $i$ 区分自旋与参数。由真实温度导数，
$$
    D_V:=\frac{-2\operatorname{Cov}(I,K)}R
          =\partial_s\log R
          =\beta[\mu_-(U)-\mu_+(U)] .
$$
在任意正逆温紧区间 $J$ 有
$$
  |D_V|\le C_J\sqrt{\operatorname{Var}U},\qquad
  \int_J |D_V/V|^2\frac{d\beta}{\beta}\le C_J/V,\qquad
  \sup_{\beta\in J}|D_V|/V\longrightarrow0 .                         \tag{3}
$$
第一式用两密度的 $L^2$ 界，第二式用 $\partial_\beta\langle U\rangle=\operatorname{Var}U$。最后一式用能量密度在所有收敛温度列上均方集中，这来自[球面分类](../continuity/sphere.md)的压强可微性，或全盒经验态。这里没有假设有序。代回前两节即得 (1) 最后一项。

还可在每一条具体路径上先消掉闭环的条件均值。以 $v$ 表示路径各点访问数，含标签所在的配对。写 $\mathbb E_0K$ 为普通无标签图的均值，$\mathbb E_vK$ 为按 $v$ 升维的无标签残图均值，令
$$
      A(\gamma)=\ell-(\mathbb E_0K-\mathbb E_v K).
$$
由[删环分母分解](partition.md#二删环与另一轴的全部观测)同样的逐路径计数，
$$
  A(\gamma)=\mathbb E[K\mid\gamma]-\mathbb E_0K,\qquad
  \mathbb E A=\partial_s\log G_+,\quad
  \mathbb E[SA]/R=\partial_s\log G_- .
$$
于是
$$
  \boxed{\quad
  \int_J\mathbb E A^2\,\frac{d\beta}{\beta}\le C_J V .
  \quad}                                                             \tag{4}
$$
事实上 $\operatorname{Var} A=\operatorname{Var}_{\rm tag}K-
\mathbb E[\operatorname{Var}_v K]$，而
$\int_J\operatorname{Var}_{\rm tag}K\,d\beta/\beta$ 等于有标签平均总副本数的端点差。该均值为 $\beta\mu_+(U)$，至多 $3\beta V$。均值平方用 $\partial_s\log G_+=\beta(\mu_+(U)-\langle U\rangle)$ 和 (3) 的证明即可。

若 $\alpha<\theta$ 从有序走到失序，$\int_\alpha^\theta D_V\,d\beta/\beta\to+\infty$。由 $G_-\asymp1/V$，第一项 $\mathbb E[SA]/R$ 在这个积分中只有有界的净贡献。故所需的是对 $\mathbb E A$ 的带号积分下界。仅把 (1) 中两种体积阶贡献分别算到相对 $o(1)$，甚至只用 (4) 的均方控制，均不足以给出这个下界。
