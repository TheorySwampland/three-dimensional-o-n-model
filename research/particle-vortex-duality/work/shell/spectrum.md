# 磁场径向空间的高荷能量

**条件定理，研究推导待复核。** 用[磁荷凸列](../../../ising-to-o-n/work/xy-cft/convex.md)的设定。取 $\beta_\chi$ 自由 XY 的共形磁场子列 $a_n\downarrow0$，复磁场 $Z$ 的二点为无接触的 $|x-y|^{-2\Delta}$，$1/2<\Delta<1$。$D$ 是磁词径向空间的能量，$L_q=\inf\operatorname{spec}(D|_{\mathcal H_q})$。记 $T_i=\mathcal T_{2^i}(\beta_\chi)$ 为[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)，$j_n=\lfloor\log_2(1/a_n)\rfloor$。

* 若存在 $K<\infty$ 满足
  $$
    \rho_K=\limsup_{M\to\infty}\limsup_{n\to\infty}
        \frac1M\#\{i\in[j_n-M,j_n]:T_i\le K\}>0,                         \tag{1}
  $$
  则
  $$
     \boxed{\quad c|q|^{3/2}\le L_q\le C|q|^{3/2},\qquad
                   c\sqrt q\le L_{q+1}-L_q\le C\sqrt q\quad(q\ge1).\quad} \tag{2}
  $$
  能量估计适用于全部整数荷。
* 单取上界 $L_q\le C|q|^{3/2}$，只需沿同一子列再抽有
  $$
             a_n2^{i_n}\longrightarrow d_*\in(0,\infty),
                     \qquad T_{i_n}\le K .                              \tag{3}
  $$
  (1) 蕴含 (3)，先固定一个有正比例的有限 $M$ 即可。

最简单的充分条件为标准柱曲率全尺度有界。这里不必预设径向谱离散，不把磁场以外可能存在的荷态算进来。即使有磁通对应，也须另证哪个规范侧空间与此空间等价，才能将 (2) 解释为单极子能量估计。

## 谱底下界

设 $k=|q|\ge1$。在单位开球内取总荷 $q$ 的光滑磁多项式 $F$，各窗支撑避开球心，$\Theta$ 为球反演并共轭，$\mathscr D_s$ 在每条腿上作用为 $Z(x)\mapsto s^\Delta Z(sx)$。置 $s=2^{-M}$。有
$$
        ([F],s^D[F])=\mathbb E[(\Theta F)\mathscr D_s F] .
$$
在格点取分离的两端。内端支于最大范数半径 $2s/a_n$ 内，外端在半径 $1/(4a_n)$ 外。先固定 $M,k$ 送 $n\to\infty$。由[有荷读数的条件传输 (6)](charge.md#三维的一枚薄壳)，两端乘积的期望绝对值至多为绝对值乘积期望的
$$
         \exp[-c_K k^{3/2} N_K]
$$
倍。$N_K$ 至少为 (1) 中的计数减去 $O(1+\log k)$，因为起止时只需容纳半径 $32\lceil\sqrt{k}\rceil 2^i$ 的二倍环带。绝对值项用普通 Cauchy，极限上界为 $\|\Theta F\|_2\|F\|_2$，与 $M$ 无关。这里普通二阶矩随磁场收敛且极限具有伸缩律。

对无穷多个 $M$，可在它各自对应的子列上取得计数至少 $\rho_K M/2$。同一个共形极限便满足
$$
      0\le([F],2^{-MD}[F])\le C_{F,k,K}
                     \exp[-c_K\rho_K k^{3/2}M/2]
$$
于这串 $M$。谱测度在更低的任一闭能带上若有正质量，取 $M\to\infty$ 即矛盾。由[光滑磁词的稠密性](../../../ising-to-o-n/work/xy-cft/stress/volume.md#一个反演后的行列式)与荷投影得下界。未交换 $k$、$M$ 与格距极限。

## 盒内配对下界

在有限零场图上写 $\zeta_x=e^{\mathrm i\theta_x}$。设 $x_i,y_i$ 在两两不交的盒 $B_i$ 的内部，$K_{+B_i}$ 为在盒边界全钉角零时的 $\sin\theta$ 二点。则
$$
    \boxed{\quad
      \mathbb E\prod_{i=1}^k \zeta_{x_i}\bar\zeta_{y_i}
                   \ge \prod_{i=1}^k 2K_{+B_i}(x_i,y_i) .
    \quad}                                                             \tag{4}
$$

按[实颜色抽路](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)展开。每条实际开路两端的复系数相乘再对颜色求和，同号给零，异号给二。只保留每对 $x_i,y_i$ 直接配对且路径不碰本盒边界的项。抽一路后余图只在路过的点削弱振幅，所以尚未使用的盒完全保留。

具体地，在有过这些削弱的当前零场图上，取从 $x_i$ 到 $y_i$ 的单色横向开路测度。加上本盒边界任意非负纵场，此测度逐路不增，因为抽去一路后的正场配分增益至多为抽去前的增益。令边界纵场同时趋无穷。凡路碰壁，壁上至少一点的剩余振幅严格小于一，除标记积分的零测集外成立。该路的归一权因而趋零，先前零场测度可作控制。极限总质量正是 $K_{+B_i}(x_i,y_i)$，与墙外削弱无关。故当前零场的留盒路径质量至少为此数。依次应用并恢复异号系数二，即得 (4)。

在最初的未削弱自由图上，以同一壁为纵场支撑。由[横向下界 (1)](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)，将纵场送至无穷又有
$$
          2K_{+B}(x,y)\ge
             \mathbb E[\zeta_x\bar\zeta_y]-m_{+B}(x)m_{+B}(y),          \tag{5}
$$
其中 $m_{+B}$ 读 $\cos\theta$。该式可在每盒单独使用，不把其他盒另行钉住。(4) 与 (5) 都可取热力学极限。

## 贴近反演球面的试探向量

现在只用 (3)。取 $k=q\ge1$，令 $d=c_0 k^{-1/2}$，在单位球面取 $k$ 点 $u_i$，最大范数两两相距至少 $100d$。取 $c_0$ 充分小即可由球冠面积保证。令 $r=\varepsilon d$，$0<\varepsilon<1/100$ 待定。在 $(1-2r)u_i$ 附近取半径 $r/20$ 的光滑非负概率窗 $f_i$，都来自同一固定形状。设 $F=\prod_i Z(f_i)$，写 $f(s)=([F],s^D[F])$。证明
$$
             f(1)\le C^k r^{-2k\Delta},
             \qquad f(e^{-r})\ge c^k r^{-2k\Delta}.                       \tag{6}
$$
常数对 $k$ 一致。

展开 $f(s)$，第 $i$ 对点为 $sw_i,v_i/|v_i|^2$，积分权为
$s^\Delta |v_i|^{-2\Delta} f_i(w_i) f_i(v_i)\,dw_i\,dv_i$，其中标量因子上下有界。两点距离与 $r$ 可比，都在 $u_i$ 的 $6r$ 邻域。为只用一个好尺度，先以共同伸缩 $\lambda=A d_*/d$ 把全部位置乘 $\lambda$，在期望前乘 $\lambda^{2k\Delta}$，取固定 $A=10^3$。记 $L=\lambda d$，$h=\lambda r=\varepsilon L$。各对点落在 $\lambda u_i$ 的 $6h$ 邻域。以下先固定 $k,\varepsilon$，取 (3) 的格距极限，格点磁腿记为 $z_n\zeta$。

**上端估计。** 在每个中心周围同时切开半径 $2L$ 的盒，长度均用物理单位。全部窗记录的真律对删边律的密度至多为 $\exp(C_K k)$。确实用[任意记录删边比较 (9)](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意记录与删边集合)及[切口分片](../../../ising-to-o-n/work/xy-cft/stress/volume.md#一张切口的代价)，每张切口只需 $O(A^2)$ 片格半径 $2^{i_n}$ 的小面，记录离各片超过该半径的四倍。删边后各盒独立。先对各腿作积分，再取窗乘积的绝对值。每盒的两窗绝对值乘积用 Cauchy，单窗平方由非负权和增边比较放回全格。推前概率窗有密度 $O(h^{-3})$，支撑直径 $O(h)$，故在无接触的磁二点极限中二阶矩至多 $C h^{-2\Delta}$。恢复 $\lambda^{2k\Delta}$ 得 (6) 第一式。这里用窗避免了在 $h$ 尺度再要一个好柱体。

**下端估计。** 以同样中心取半径 $L$ 的不交盒。在 (5) 中，由点至壁距离及[柱体一臂估计 (5)](../../../ising-to-o-n/work/os/vector/twist.md#同样的柱体给出完整体积的一臂估计)，
$$
         \limsup_n \sup_x z_n m_{+B_i}(x)
                 \le C\sqrt{K}\, d_*^{-\Delta}
                 \le C_{K,A} L^{-\Delta} .                              \tag{7}
$$
上确界只取所用窗内的点。具体地，先把正边界移近至点周围格半径 $5\cdot2^{i_n}$，再用该式。所需
$z_n^2 X_{2^{i_n+1}}/2^{3i_n}\le C d_*^{-2\Delta}$
对充分大 $n$ 成立，因为平移不变与二点非负使它至多为物理半径 $O(d_*)$ 的一个光滑平均窗二阶矩的常数倍。

另一方面，全格归一二点在同一对窗的紧分离构形上[一致收敛](../../../ising-to-o-n/work/ward/flux/chart.md)，极限至少为 $c h^{-2\Delta}$。现在取仅依赖 $K,A,\Delta$ 和固定几何的 $\varepsilon$ 充分小，(7) 两项的乘积至多占此下界的一半。由 (4)–(5) 逐点相乘，再作非负窗积分，恢复 $\lambda^{2k\Delta}$ 即得 (6) 第二式。

最后
$$
          e^{-rL_k}\ge \frac{f(e^{-r})}{f(1)}\ge(c/C)^k,
          \qquad L_k\le C' k/r\le C'' k^{3/2}.
$$
负荷用共轭。结合[凸列定理 (1)](../../../ising-to-o-n/work/xy-cft/convex.md)，$L_q/q\le L_{q+1}-L_q\le(L_{2q}-L_q)/q$，完成 (2)。本论证不给出 $L_q/q^{3/2}$ 的极限或下一阶项。
