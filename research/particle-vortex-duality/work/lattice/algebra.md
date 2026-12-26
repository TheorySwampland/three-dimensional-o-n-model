# 短距磁通的实时间 Weyl 关系与局部代数

**研究推导，待复核。** 固定普通 GG 配平点的[点词空间](point.md)，包括所有整数扇区。用[实时间构造](real.md)的一组 $1<\beta<2$、$1/2<\alpha<1/\beta$。对任一开集 $O\subset\mathbb R^{1+2}$ 记
$$
    \mathfrak A(O)=\{e^{i\overline{A(F)}}:
           A=j^\mu,\mathcal T,\ F\text{ 实，支于 } O\}'' .
$$
测试紧支，时间上取上述 Gevrey 阶，空间光滑。允许在指数中放实线性组合，以下证明只用法向磁通 $j^0$ 所生成的子代数。该代数也可在只取光滑实空间测试与实时间核的张量积时使用。

## 结论

对每个非空开集 $O$，$\mathfrak A(O)$ 没有正规迹态，特别是正常无限的 von Neumann 代数（properly infinite），即任一非零中心直和分量均无限。这不判定因子性或是否为 III 型。下面给出排除迹态用的短距算子公式。

在 $O$ 内任选一点，平移为原点。以 $a=(g,f)$ 记一枚实张量测试，$f\in C_c^\infty(\mathbb R^2)$，$g$ 紧支，取上述时间阶数。置
$$
   f_r(x)=r^{-1/2}f(x/r),\quad Q_{r,f}=Q(f_r),\qquad
   A_r(a)=\int_{\mathbb R}g(s)e^{irsH}Q_{r,f}e^{-irsH}\,ds,\qquad
   W_r(a)=e^{i\overline{A_r(a)}} .
$$
$r$ 充分小时 $W_r(a)\in\mathfrak A(O)$。记
$$
 K(a,b)=c_e^2\int\overline{\widehat f(p)}\,\widehat f_b(p)
                  \overline{\widehat g(|p|)}\,\widehat g_b(|p|)
                     \frac{|p|}{2}\frac{d^2p}{(2\pi)^2},
       \qquad c_e=\frac e{2\pi}.
$$
$b=(g_b,f_b)$，时间 Fourier 核为 $e^{is\lambda}$，空间用 $e^{-ipx}$。固定任意有限测试表，则
$$
 \boxed{\quad
  \prod_{j=1}^n W_r(a_j)\ \rightharpoonup\
     \exp\left(-\tfrac12\sum_j K(a_j,a_j)
                       -\sum_{j<k} K(a_j,a_k)\right)I .
       \quad}                                                       \tag{1}
$$
另有强极限
$$
   W_r(a)W_r(b)W_r(a)^*W_r(b)^*
                       \longrightarrow e^{-2i\,\Im K(a,b)} I .
                                                                    \tag{2}
$$
这两个拓扑在此不同。一枚非平凡的 $W_r$ 不会强趋于模小于一的常数。

## 缩放能带和 Euclidean 多点

写 $P_m^r=\mathbf 1_{[m,m+1)}(rH)$，$m=0,1,\ldots$。由[时间零磁通界 (1)](sector.md#结论和假设)及[能带界 (3)](real.md#从空板撤去到有限能带)有
$$
       \|Q_{r,f}e^{-rH}\|\le C_f,\qquad
       \|P_m^r Q_{r,f} P_l^r\|\le C_f\sqrt{1+m+l} .
\tag{3}
$$
因 $\|f_r\|_2=r^{1/2}\|f\|_2$、$\|\nabla f_r\|_2=r^{-1/2}\|\nabla f\|_2$，常数对 $0<r\le1$ 及所有磁荷共同。有限能量的 $u,v$ 固定后，充分小 $r$ 时二者均在第零带中。对 $n\ge2$，考虑
$$
 L_r(z)=
   (u,Q_{r,f_1}e^{-z_1rH}Q_{r,f_2}\cdots
                            e^{-z_{n-1}rH}Q_{r,f_n}v).
$$
在所有 $\Re z_i>0$ 的乘积域内，这是正规族。每个中间带编号 $m_i$ 提供 $e^{-m_i\Re z_i}$，足以抵消 (3) 的多项式。一次插入可直接用 (3)。


在各 $z_i>0$ 的实区间，
$$
 L_r(z)\longrightarrow
     (u,v)\sum_{\text{两两配对}}\prod_{j<k\ \text{成对}}
        c_e^2\!\int\overline{\widehat f_j(p)}\widehat f_k(p)
           e^{-|p|(z_j+\cdots+z_{k-1})}
                         \frac{|p|}{2}\frac{d^2p}{(2\pi)^2}.
\tag{4}
$$
奇数枚时为零。为此先将各时间在缩放坐标中用非负窄窗平均，窗宽 $\delta$ 小于各间隔的四分之一，板两端也留出 $O(\delta)$ 空隙。此时正是[联合短距律 (1)](zoom.md#结论)的纯法向磁通情形，时间积分换元给 $r^{-3/2}$。该页的纯磁通证明只需实相位板、留足传播的正端点和[板源一致导数界](sector.md#原格的板范数)，在[点词空间](monopole.md#反射空间和无穷远荷)中同样成立。更一般的固定缩放板宽用常数倍再缩放。纯磁通的 $L^2$ 板范数界在这一缩放下不变，故各阶系数在任意端点都弱收敛。Maxwell 横向投影的法向乘子为 $|p|^2/(\omega^2+|p|^2)$，时间逆 Fourier 变换给 (4) 的核。

由 (3) 在间隔紧段上对 $L_r$ 求导有一致界，时间平均可按 $O(\delta)$ 代价撤去。两端空隙 $e^{-O(\delta)rH}$ 对 $u,v$ 强趋于一，用同一估计即够。$n=1$ 同理。按正规族和逐坐标唯一性，(4) 在原乘积域内局部一致成立。

## 回到实时间

先在实时间相邻两插入之间接入 $e^{-\epsilon rH}$。按时间参数 $s_j$ 展开演化，上式的间隔为 $\epsilon+i(s_j-s_{j+1})$，两外端的实时间共轭可在 $\epsilon>0$ 固定时撤去，误差为 $o(1)$。故 (4) 积分后可令 $r\downarrow0$，再让 $\epsilon\downarrow0$。所得极限为
$$
     (u,v)\sum_{\text{两两配对}}
                         \prod_{j<k\ \text{成对}} K(a_j,a_k).
\tag{5}
$$
在左侧可以先去掉所有中间的 $e^{-\epsilon rH}$。事实上，对每个 $L$，
$$
      \|P_m^r A_r(a)P_l^r\|
        \le C_{a,L}\sqrt{1+m+l}(1+|m-l|)^{-L}.
\tag{6}
$$
在时间共轭中提出 $e^{is(m-l)}$ 后余下生成元的范数至多一，依 (3) 分部积分即可。各中间编号由相邻差绝对值的和控制。选 $L$ 足够大，全部编号尾在固定词长下可一致去掉，其余有限项上中间半群一致趋于一。这就证明了真实乘积的全部固定阶极限 (5)，中间没有留下时间对角的常数。

从 (5) 到 (1) 注意不能只用单变量矩确定性。对有限能量 $v$，从右到左依次将指数换成 Taylor 多项式。右侧已有一个固定的非交换多项式 $P_r$ 时，下一枚的 $m-1$ 次截断余项作用于 $P_r v$ 的范数至多
$$
                         \frac{\|A_r(a)^m P_r v\|}{m!}.
$$
按 (5) 取上极限，若 $P_r$ 次数至多 $l$，结果至多
$C_P^{m+1}\sqrt{(2m+2l-1)!!}/m!$，随 $m$ 趋零。尚余的左因子均为酉。故可逐个按所需误差选取截断。极限配对级数绝对收敛，把每条边按两个所属因子分组求和，同因子的配对有额外的 $1/2$，异因子的顺序为 $j<k$，即得 (1)。由一致有界性延拓至整个空间。将四枚按 (2) 排列，(1) 的常数模为一，由酉算子的弱收敛得强收敛。


## 排除有限分量

取非零 $f,g$，令 $b$ 的空间窗相同，$g_b(s)=g(s-\tau)$。则 $\Im K(a,b)$ 在 $\tau=0$ 的导数严格正，因为积分中多出 $|p|$ 且两份 Fourier 变换的乘积不恒为零。固定充分小的正 $\tau$，(1) 中两枚的正序与逆序极限不同。任一正规态作用于有界的弱算子收敛列都保留极限，例如先写为迹类泛函在代数上的限制再作有限秩逼近。故没有正规迹态。若有非零有限中心分量，取其正规中心值迹再合成一个中心上的正规态便矛盾。这里用到有限 von Neumann 代数的[中心值迹定理，Nelson §5.4](https://users.math.msu.edu/users/banelson/conferences/GOALS/notes/vNa_notes.pdf#page=85)。

记录下文要用的推论。有可数多个 $s_j\in\mathfrak A(O)$，满足
$$
                            s_i^*s_j=\delta_{ij}I.
\tag{7}
$$
给出构造。记该代数为 $M$。每个非零中心投影 $z$ 下有部分等距 $v$ 满足 $v^*v=z$、$vv^*=z-e$、$e\ne0$。可将 $z$ 缩小到 $e$ 的中心支撑并相应限制 $v$。取这样所得中心支撑的极大正交族，因为 Hilbert 空间可分，该族至多可数，且和必为一。将部分等距及余投影分别相加，得到 $v^*v=I$ 且 $e=I-vv^*$ 的中心支撑为一。于是 $v^n e (v^*)^n$ 两两正交且各等价于 $e$。

取一族 $w_k\in M$，$w_k^*w_k$ 为互斥非零投影，$w_kw_k^*\le e$，按此条件取极大族。其源投影之和为一。若尚余非零投影 $p$，则 $eMp\ne0$，因 $\overline{Me\mathcal H}=\mathcal H$ 正是中心支撑为一。取一项非零元作极分解可再添一项，矛盾。最后将非负整数分成可数个不相交无限集，各自编号 $n(j,k)$，令 $s_j=\sum_k v^{n(j,k)}w_k$。强和存在且满足 (7)。
