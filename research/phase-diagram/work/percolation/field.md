# 保留一张表时，降温的增压损失只按场腿间的步数支付

研究推导，待复核。取任意有限铁磁球面图，整数 $N\ge2$。保留维数 $a=1,2$ 的活动块，$a<N$。固定一根活动轴 $Y$ 和一根块外轴 $X$，加场 $h X+tY$，下文先用齐次非负场。按实际长度 $r$ 冻结活动块，令
$$
 F_B(t;r)=\log\left\langle e^{t\sum_i Y_i}\right\rangle^r_{B,0}
$$
为边强 $B_{ij}r_i r_j$ 的块内对数配分增量，$Y$ 已含长度。真实原边强为 $J$，$\lambda_{h,t}$ 为原图两场下的长度律，$p_J(u)$ 为原图齐场 $u$ 的每点压强，顶点数为 $V$。令 $u=(h^2+t^2)^{1/2}>0$，在强度 $u$、方向 $X$ 的齐场下记
$$
           A_{ij}(u)=\langle X_i X_j-Y_iY_j\rangle_{J,uX}.
$$

## 一次改动

对每条真边取 $0<B_{ij}\le J_{ij}$，则
$$
 \boxed{\qquad
 0\le \lambda_{h,t}\big[F_J(t;r)-F_B(t;r)\big]
      \le \frac{t^2}{u^2}
                  \sum_{ij} J_{ij}\log(J_{ij}/B_{ij}) A_{ij}(u).
 \qquad}                                                            \tag{1}
$$
求和按无向边计一次。**平均所用的原记录已含被测场**。若按无 $Y$ 场的表先平均配分比再取对数，则
$$
 0\le V[p_J(u)-p_J(h)]-\log \lambda_{h,0} e^{F_B(t;r)}
          \le \lambda_{h,t}\big[F_J(t;r)-F_B(t;r)\big].             \tag{2}
$$
(2) 右边用 $d\lambda_{h,t}/d\lambda_{h,0}=e^{F_J(t;r)-V[p_J(u)-p_J(h)]}$ 及 Jensen。两式的零下界来自条件号图或圆周图上非负同向场的 Griffiths 或 Ginibre 比较。

先给定 $r$。对 $\exp F_J$ 的分子按实配对展开，保留所有场腿间的开路，零步的也保留。真空圈求和。与[一条路的费用](step.md#单边的费用)完全一样，只须在每个点把所有开路的接合数相加，因
$$
   \frac{1}{2^m(a/2+n)_m}
       =\frac{\mathbb E_{\xi\sim\mathrm{Beta}(a/2,m)}\xi^n}
                    {2^m(a/2)_m}
$$
只读开路总接合数 $m$ 与其它接合数 $n$，$m=0$ 时取 $\xi=1$。改变到 $B$ 后，保留步列的真空配分比只会增大。因此写 $n_{ij}^Y$ 为这些开路在 $ij$ 的总步数，有逐表式
$$
    e^{F_B-F_J}\ge
         \mathbb E^r_{J,t}\exp\left[-\sum_{ij} n_{ij}^Y
                                                 \log(J_{ij}/B_{ij})\right].
                                                                    \tag{3}
$$
这里的期望已由有场配分归一化。先用 Jensen，再按 $\lambda_{h,t}$ 求平均，恰接回两场下的原球面配对图。每条从场腿到场腿的路必须同色，对整条路分别指定 $X,Y$ 的权为 $h^2,t^2$，故所数步数均值是全部开路均值乘 $t^2/u^2$。删掉一枚指定步给两枚分别通向场腿的实插入，因而
$$
               \mathbb E_{J,h,t} n_{ij}^Y
                      = (t^2/u^2)J_{ij} A_{ij}(u).
$$
这里用[标记一步](../disorder/duration.md#确定一次矩)的计数，删步后两枚新腿彼此连通的项由横向二点扣掉。证明 (1)。若两场不齐次且各点非负，(1) 右端仍可用两场真实配对图上 $\sum_{ij}\mathbb E n_{ij}^Y\log(J_{ij}/B_{ij})$，不再统一取一个方向因子。

## 轴外正场下的冻结磁化率

现在取三维最近邻偶周期极限，原逆温 $\beta>0$，$0<h\le1$。以真实场 $hX$ 抽表，在活动块逆温 $\gamma=\beta-\delta>0$ 下取全格零场自由核。记
$$
      S=M_\beta(h)/h,\qquad A=A_{0,e_1}(h),\qquad
      \Xi_\delta^\perp(h)=\sum_x\lambda_{h,0} K^r_\gamma(0,x).
$$
有
$$
   \boxed{\quad
          S\ge\Xi_\delta^\perp(h)\ge
                 S\exp\left[-6\beta\log(\beta/\gamma)
                                             \frac{A}{h M_\beta(h)}\right].
          \quad}                                                     \tag{4}
$$
这里 $\lambda_{h,0}$ 表体极限的记录律。此式没有用 $m_*(\beta)=0$，也允许 $N=2,a=1$。按[开迹步数](../disorder/duration.md)的记号，指数中的 $6\beta A/(h M)$ 与 $c_2/(h M)$ 同阶且至多 $C S$。所以即使在固定有序点，$\delta S\le C_0$ 时仍保留固定比例的原横向行和。

在有限周期的原场下对两枚 $Y$ 腿遍历端点，按其配对开路总权归一。没有 $Y$ 场，这条路不能使用场腿。照 (3) 单独保留这条路，原图平均后对长度 $n$ 用 Jensen，有限图右侧就有因子 $(\gamma/\beta)^{\mathbb E n}$，其中
$\mathbb E n=6\beta A/(h M)$。此处不能直接把周期重抽行和换成全格自由行和。固定整数 $k$，先把第一端放在原点，只保留 $n\le k$，再把重抽图限制到 $Q_k$，仍有
$$
 \sum_{x\in Q_k}\lambda_{h,0}^{\rm per} K^r_{Q_k,\gamma}(0,x)
       \ge S_{\rm per}
          \left[(\gamma/\beta)^{\mathbb E n}
                        -\frac{\mathbb E n}{k}\right] .
$$
有限周期边长大于 $2k+2$，删边不损失所保留的步列。固定 $h$ 时 $\mathbb E n$ 一致有界，先送周期再送 $k$ 得下界。上界逐有限盒用增耦合和原周期全图行和，后者由旋转恒等式等于 $S_{\rm per}$。由此也得到 $\delta=0$ 时原温度全格自由行和的识别。

## 真实换温还要比较什么

在有限周期令 $\lambda^{B}_{h,t}$ 为**全部**分量都改为 $B$ 的真实场记录。写 $D$ 为相对熵。取 $\Delta p_J=p_J(u)-p_J(h)$，$\Delta p_B$ 类似，则有精确式
$$
 V(\Delta p_J-\Delta p_B)
   =\lambda_{h,t}(F_J-F_B)
     +\lambda_{h,t}\log\frac{d\lambda_{h,0}}{d\lambda^B_{h,0}}
     -D(\lambda_{h,t}\Vert\lambda^B_{h,t}).                         \tag{5}
$$
两份场似然相除即得。若 $h=0$，(1) 对第一项给单侧界。中间项用的是无场表的似然在有场表下的均值，尚无可以直接传到阈值的符号控制。(2) 也没有把平均与对数交换。
