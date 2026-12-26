# 由坐标切口的平移控制离散交集平移

**研究推导，待复核。** 给出[平移与剪切](bracket.md)的纯离散替代。连续剪切在格上通常不保整点。这里只用格点平移，把投影重合处的估计从相邻好位置恢复。所需纯差分阶数只随目标阶数增长，与标签数无关。

## 记号

$g$ 是 $(a\mathbb Z^3)^n$ 上的平方可和函数，$0<a\le1$，按各槽的体积 $a^3$ 积分。坐标记 $x,y,z$。对固定标签集 $I$ 和坐标 $v$，记 $U_{I,v}$ 为全体 $i\in I$ 沿 $v$ 同时平移一格的拉回，
$$
             \nabla_{I,v}=a^{-1}(U_{I,v}-1),\qquad
             \Delta_{I,v}(l)=U_{I,v}^{\,l}-1\quad(l\in\mathbb Z).
$$
所有这些算子都对易。

固定两个标签集 $A,B$。选两条不同的坐标 $u,v$。假定 $g$ 支于 $|u_i|\le L$，$L\ge2$，其中 $B$ 随 $u$ 规定为外侧标签，存在 $1/4\le t\le1/3$、$\beta=c_0/n$，使
$$
    i\in B\ \Rightarrow\ |u_i|\ge t+2\beta,\qquad
    i\notin B\ \Rightarrow\ |u_i|\le t-2\beta .
$$
以下所有位置限制均只施于支撑。$A$ 不必与任何坐标相关。

对 $\epsilon=\pm1$、$d\ge t$、$0<\delta\le\beta$ 及任意 $J\subseteq B$，记
$$
   E=E(\epsilon,d,\delta,J)
     =\{\epsilon u_i\ge d+\delta\ (i\in J),\
                         \epsilon u_i\le d-\delta\ (i\notin J)\}.
$$
此区域对一切沿 $v$ 的平移不变。对任意目标阶 $k\ge1$ 取 $m=2k+4$。设有上界 $H$ 使
$$
   \|g\|_2+\|\nabla_{A,u}^{\,m}g\|_2\le H,\qquad
   \|\mathbf1_E\nabla_{J,v}^{\,m}g\|_2\le H\delta^{-m}
                                     \quad\text{对一切上述切口}.      \tag{1}
$$
则
$$
     \boxed{\quad
        \|\nabla_{A\cap B,v}^{\,k}g\|_2
                  \le (C(n+k)L)^{C(n+k)} H .
     \quad}                                                         \tag{2}
$$
$C$ 只依赖 $c_0$。$g$ 也可取 Hilbert 空间值。

## 好投影上的估计

写 $I=A\cap B$。令 $P_\lambda$ 为 $|\nabla_{I,v}|$ 在 $[\lambda,2\lambda)$ 上的谱投影，取 $\lambda\ge1$，$\lambda\le 2/a$。它只作用于 $v$ 坐标，故保留 $g$ 在 $u$ 坐标上的全部限制。设
$$
          \mathcal G_\delta=
           \{|u_i-u_j|\ge 8\delta\quad
                     (i\in I,\ j\in B\setminus I)\}.
$$
在支撑允许的每个好投影上，分别在正负两侧由外及内读取 $B$ 的标签。相同高度的标签一起读取。每当 $I$ 的隶属关系改变时，有宽度至少 $8\delta$ 的空隙，可从间距 $\delta$ 的固定网点表选择一个 $d\in[t,L]$，使该投影属于相应的 $E$。最靠内的整组可用 $d=t$。从这些切口起算的外侧标签集，连同空集，按相邻两项的差便得到每一串属于 $I$ 的标签。

在 $v$ 坐标作 Fourier 变换。若 $z_J$ 为 $U_{J,v}$ 的单位圆乘子，则 $z_I$ 等于至多 $2n+2$ 枚上述 $z_J$ 或其逆的乘积。故
$$
              |z_I-1|\le\sum_{\text{所用切口}} |z_J-1|.
$$
在该好投影上，对 $P_\lambda g$ 只需估计 $|z_I-1|\ge a\lambda$ 的频率。取 $m$ 次方，按 $v$ 坐标 Plancherel 后用所有允许切口的并界。网点与符号及标签集总数至多 $C2^n L/\delta$，所以
$$
      \|\mathbf1_{\mathcal G_\delta}P_\lambda g\|_2
          \le (C n)^m C2^n(L/\delta)
                                (\lambda\delta)^{-m}H .              \tag{3}
$$
此处只有一次 $\delta^{-1}$ 的计数代价，取决于切开一条空隙的成本。没有对全部隙同时求和。

## 坏投影作格点外推

取
$$
         r=\lambda^{-1/2},\qquad
         \delta=\frac{c r}{m n^2},
$$
其中 $c$ 足够小，特别 $\delta\le\beta$。当 $\lambda\ge(C m n^2)^2$，有 $a\le 2/\lambda\ll r/(m n^2)$。在所有满足 $r\le la\le 2r$ 的正整数 $l$ 上取均匀概率。对任意起始位置，至少半数 $l$ 使沿 $u$ 平移 $A$ 后的
$$
                     j l\text{ 格位置}\quad (1\le j\le m)
$$
都落在 $\mathcal G_\delta$。对每对 $i\in I$、$i'\in B\setminus I$，恰有前一标签随 $A$ 移动，差值变为 $u_i-u_{i'}+jla$，每个 $j$ 的禁用 $l$ 数至多 $1+16\delta/a$。对至多 $m n^2$ 个条件取并即得此断言。不要求移动后的点仍在原支撑内。

对 $w=P_\lambda g$，用 $\Delta_{A,u}(l)^m w$ 的二项展开把原点值表示为其余 $m$ 个点值及该高阶差。对合适的 $l$ 平均，再把右端各项改为非负并放宽到全部 $l$，只损失因子二。由三角不等式及平移不变性，
$$
     \|w\|_2\le 2^{m+1}\|\mathbf1_{\mathcal G_\delta}w\|_2
                   +2\sup_{r\le la\le2r}\|\Delta_{A,u}(l)^m w\|_2 .
$$
最后一项中的范数不超过 $(2r)^m H$，由 $P_\lambda$ 与平移对易及逐步差分望远镜。用 (3) 得
$$
        \|P_\lambda g\|_2
             \le (C(n+m)L)^{C(n+m)}\lambda^{-(m-1)/2} H .           \tag{4}
$$
对更小的 $\lambda$ 直接用 $\|g\|_2\le H$，增大常数即仍有 (4)。沿二进频带求和并加低频，即得 (2)。

## 三条轴

现对各坐标 $u$ 取一组如 $B$ 的外侧标签 $I_u$，三者并为所有标签。若各 $I_u$ 的整体平移在任意方向都有纯差分估计，且每个 $u$ 的任意更外切口都有 (1) 型的平行估计，便可对全部标签沿 $x$ 的平移取任意阶差。

* 两集交取其中控制坐标不同于 $x$ 的集合为 $B$，另一集合为 $A$，应用 (2)。
* 三集交先取 $I_x\cap I_y$ 沿 $z$ 的差，再以它为 $A$，$I_z$ 为 $B$，取沿 $x$ 的差。
* 按并集容斥，全部标签的平移是各单集、两集交、三集交平移或其逆的乘积。按 (3) 使用的乘子三角不等式，即可估其 $k$ 阶差。

三集交至多要求 $4k+12$ 阶的输入。对目标方向轮换后，任意混合差也由联合 Fourier 乘子比较得到。若各阶 $m$ 的输入 $H_m$ 为 $(C(n+m+1)L)^{C(n+m+1)}$，以上结论保持同一形式。

## 有额外负幂的切口

以上论证允许把 (1) 的第二项放宽为
$$
       \|\mathbf1_E\nabla_{J,v}^{\,m}g\|_2
                    \le H \delta^{-m-b},\qquad b\ge0
$$
其中 $b$ 为整数。取 $m=2k+b+4$，则 (3) 多乘 $\delta^{-b}$，(4) 的衰减幂改成 $(m-b-1)/2$，常数中 $n+k$ 改成 $n+k+b$。这就保留了 (2) 相应的结论。特别 $b\le C_0 n$ 时，三集交只要求 $m\le4k+3b+12$ 的输入，最终仍是同样的 $(C(n+k+1)L)^{C(n+k+1)}$ 界。
