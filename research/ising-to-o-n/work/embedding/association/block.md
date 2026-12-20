# 块边界划分的中心化代价

在三维最近邻 XY 模型固定有限块 $V$ 以外的任意自旋，$\beta>0$。取块内条件律并在所有接触 $V$ 的格边上作[两色加边](split.md)。本页全部概率和期望均取这个有限图的条件律。记 $s$ 为自旋，$\omega^X,\omega^Y$ 为开边，$\partial V$ 为外邻点，$\Pi_c$ 为第 $c$ 色开边在 $\partial V$ 上诱导的划分。只使用接触 $V$ 的边，外邻点间在外图已有的连通性不计入划分。

给定任意实的中心自旋读数 $Z\in L^2$，考虑
$$
 \mathscr C(Z)=\inf\big\{\mathbb E[(Z^X)^2+(Z^Y)^2]:
       Z=Z^X+Z^Y,\quad
       \mathbb E[Z^X\mid\Pi_Y]=\mathbb E[Z^Y\mid\Pi_X]=0\big\}.
$$
分解项可以读取自旋与两色开闭。这是[重抽单点](star.md#有限块的范围)中用于不同颜色分别从无穷端向内探索的分解。以下给出不需要整层边界全闭的估计。

## 单点中心量与一个颜色的探索

写
$$
      Z=\sum_{i\in V} L_i(s),\qquad
          \mathbb E[L_i\mid s_{V\setminus\{i\}}]=0 .                 \tag{1}
$$
$L_i$ 可以依赖全部自旋。令 $A_i^X$ 为删去 $i$ 的整星后仍有一个 $i$ 的邻点沿第一色开路触及 $\partial V$，允许零长路。则
$$
 \boxed{\qquad
    \mathscr C(Z)\le\mathbb E[Z^2]
         +4(e^{12\beta}-1)\sum_i\mathbb E[L_i^2\mathbf1_{A_i^X}].
 \qquad}                                                               \tag{2}
$$
也可交换两色。这一估计只需单臂，无需假设振幅冻结的正边界磁化非零。

事实上，只要构造基于 $(s,\omega^X)$ 的 $K$ 满足
$$
       \mathbb E[K\mid s]=0,\qquad
       \mathbb E[K\mid\Pi_X]=\mathbb E[Z\mid\Pi_X],                     \tag{3}
$$
就可取 $Z^X=K,Z^Y=Z-K$。两色给定自旋后独立，故 $K$ 也在给定 $\Pi_Y$ 后中心化，代价为 $\mathbb E[Z^2]+2\mathbb E[K^2]$。

固定 $i$，记 $\omega_i$ 为接触 $i$ 的第一色开边组，$p_i=\Pr(\omega_i=\varnothing\mid s)\ge e^{-12\beta}$。若 $F=F(\Pi_X)$，记 $F_{i,0}$ 为把 $\omega_i$ 全闭后再读的同一个函数。由 (1) 和不接触 $i$ 的开边只依赖其余自旋，
$$
                       \mathbb E[L_i F_{i,0}]=0.                     \tag{4}
$$
置
$$
 K_i=\mathbf1_{A_i^X} L_i
           \left(1-\frac{\mathbf1_{\{\omega_i=\varnothing\}}}{p_i}\right).
$$
给定自旋和本星以外的所有第一色开闭，本星仍按其原律抽取。故 $\mathbb E[K_i\mid s]=0$，且
$$
    \mathbb E[K_i F]=\mathbb E[\mathbf1_{A_i^X}L_i(F-F_{i,0})]
                    =\mathbb E[L_i F].
$$
若 $A_i^X$ 失败，改变本星不会改变边界划分，这是第二个等号所用的支撑性质。于是 $K=\sum_i K_i$ 满足 (3)。

给定自旋，分别在每个奇偶类内处理各星。固定一类，先读不接触此类块内点的格边，从全部 $\partial V$ 出发，逐个读取有邻点已被触及的本类点并更新触及集。读到的恰是 $A_i^X$ 成立的星，理由与[从无穷分量探索](star.md#从无穷分量向内揭示)相同。给定自旋，这一类的整星互相独立，每个读到的 $K_i$ 是中心鞅差，条件二阶矩为 $L_i^2(p_i^{-1}-1)$。两类分别正交求和后用 $(x+y)^2\le2x^2+2y^2$ 即得 (2)。

此处还可使用任意正确计算边界划分的逐星探索。固定自旋和本类星以外的开闭，每步依据已读结果决定下一个待读星，不重复读取，可使用独立随机数。只要求输出对所有开闭配置都正确，此时用实际读到 $i$ 的事件替换 $A_i^X$，(2) 仍成立。因为是否读取 $i$ 不依赖本星，若不读取，强制本星全闭不会改变结果。有额外随机数时最后按 $(s,\omega^X)$ 取条件期望只会降低代价。

## 两条路径的版本

原图上，若删星后没有两个不同分量各从 $i$ 的某个邻点到达 $\partial V$，则 $F=F_{i,0}$。但直接把这个事件的补集放进 $K_i$，不同点未必仍是鞅差。下面引入少量额外开边，得到两条顶点不交路径的估计。

固定 $0<\delta\le e^{-12\beta}$。分别对两个奇偶类作如下构造。给定 $s$，对本类每个 $i\in V$ 独立地从
$$
   \frac{\mathcal L(\omega_i\mid s)-\delta\,\delta_{\varnothing}}
        {1-\delta}
$$
抽取星形开闭 $\omega'_i$，式中的 $\delta_{\varnothing}$ 为全闭状态上的点质量。另取独立 Bernoulli 变量 $\xi_i$，取一概率为 $\delta$。当 $\xi_i=1$ 时把整星抹闭，否则照用 $\omega'_i$。未涉及的边按原律抽样。这样得到的 $\omega^X$ 正是实际开边律。记 $\Gamma_i$ 为抹闭之前、删去第 $i$ 星后，有两条顶点不交的第一色开路从 $i$ 的两个不同邻点分别到达 $\partial V$ 的两个不同点。仍允许零长路。$\Gamma_i$ 总是采用包含 $i$ 的那个奇偶类所用的增密图。

则
$$
 \boxed{\qquad
  \mathscr C(Z)\le\mathbb E[Z^2]+
     4(\delta^{-1}-1)\sum_i\mathbb E[L_i^2\mathbf1_{\Gamma_i}].
 \qquad}                                                               \tag{5}
$$
为证，令 $K'_i=\mathbf1_{\Gamma_i}L_i(1-\xi_i/\delta)$。给定自旋和增密图，同类各项独立且中心，平方和的期望恰为 $(\delta^{-1}-1)\sum_i\mathbb E[L_i^2\mathbf1_{\Gamma_i}]$。又
$$
       \mathbb E[K'_i F]=\mathbb E[\mathbf1_{\Gamma_i}L_i(F-F_{i,0})].
$$
若抹闭后的实际图中 $F\ne F_{i,0}$，则删星后至少有两个不同开分量各含一个邻点及一个边界点。各取一条连接路，在抹闭前图上仍顶点不交，故 $\Gamma_i$ 必成立。由 (4) 上式等于 $\mathbb E[L_i F]$。对两种增密构造分别把本类的和投影回实际 $(s,\omega^X)$，再相加即给 (3)，从而得到 (5)。

两种代价可以逐点选用。对任一确定的点集只在这些点作增密，其他点可另用单臂探索。两份所得 $K$ 相加时再使用一次平方三角不等式即可。若各点取不同的确定 $\delta_i$，则 (5) 中第 $i$ 项的系数也相应改成 $4(\delta_i^{-1}-1)$。

## 块内旋转与一般中心量

取任意速度 $f$，在 $V$ 外为零。令
$$
     L_i=\beta f_i\sum_{j\sim i}s_i\wedge s_j,\qquad
     Z=\sum_{i\in V} L_i.
$$
单点分部积分给 (1)，在整个块中分部积分又给
$$
 \mathbb E[Z^2]=\beta\sum_{\{i,j\}:\{i,j\}\cap V\ne\varnothing}
                  (f_i-f_j)^2\mathbb E[s_i\cdot s_j]
       \le \beta\sum_{\{i,j\}:\{i,j\}\cap V\ne\varnothing}(f_i-f_j)^2 .
$$
求和只计最近邻无向边。故 (2) 的额外代价至多为
$C_\beta\sum_i f_i^2\Pr(A_i^X)$，(5) 则至多为
$C_\beta\delta^{-1}\sum_i f_i^2\Pr(\Gamma_i)$。这里第二项含速度本身，没有改成速度梯度。

一般中心自旋函数 $Z$ 也有 (1) 的分解。写 $P_i$ 为给定其余自旋的条件期望，$Q_i=1-P_i$，$\mathcal D=\sum_i Q_i$。则
$$
   \inf_{(1)}\sum_i\mathbb E[L_i^2]
         =\langle Z,\mathcal D^{-1}Z\rangle .
$$
逆取在均值零的子空间上。因为有限图密度与独立均匀自旋的密度比上下有界，独立律方差张量化和逐点条件均方逼近给出 $\operatorname{Var}(G)\le C_{\beta,V}\sum_i\|Q_i G\|_2^2$，从而逆存在。置 $G=\mathcal D^{-1}Z$，$L_i=Q_i G$，即满足 (1)。任意另一分解的差 $R_i$ 满足 $\sum_i R_i=0$ 和 $Q_iR_i=R_i$，故 $\sum_i\langle L_i,R_i\rangle=0$，得到最小值。

更精确地，取 $w_i=\varepsilon+\Pr(A_i^X\mid s)$，$\varepsilon>0$。因 $A_i^X$ 已删去本星，$w_i$ 不读 $s_i$，所以与 $Q_i$ 交换。把 $\mathcal D$ 换成 $\mathcal D_w=\sum_i w_i^{-1}Q_i$，同一证明给
$$
 \inf_{(1)}\sum_i\mathbb E[w_i L_i^2]=\langle Z,\mathcal D_w^{-1}Z\rangle.
$$
只需取 $L_i=w_i^{-1}Q_i\mathcal D_w^{-1}Z$。以 $\Gamma_i$ 代替 $A_i^X$ 同样成立，因为其余增密星的抽样也不读 $s_i$，这里 $\delta$ 固定。由此 (2) 和 (5) 的代价可以用相应的加速单点热浴算子的负一次范数上界。一般 $Z$ 还需要控制这个范数。以上结果没有假定热浴谱隙对块尺度一致，也没有由这些界得到大块旋转的纯梯度估计。
