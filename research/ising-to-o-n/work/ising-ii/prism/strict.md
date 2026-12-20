# 一个最近邻读数的强零点传播

三维最近邻铁磁 XY，$0<\beta<\infty$，$m_*(\beta)=0$，$\pi$ 为[平移不变纯态](../../continuity/state.md)，$\eta$ 任意 Gibbs 态。对有限支撑整数电荷 $q$ 写
$$
 E_q=e^{\mathrm i q\cdot\theta},\qquad
 \Phi(q)=\pi(E_q),\qquad D(q)=\Phi(q)-\Re\eta(E_q).
$$
全零角边界极限给 $\Phi(q)\ge0$，且 $D(q)\ge0$。用 $e_{ij}=\delta_i-\delta_j$ 表示有向点对电荷，$D_{ij}=D(e_{ij})$。

**结论。** 只要一个最近邻对 $i,j$ 满足 $D_{ij}=0$，就有 $\eta=\pi$。更强地，若 $\eta\ne\pi$，则每个非零的有限支撑中性电荷都满足 $D(q)>0$。下面先证明最近邻结论。

## 比值的差分

由[双角 Gram 核](replica.md#电荷间的正定核)，对任意 $u,v$，
$$
 |\Phi(v)D(u)-\Phi(u)D(v)|^2\le D(u+v)D(u-v).                          \tag{1}
$$
特别地 $D(e)=0$ 意味着 $D(u+e)/\Phi(u+e)=D(u)/\Phi(u)$ 对所有中性 $u$ 成立。分母严格正，可在固定有限图中用整数流连结所有电荷，再由 Ginibre 增边比较传到自由极限。亦可在 (1) 中直接使用交叉相乘的形式。

对任一格点 $i$，在两态下分别对 $\sin(q\cdot\theta)$ 在 $i$ 处分部积分再相减，有
$$
 2q_iD(q)=\beta\sum_{z\sim i}
             \big[D(q-e_{iz})-D(q+e_{iz})\big].                         \tag{2}
$$
这是局部恒等式。令 $e=e_{ij}$，对 $z\sim i$ 置 $f=e_{iz}$。若 $D(e)=0$，则将比值等式代入 (2) 的 $q=e$ 情形得到
$$
 0=\sum_{z\sim i}\frac{\Phi(e-f)-\Phi(e+f)}{\Phi(f)} D(f).             \tag{3}
$$

每个系数都严格正。分子为 $2\pi(\sin(\theta_i-\theta_j)\sin(\theta_i-\theta_z))$。先在有限周期盒中把 $\theta_i$ 旋到零，给定各点余弦后，其余点正弦的符号为零场铁磁 Ising。选一条在删去 $i$ 后连结 $j,z$ 的固定有限路径。对路径上正弦绝对值全至少 $1/2$ 的情形，符号二点至少为 $\tanh(\beta/4)$ 的路径长度次幂。该情形概率有严格正的一致下界，因为固定 $\theta_i$ 后，其余各点的单点条件密度仍有统一正下界。传到 $\pi$ 得证。于是 (3) 给出所有与 $i$ 相邻边的 $D$ 均为零。对每个端点重复，即所有最近邻能量都与 $\pi$ 相同，由[有限降耦和方格恢复](../../continuity/state.md#平移不变-gibbs-态)及纯性得 $\eta=\pi$。

## 任意中性电荷

设非零中性 $q$ 满足 $D(q)=0$。由 (1) 的比值恒等式，$D(nq)=0$，且 $D(nq\pm e)/\Phi(nq\pm e)=D(e)/\Phi(e)$，$n$ 为正整数。定义
$$
 a_{ij}^{(n)}=\frac{\beta}{2n}\frac{\Phi(nq-e_{ij})}{\Phi(nq)},\qquad
 J_{ij}^{(n)}=a_{ij}^{(n)}-a_{ji}^{(n)},\qquad
 r_{ij}=D(e_{ij})/\Phi(e_{ij}) .
$$
分部积分分别用于 $\Phi$ 和 $D$，给出
$$
          \sum_{j\sim i}J_{ij}^{(n)}=q_i,\qquad
          \sum_{j\sim i}r_{ij}J_{ij}^{(n)}=0 .                         \tag{4}
$$

对任一固定有向边有限集 $F$，有
$$
 \limsup_{n\to\infty}\sum_{ij\in F}a_{ij}^{(n)}\le C_{q,\beta},         \tag{5}
$$
右端与 $F$ 无关。为见此，先用有限自由盒考虑有向整数流的指数展开，指定散度为 $nq$，每个箭头次数带 $(\beta/2)^k/k!$。在 $F$ 中箭头总数 $M_F$ 的均值除以 $n$ 即左侧有限盒对应值。对 $t>1$，去掉散度条件前可在角积分中将这些有向指数项乘 $t$，取绝对值给
$$
 \mathbb E t^{M_F}\le
       e^{(\beta/2)|F|(t-1)}/\Phi_{\rm box}(nq).
$$
固定有限连通子图可以承载散度 $q$ 的某个整数流。把其每条边重数乘 $n$，由此单项和 Ginibre 增边比较，得 $-\log\Phi_{\rm box}(nq)\le C_{q,\beta}n\log(2n)$，对所有足够大盒一致。用 Jensen，先送盒大，再取 $t=n$ 并送 $n\to\infty$ 得 (5)。

沿一条子列，$a_{ij}^{(n)}$ 逐边收敛，极限 $a$ 在全部有向边上可和。记 $J_{ij}=a_{ij}-a_{ji}$，(4) 在极限仍成立。$J_{ij}>0$ 的有向边中没有有向圈。确实，[带荷比较](../../infrared/charged.md#条件下界)的上界给
$$
 \frac{\Phi(nq-e_{ij})}{\Phi(nq)}
 \frac{\Phi(nq-e_{jk})}{\Phi(nq)}
 \le \frac{\Phi(nq-e_{ik})}{\Phi(nq)} .
$$
这里对有限自由图使用电荷 $-nq$，再传极限。故沿任一有向圈这些比的乘积至多一，若圈上各 $a_{ij}>0$ 则乘积按 $n$ 的正次幂发散，矛盾。

由于 $0\le r_{ij}\le 2$，$rJ$ 是绝对可和的反对称无散流，正支撑没有有向圈，故为零。具体地，若有正边 $i\to j$，从 $j$ 沿所有正边能达到的点集含 $j$ 且不含 $i$。因可和性可在该集上对散度求和，所得有严格正流入且无流出，矛盾。最后 $J$ 有非零散度，必有正边，故某个 $r_{ij}=0$。上一节已说明这给出 $\eta=\pi$。

因此对任一固定非零中性整数电荷 $q$，在全体 Gibbs 态上，$\pi$ 是 $\Re E_q$ 期望的**唯一最大化态**。零磁化假设用于无限体积自由态、齐向态相同及参考态的纯性。这个结论本身不保证所有 Gibbs 态都达到最大值。

## 邻边的定量比较

对有共同端点的两条最近邻边 $e,f$，有
$$
 D(f)\le C_\beta D(e)
      \left(1+\frac{\log(4/D(e))}
                       {\log(2+\log(4/D(e)))}\right) .                 \tag{6}
$$
右侧零处取连续值零。特别地任意固定 $a<1$ 且 $a>0$ 时有上界 $C_{\beta,a}D(e)^a$。

说明所用高次误差的控制。采用[带正弦的重数平方展开](../chirality.md#双角展开)，先在一份零角边界和一份任意边界的有限盒中计算。在重数指标上取 Hilbert 空间，记
$$
 \mathcal I(F)(n)=\sqrt{2w_n/(Z_+ Z_\tau)}
     \int F(\alpha)\prod_b\cos^{n_b}(\nabla_b\alpha)\,d\alpha .
$$
对任意固定整数电荷 $h$，$\|\mathcal I(\sin(h\cdot\alpha))\|^2$ 为有限盒中对应的差，逐项平方给出 $M_h(n)$。这直接按双角公式计算，不要求 $h$ 是边。若在正弦外再乘一个 $f$ 余弦，按重编号，新范数平方为
$$
 (2\beta)^{-1}\sum_n n_f M_h(n).
$$
而 $\sin(2f\pm e)=2\cos f\sin(f\pm e)\mp\sin e$ 按角读数成立。用三角不等式，再平均外角并取极限，由重数的统一指数矩可得
$$
 D(2f\pm e)\le C_\beta\left(D(e)+\int n_f\,dM_{f\pm e}\right).
$$
这里先平均未归一的重数测度，故不需要各个边界单独有同一个小量。

写 $L(x)=\log(4/x)$，$B(x)=1+L(x)/\log(2+L(x))$，$0<x\le 2$。生成函数给出
$\int t^{n_f}dM_h\le2e^{2\beta(t-1)}$，$t\ge1$。归一化后用 Jensen 得
$$
 \int n_f\,dM_h\le C_\beta D(h) B(D(h)).
$$
例如在 $L(D(h))$ 大时取 $t=L(D(h))$，否则取 $t=2$。零质量时右端取零。函数 $B(x)$ 递减，$xB(x)$ 递增。

设 $d=D(e)>0$，令 $Y=\sum_{z\sim i}D(e_{iz})$，$Z=\sum_{z\sim i}[D(e_{iz}+e)+D(e_{iz}-e)]$。由上述单调性，$D(2f\pm e)\le C_\beta(d+Z)B(d)$。在 (1) 分别取 $u=f\pm e,v=f$，得
$$
 \left| D(f\pm e)-\frac{\Phi(f\pm e)}{\Phi(f)}D(f)\right|
   \le C_\beta\sqrt{d(d+Z)B(d)}.
$$
相加得 $Z\le C_\beta(Y+\sqrt{d(d+Z)B(d)})$。用同一估计代回 (2) 的 $q=e$ 情形，利用 (3) 中严格正系数的统一下界，得
$$
 Y\le C_\beta\left(d+\sqrt{d(d+Z)B(d)}\right).
$$
两式合并并解二次不等式即得 (6)。


## 复 Fourier 模长的唯一最大化

还有下列加强。对每个非零中性整数电荷 $q$，
$$
     |\eta(E_q)|\le \Phi(q),\qquad
     |\eta(E_q)|=\Phi(q)\ \Longrightarrow\ \eta=\pi .                    \tag{7}
$$
事实上置 $\Psi(p)=\eta(E_p)$，$z_p=\nu(E_p)$，其中 $\nu$ 是[正概率双角分解](replica.md)的随机律。由
$|\mathbb E z_q^2|\le\mathbb E|z_q|^2=\Phi(q)$ 得不等式。取等时，令
$\rho=\Psi(q)/\Phi(q)$，则 $|\rho|=1$ 且 $z_q=\rho\bar z_q$ 几乎处处。将此式乘上 $z_{2p+q}$ 再平均，[电荷核](replica.md#电荷间的正定核)给
$$
 \Phi(p)\Psi(p+q)=\rho\,\Phi(p+q)\Psi(p).
$$
因此对任意中性 $p$，
$$
 \Psi(nq+p)/\Phi(nq+p)=\rho^n\Psi(p)/\Phi(p).
$$
单点分部积分 (2) 同样适用于复数 $\Psi$，直接对复指数求导即可。取电荷 $nq$，乘上 $\rho^{-n}$ 再取实部，从 $\Phi$ 的相同等式中减去。由于 $\Psi(-e)=\overline{\Psi(e)}$，再次得到 (4) 中的加权无散等式，权仍为 $D(e)/\Phi(e)$。其后的可和流论证无需改变，故必有 $\eta=\pi$。


## 观测点固定的收敛判据

设 $q$ 是任一预先固定的非零中性整数电荷。则对任意离外界距离趋于无穷的原格 Gibbs 核序列 $\lambda_l$，允许混合任意外部角，有
$$
  |\lambda_l(E_q)|\longrightarrow\Phi(q)
 \quad\Longleftrightarrow\quad
  \| (\lambda_l)_{Q_r}-\pi_{Q_r}\|_{\rm TV}\longrightarrow0
           \quad\text{对每个固定 }r .
$$
事实上每个局部弱聚点都是 Gibbs 态，故由 (7) 只能是 $\pi$。再在固定的 $Q_r$ 更新一次，边缘密度由有限外邻角上的连续有界核给出，逐点收敛及有界收敛就给总变差收敛。反向直接成立。特别地，在全体 Gibbs 态唯一性问题中，只需对**一条固定边**证明其第一 Fourier 模长在全部外界下的下极限不小于参考值。极值的严格性尚未证明这个统一下界。
