# 只在稀少的轴向层带保留低场

在[路径集中估计](cluster.md)的三维最近邻临界 XY 中，固定 $B>1$，$0<h\le1/B$，沿用
$$
 M=M(h),\qquad \chi=M/h,\qquad m=m_T(h),\qquad
 \xi=\xi(h),\qquad w=1/(m\xi),\qquad J=\lceil1/m\rceil .
$$
给定实数 $t\ge J$，将 $\mathbb Z$ 分成不交整数段 $[kJ,(k+1)J)$，取与 $[-3t,3t]$ 相交的段组成集合 $\mathcal I_t$。对任意 $S\subset\mathcal I_t$，在第一坐标落在 $S$ 的各段内时场为 $h$，其余格点场为 $Bh$，方向都沿第一自旋分量。记这组确定性场为 $a_S$，并令
$$
 F_t(S)=\sum_{x_1\ge t}\langle\sin\theta_0\sin\theta_x\rangle_{a_S} .
$$
这是原铁磁边在全格的自由极限，没有开路条件化。尤其 $S=\varnothing$ 时用较强的齐次场。各个 $S$ 的场始终严格为正。

## 结论

定义
$$
 d=\min\left\{1,\inf_{0<u\le1}\left[
 \frac{M(uh)}{M(h)}+\frac{\xi^2}{uJ^2}\right]\right\},
 \qquad b=\log(1/d).
$$
存在模型常数 $b_0,C_0$，只要 $m\le1$、$b\ge b_0$，则
$$
 \boxed{\quad
 m\ \le\ \liminf_{t\to\infty} -\frac1t\log\max_{|S|\le C_0mt/b}F_t(S)
 \ \le\ \limsup_{t\to\infty} -\frac1t\log\max_{|S|\le C_0mt/b}F_t(S)
 \ \le\ m\left[1+C_B\chi M^2\sqrt d+C_0\frac{\log b}{b}\right].
 \quad}                                                               \tag{1}
$$
最大值每次只取 $S\subset\mathcal I_t$。左边由横向核随场下降成立。若另有两个未证条件
$$
 \sup_{h\downarrow0}hM\xi^3<\infty,\qquad
 G(x)\le C(1+|x|)^{-3/2},                                            \tag{2}
$$
且目标刚度无界，那么对某列 $h\downarrow0$ 有 $w\to\infty$ 和
$$
 \boxed{\quad
 m_T(Bh)\ge 2m,\qquad
 \limsup_{t\to\infty} -\frac1t\log\max_{|S|\le Cmt/\log w} F_t(S)
 \le m\left(1+C'\frac{\log\log w}{\log w}\right)
 \quad}                                                               \tag{3}
$$
其中 $B$ 是充分大的固定常数。即使将所有其余位置的场增到 $Bh$，仍有一组低场层带实现接近弱场的尾指数，占比为 $O(1/\log w)$。这里没有声称任意稀少层带都可实现 (3)。若能证明上述稀少削弱仅使强场指数损失小于固定的一半且有一致余量，就能在 (2) 下消去[长度比较](length.md)的尺寸对数。

## 远处增场对一条普通边的影响

有限铁磁图上令 $a,v\ge0$ 为两组纵场，$m(a)$ 为磁化，$H_{xy}(a)=\langle\cos(\theta_x+\theta_y)\rangle_a$。有
$$
 \begin{aligned}
 0&\le\langle s_x\cdot s_y\rangle_{a+v}-
       \langle s_x\cdot s_y\rangle_a\le H_{xy}(a+v)-H_{xy}(a)\\
 &\le m_y(a+v)(K_{a+v}v)_x + m_x(a+v)(K_{a+v}v)_y .
 \end{aligned}                                                       \tag{4}
$$
第一行是 Ginibre、$G_a=H_a+2K_a$ 与横向核随场下降。第二行用[实场单腿抽取](fieldpair.md)保留终点标签。对 $e^{\mathrm i\theta_x},e^{\mathrm i\theta_y}$ 的两条同号标记腿，彼此收缩为零，两条链必须各到一条场腿。若两条场腿都在旧场 $a$ 中，删去两条链后余图的配分比 $Z_p(a+v)/Z_{\mathbf1}(a+v)$ 至多为 $Z_p(a)/Z_{\mathbf1}(a)$。确实，沿 $a+sv$ 增场时，对数导数为 $\sum_j v_j(p_j m_{p,j}-m_{\mathbf1,j})\le0$。两链同时取标记时，只需将各点使用的配对数相加，按同一 Beta 积分留下余图，每条已取的场腿贡献自身标签场。故这部分至多 $H_{xy}(a)$。其余项按是哪一条腿接到 $v$ 取并集上界。若 $x$ 腿接到 $v$，只删此链，余下 $y$ 腿的响应至多 $m_y(a+v)$，所删链的权和是 $(K_{a+v}v)_x$。交换 $x,y$ 即得 (4)。

## 随记录确定层带

令 $p$ 为任意削弱图，$a'$ 在 $h$ 与 $Bh$ 之间，记
$$
 P(p)=\log Z_p(a')-\log Z_p(h).
$$
沿用[路径集中 (2)](cluster.md)的 $z_n,p^n,\ell_n,r_n,E_t$。对任一步从 $p^n$ 降到 $p^{n+1}$，若 $\ell_n<\sqrt d$，该步 $P$ 的损失至多 $C_B M^2\sqrt d\,r_n$，即该文 (4) 前的估计，上场由 $Bh$ 放大。若 $a'$ 在 $z_n+Q_{6J}$ 内恰为 $h$，该步的损失至多
$$
                         C_B M^2 d\,r_n .                             \tag{5}
$$
事实上本点没有增场，$\partial_{p_{z_n}}P$ 只有入射普通边的点积差。用 (4)，$a=hp$，$v=(a'-h)p$，$p$ 可取这一步的任一插值点。每个端点的 $m(a+v)$ 至多为 $BM$。另一因子去掉 $a$ 后用 Ward 得 $K_{a+v}v\le m(v)$，因 $v$ 在该端点加 $Q_{5J}$ 内为零，故由[远端实场估计 (5)](cluster.md)及 $m(Bv)\le Bm(v)$ 的场次线性，至多为 $C_B M d$。这就证明了 (5)，并未把有场核对普通边的变化当作逐项单调。

在场 $h$ 下按 $E_t=\{Z_1\ge t\}$ 条件化。取 $s=J$、$\varepsilon=\sqrt d$，由[路径集中 (2)–(3)](cluster.md)，以趋一的条件概率，有至多 $C\chi mt$ 次访问，所有高磁化位置可被至多 $1+Cmt/b$ 个半径 $12J$ 的盒覆盖。这些中心的第一坐标也可以限制在 $[-2t,2t]$。事实上若首次遇到高磁化位置越出此范围，条件概率至少 $1-C\sqrt d\ge1/2$ 终点满足 $|Z_1|>2t-5J$，这是同一远端磁化估计。该终点事件的无条件概率指数率为 $2m$，故在 $E_t$ 中排除这些样本只损失趋零比例。

将覆盖盒半径扩大到 $18J$，取其轴向投影所碰到的全部段。对充分大 $t$，所得 $S$ 在 $\mathcal I_t$ 中，且 $|S|\le Cmt/b$。以 $a'=a_S$，高磁化时刻均满足 (5)，其余用低磁化界，故在全部这些样本上有
$$
 P(\mathbf1)-P(p^{\rm end})
      \le C_B\chi M^2\sqrt d\, mt .                                    \tag{6}
$$

## 固定一组层带

$|\mathcal I_t|\le C mt$ 对充分大 $t$ 成立。取固定充分大的常数 $C_0$，必要时相应增大 $b_0$，允许的覆盖方案数由二项式界至多为
$$
             \exp\{C_0 mt(\log b)/b\}.
$$
这里可只计实际构造所需的 $|S|\le Cmt/b$，再在 (1) 的最大值中放宽到 $C_0mt/b$。固定 $h,t$，使有限自由盒足够大，上述好记录条件概率至少一半。因此其中某一组确定的 $S$ 取得至少方案数倒数的一半。

在横向核的开路展开中，固定整条记录，将 $h$ 改成该 $a_S$ 时，权比恰为 $\exp\{P(p^{\rm end})-P(\mathbf1)\}$。这里读取的是核的尾和，未另乘终点场。在齐次 $h$ 下其归一化路径律正是按 $E_t$ 条件化的吸收过程。保留刚固定的一组好记录并用 (6)，得所需尾和下界。有限体积选择的 $S$ 可以随盒改变，因为在固定 $t$ 时最大值中的候选只有有限个。每个候选的核逐点收敛，且由齐次 $h$ 核与[固定场的一致指数尾](absorption.md)支配，故最大值也收敛。先送盒穷竭，后送 $t\to\infty$，得到 (1)。

在 (2) 下，$\chi M^2\asymp1$、$d\le C w^{-1/2}$。用[路径集中末节](cluster.md)同一组长度比纪录场及 $B$，即得 (3)。临界性用于最后一步的磁化尺度和题设刚度纪录的归约。(1) 与 (4) 的机制仍适用于一般正逆温度，尚未控制强弱场交替后真实横向核的反向指数估计。
