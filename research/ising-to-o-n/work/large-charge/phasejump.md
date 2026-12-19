# 从中性隙分离到首态相位的跃迁

取有限连通自由横截面上的零场铁磁 XY，时间边及层内边均为正，按层重复。$K$ 是[原格点时间步传递](../lee/spectrum.md)，层内权两端各计一半。荷 $q$ 的单位首向量 $\psi_q$ 取 Fourier 系数正的版本，首值为 $\lambda_q$。设
$$
 E_q=\log(\lambda_0/\lambda_q),\quad m=E_1,\quad
 \gamma_q=E_{q+1}+E_{q-1}-2E_q.
$$
写 $\Delta_{0,+}$ 为与真空正交、荷零、角反射偶的空间内最低相对能量，空空间时取无穷大。设
$$
 \delta=\min(1,\Delta_{0,+}),\qquad \epsilon=m/\delta.
$$
下面只要求 $\epsilon$ 小，无须 $\epsilon\log |B|\to0$。

将 $P u=K(\psi_0 u)/(\lambda_0\psi_0)$ 作为平稳概率 $d\pi=\psi_0^2 d\omega$ 下的可逆 Markov 算子，$d\omega$ 为层上乘积 Haar 概率。取其平稳链 $(\omega_j)$，设
$$
 f=\psi_1/\psi_0,\quad g=f/|f|,\qquad
 \Theta_n=\arg\{g(\omega_n)\overline{g(\omega_0)}\}\in(-\pi,\pi] .
$$
各首向量由本征方程在有限环面上实解析，$\psi_0$ 严格正，$\{f=0\}$ 为零测集。$\Theta_n$ 是两层间的相位差，未对单条轨迹的中间绕圈数作假设。

## 结论

取整数 $n\ge1$，令 $u=nm$，假设 $\epsilon\le u\le1$。定义圆上的对称概率
$$
 d\nu_n(\theta)=
 \frac{1-\cos\theta}{\mathbb E(1-\cos\Theta_n)}\,d\Pr_{\Theta_n}(\theta).
$$
对所有整数 $q$ 有绝对常数一致的估计
$$
 \boxed{\begin{aligned}
 0&\le e^{-nE_q}-\mathbb E\cos(q\Theta_n)\le C q^2\epsilon,\\
 \left|\frac{\gamma_q}{2m}-\widehat\nu_n(q)\right|
   &\le C q^2(u+\epsilon/u),\qquad
   \widehat\nu_n(q)=\int\cos(q\theta)\,d\nu_n(\theta).
 \end{aligned}}                                                        \tag{1}
$$
特别地取 $n=\lceil (m\delta)^{-1/2}\rceil$，记
$\rho=(4m-E_2)/m\ge0$，则
$$
 \boxed{\quad 0\le2m-\gamma_q\le C m q^2(\rho+\sqrt\epsilon),\qquad
 0\le m q^2-E_q\le C m q^2(q^2-1)(\rho+\sqrt\epsilon).\quad}           \tag{2}
$$
因此在中性隙分离时，若只知二荷的 $E_2/(4m)\to1$，就得到一个增长的二次荷窗，允许 $\delta/m$ 慢于 $\log |B|$ 增长。[二次窗定理](quadratic.md)在更强分离时无需二荷输入。

反过来，给定 $A\ge1$，若某正整数 $J$ 满足
$$
 E_q\le A m q\qquad(1\le q\le J),
$$
则存在只依赖 $A$ 的 $0<\lambda<1<L$ 和 $0<c<1<C$，使
$$
 \boxed{\quad c\,\frac u a\le
 \Pr\{\lambda a\le|\Theta_n|\le La\}\le C\,\frac u a,
 \qquad C\max\{J^{-1},u,\epsilon/u\}\le a\le c .\quad}                 \tag{3}
$$
常数的选取可使 $La\le1$ 于整个所列区间。取上述 $n$ 即可把下端取至 $C\max\{J^{-1},\sqrt\epsilon\}$。式 (3) 约束了原传递的相位差在一整段角度上的概率。

## 从荷一相位读出其它荷

采用两个格点输入。由[整数凸性与上曲率界](quadratic.md)，$0\le\gamma_q\le2m$，故 $m|q|\le E_q\le mq^2$。由[中性反射偶谱比较 (2)](distinct.md)，各荷所有非首态的相对真空能量均至少 $\Delta_{0,+}/2$。后一式包括所有角反射奇态。

记 $\mathcal E(v)=\langle v,(1-P)v\rangle_\pi$，等于平稳一步之差模方期望的一半。由于 $|f|$ 为中性反射偶函数，且 $\|f\|_2=1$，
$$
 (1-e^{-\Delta_{0,+}})\operatorname{Var}_\pi |f|
 \le\mathcal E(|f|)\le \mathcal E(f)=1-e^{-m}.
$$
故 $\||f|-1\|_2^2=2(1-\int |f|d\pi)\le C\epsilon$。令 $v_q=|f|g^q$。当 $q\ne0$ 时，映射 $z\mapsto |z|e^{\mathrm i q\arg z}$ 在复平面上是 $|q|$-Lipschitz，原点延拓为零。事实上把距离平方写成半径差平方加两半径乘单位圆弦长平方即可。因而
$$
 \mathcal E(v_q)\le q^2(1-e^{-m}).
$$
令 $\Pi_q$ 表示在 $L^2(\pi)$ 中到 $\psi_q/\psi_0$ 的一维正交投影。$v_q$ 有荷 $q$，故
$$
 \|(1-\Pi_q)g^q\|_2^2
 \le 2\||f|-1\|_2^2+2\mathcal E(v_q)/(1-e^{-\Delta_{0,+}/2})
 \le C q^2\epsilon .
$$
$\|g^q\|_2=1$，正谱展开给出
$\mathbb E\cos(q\Theta_n)=\langle g^q,P^n g^q\rangle_\pi$ 在
$e^{-nE_q}\|\Pi_qg^q\|_2^2$ 与 $e^{-nE_q}$ 之间，证得 (1) 首行。$q=0$ 直接成立。

令 $b_q=\mathbb E\cos(q\Theta_n)$。则
$$
 \widehat\nu_n(q)=\frac{2b_q-b_{q-1}-b_{q+1}}{2(1-b_1)},\qquad
 1-b_1=u+O(u^2+\epsilon)\ge 1-e^{-u}\ge cu.
$$
对 $q\ge1$，把分子三个 $b_j$ 换成 $e^{-nE_j}$，总误差至多 $C q^2\epsilon$。在 $nE_q$ 处对 $e^{-x}$ 作两次一阶 Taylor 展开，因 $|E_{q\pm1}-E_q|\le (2q+1)m$，所得分子为
$$
 n\gamma_q e^{-nE_q}+O(q^2 u^2)=n\gamma_q+O(q^2u^2).
$$
用 $0\le\gamma_q\le2m$ 即得 (1) 次行，负荷由反射，零荷为等式。指定的 $n$ 使 $\sqrt\epsilon\le u\le2\sqrt\epsilon$。由 $1-\cos(q\theta)\le q^2(1-\cos\theta)$ 以及 $1-\gamma_1/(2m)=\rho/2$ 得 (2) 首式。再把二阶差分从 $0,1$ 起累加即得次式。

## 对整段角度的下尾和上尾

令 $b=\max\{J^{-1},u,\epsilon/u\}$。对 $1\le j\le 1/b$，由 (1) 和假设有
$$
 c j u\le 1-b_j\le C_A j u .                                          \tag{4}
$$
下界用 $1-e^{-nE_j}\ge1-e^{-ju}$，上界用 $j^2\epsilon\le j u$。因此对 $C_0 b\le s\le1$，
$$
 \Pr\{|\Theta_n|\ge s\}\le C_A u/s,\qquad
 \mathbb E[\Theta_n^2\mathbf1_{\{|\Theta_n|\le s\}}]\le C_A u s .        \tag{5}
$$
首式在 $1\le j\le K=\lceil 8/s\rceil$ 平均 (4)。因
$K^{-1}|\sum_{j=1}^K e^{\mathrm i j\theta}|\le\pi/(K|\theta|)$，在 $|\theta|\ge s$ 时平均 $1-\cos(j\theta)$ 有正常数下界。次式用 $j=\lfloor 1/s\rfloor$，在 $|\theta|\le s$ 有 $1-\cos(j\theta)\ge c\theta^2/s^2$。

给定 $a$，取 $j=\lfloor 1/a\rfloor$，则 $1-b_j\ge c_* u/a$。对于固定小 $\lambda>0$、大 $L>1$，只要求 $C_0 b\le \lambda a<a<La\le1$。由 (5)，$|\Theta_n|\le\lambda a$ 及 $|\Theta_n|\ge La$ 两部分对 $1-b_j$ 的贡献之和至多 $C_A(\lambda+L^{-1})u/a$。分别选小、大使其不超过 $c_* u/(2a)$，则中间部分的概率至少 $c_* u/(4a)$。上界再用 (5) 即得。这证明了 (3)。

## 极限和临界问题

取任何 $\epsilon\to0$ 的截面序列，选上述 $n$。先沿子列令圆上概率 $\nu_n$ 弱收敛至 $\nu$。则对每个固定整数 $q$ 同时有
$$
 \lim\frac{\gamma_q}{2m}=\widehat\nu(q)\ge0,\qquad
 e_q:=\lim\frac{E_q}{m}
 =\int\frac{1-\cos(q\theta)}{1-\cos\theta}\,d\nu(\theta).                \tag{6}
$$
在 $\theta=0$ 定义被积函数为 $q^2$。事实上对右端取二阶差分即得 $2\widehat\nu(q)$，且 $q=0,1$ 处为 $0,1$。这还给出
$$
 \lim_{q\to\infty} e_q/q^2=\nu(\{0\}),\qquad
 \lim_{q\to\infty} e_q/q=1+2\sum_{j\ge1}\widehat\nu(j).
$$
前者用有界收敛，后者用 $e_q/q=1+2\sum_{j=1}^{q-1}(1-j/q)\widehat\nu(j)$ 及单调收敛。若后一极限有限，$\nu$ 对圆上归一化 Haar 测度有连续密度
$1+2\sum_{j\ge1}\widehat\nu(j)\cos(j\theta)$，由 Fourier 级数绝对收敛及测度唯一性。该密度在零处取最大值，等于极限斜率。特别地，二次项的系数为零。

现在取题设 $\beta=\beta_\chi$ 和自由截面。按[纪录荷谱归约](../lee/spectrum.md)，刚度无界会给出 $R E_q(R)\le C q$ 直到某个 $J_R\to\infty$。若在该列上另有 $\liminf Rm>0$ 和 $\delta/m\to\infty$，则 (3) 及 (6) 的有限斜率结论适用。反之，若能在此情形证明任一极限测度在零处有原子，甚至只证明 $\limsup_{a\downarrow0}\nu([-a,a])/a=\infty$，就能排除这组谱。条件 (2) 也给出了只读二荷即可排除的情形。这里的谱比较本身不依赖临界性。尚未从 $\beta_\chi$ 的定义导出这些附加条件，且还需处理 $Rm\to0$ 或中性隙未分离的可能性。
