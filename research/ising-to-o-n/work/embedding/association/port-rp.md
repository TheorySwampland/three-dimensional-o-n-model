# 反射正性的球谐代价与改进红外界

取有限偶周期格 $\Lambda=\prod_{j=1}^d(\mathbb Z/L_j\mathbb Z)$，各 $L_j$ 为至少四的偶数。零外场 $O(N)$ 自旋取单位球面均匀先验，最近邻无向边作用为 $\beta s_x\cdot s_y$，$\beta>0$，$N\ge2$ 为整数。记 $G_{xy}=\langle s_x\cdot s_y\rangle$，$L$ 为每条无向边权一的正 Laplace 矩阵。以下为研究推导，待独立复核。

## 结论

令 $r=r_N(\beta)$ 为**只有一条边时**的点积期望。在 $\sum_x f_x=0$ 的实向量上有
$$
     \boxed{\qquad
           f^{\mathsf T}G f\le
              \frac{1-r^2}{r}\, f^{\mathsf T} L^{-1} f.
     \qquad}                                                            \tag{1}
$$
逆矩阵仅在常数的正交补上取。等价地，
$$
   \widehat G(k)\le
       \frac{1/r-r}{\sum_{j=1}^d 2(1-\cos k_j)}
                    \qquad(k\ne0),
$$
其中 $\widehat G(k)=\sum_{x\in\Lambda}G_{0x}e^{\mathrm i k\cdot x}$。单分量核的上界再除以 $N$。这里
$$
        \frac{N-1}{\beta}<\frac1r-r<\frac{N}{\beta}.
                                                                         \tag{2}
$$
所以相对于通常的高斯支配二点界，(1) 对每个固定 $\beta>0$ 严格改进常数。该常数的倒数 $r/(1-r^2)$ 也正是[环链精度](port-cycle.md#环链)的非对角边权的绝对值。

## 边上的反射代价

每条边固定一个方向。对实边函数 $h$，记
$$
    \mathcal V_a(h)=
      \left\langle\left[\sum_{e=xy}h_e(s_x^a-s_y^a)\right]^2\right\rangle ,
                         \qquad 1\le a\le N .
$$
在球面的实 $L^2$ 空间中令 $T$ 为核 $T(s,t)=e^{\beta s\cdot t}$ 的积分算子，$F$ 为乘第 $a$ 个坐标的算子。写
$$
  Q=[F,T],\qquad R=[F,[F,T]],\qquad
  B=QT^{-1/2},\qquad D=BB^* .
$$
$Q$ 反自伴。$B,D$ 可由先限制有限次球谐再取极限定义，下面说明其连续核的收敛。对向右半图的切边，令
$$
       T_v=e^{vF}T e^{-vF},
       \qquad A_\pm(v)=T^{1/2}\pm\frac v2 B.
$$
则
$$
 \begin{aligned}
       A_\pm(v) A_\pm(v)^*&=T+v^2D/4,\\
       T_v&=A_+(v) A_-(v)^*
                  +\frac{v^2}{2}(R+D/2)+O(v^3).                         \tag{3}
 \end{aligned}
$$
第一式的一阶项相消，是因为 $BT^{1/2}=Q$，$T^{1/2}B^*=-Q$。第二式可逐项相乘核对。$T_v$ 的精确核是在原边上乘 $\exp(v(s^a-t^a))$。余项在两个自旋上一致。

对任一边 $e$，将这条边的 $T$ 换成 $R+D$ 而保留所有其他边，用所得积分除以原配分，记为 $b_{a,e}$。这可视为 $\langle (R+D)(s_x,s_y)/T(s_x,s_y)\rangle$，指标 $a$ 来自 $F$。下证
$$
               \mathcal V_a(h)\le\sum_e b_{a,e} h_e^2.                 \tag{4}
$$

### 两半反射

沿任一对相距半个周期、穿过边的平行镜面切为左右两半。将切边从左向右定向，必要时同时翻转 $h_e$ 的符号。令 $h_L$ 为保留左半内部的边函数并镜像到右半、切边全部置零的结果。反射后若边方向与原定方向相反，同时取负。类似定义 $h_R$。

在各边置 $v=\lambda h_e$。先将全部切边的 $T_v$ 换为 $A_+(v) A_-(v)^*$，内部边仍用真实 $T_v$。切边的每个算子乘积只需引入一个独立公共球面变量。将两半各自积分，所得配分正是两个关于这些公共变量的实函数的内积。用 $2\langle u,w\rangle\le\|u\|^2+\|w\|^2$。每个平方范数对应镜像后的一张图，边函数分别为 $h_L,h_R$，但切边权由 (3) 第一式变为 $T+v^2 D/4$。在 $\lambda=0$ 时两半完全相同，取到等号，故可以比较二阶导数。

具体地，令 $b_e(K)$ 表示只将一条切边 $e$ 的核换成 $K$ 时相对于原配分的比。由 (3) 第二式，左侧内积的二阶导除以原配分为
$$
       \mathcal V_a(h)-\sum_{e\text{ 切边}} h_e^2 b_e(R+D/2).
$$
右侧两个平方范数的平均，二阶导除以原配分则为
$$
        \tfrac12(\mathcal V_a(h_L)+\mathcal V_a(h_R))
                +\sum_{e\text{ 切边}} h_e^2 b_e(D/2).
$$
因此 $\mathcal E(h)=\mathcal V_a(h)-\sum_e b_{a,e} h_e^2$ 满足
$$
              \mathcal E(h)\le\tfrac12(\mathcal E(h_L)+\mathcal E(h_R)),
$$
因为同一方向各边的 $b_{a,e}$ 由对称性相同。取包含所有 $h_e,-h_e$ 和零的有限值集，在该值集所有边函数中最大化 $\mathcal E$，并在最大者中取非零边最少的一个。若仍有非零边，用穿过该边的一对镜面反射，两半的反射结果都必须也是最大者，但非零边数的平均严格减少。这不可能，故最大值是 $\mathcal E(0)=0$。证明了 (4)。

### 核的收敛

沿用[球谐转移](port-cycle.md#球谐转移)，记 $T$ 在 $l$ 次球谐上的特征值为 $t_l=F_l(\beta)>0$。$F$ 只连接次数相差一的空间。因此 $B$ 的 $(k,l)$ 块等于
$$
   \frac{t_l-t_k}{\sqrt{t_l}}\,\Pi_k F\Pi_l,
                         \qquad |k-l|=1 .
$$
由特征值的级数，$t_l$ 介于
$u_l=(\beta/2)^l/(N/2)_l$ 与 $u_l\exp(\beta^2/(2N))$ 之间，所以相邻比及其倒数至多为 $O_\beta(l+1)$（$N$ 固定）。又 $\Pi_l(s,s)=d_l$，因为这条对角线旋转不变，而迹为次数空间维数 $d_l$。故 $\Pi_k F\Pi_l$ 的点态核绝对值至多 $\sqrt{d_k d_l}$，只随 $l$ 多项式增长。这给出 $B$ 及 $T^{1/2}$ 的核级数绝对一致收敛，并保证 (3) 的运算成立。并没有假定 $T^{-1}$ 是有界算子。

## 计算边代价

去掉边 $e$，固定其两端并积分其余点，得一个旋转不变的外部核。其在 $l$ 次球谐上的特征值记为 $q_l$。由[任意两端图在反向点的展开和特征值比较](port-arc.md#两端核在反向点的展开)，
$$
                       q_0>0,\qquad q_l\ge q_{l+1}\ge0 .
$$
继续使用[圈的转移记号](port-cycle.md#球谐转移)，
$$
     d_l=c_l+c_{l-1},\quad c_l=\binom{l+N-2}{l},\quad c_{-1}=0,\qquad
     r_l^*=t_{l+1}/t_l=r_{N+2l}(\beta),\qquad
     D_l=1/r_l^*-r_l^*.
$$
下标 $l$ 的 $D_l$ 是标量。对边代价求分量和，有
$$
       \sum_{a=1}^N b_{a,e}
        = \frac{\sum_{l\ge0} q_l t_l
                     (c_l D_l-c_{l-1}D_{l-1})}
               {\sum_{l\ge0} q_l t_l d_l}.                            \tag{5}
$$
首项中约定 $c_{-1}D_{-1}=0$。为核对分子，在 $l$ 次空间上取迹。每个中间次数 $k=l\pm1$ 的贡献在 $R$ 中为 $2(t_l-t_k)$ 乘
$\operatorname{Tr}(\Pi_l F\Pi_k F\Pi_l)$，在 $D$ 中为 $(t_l-t_k)^2/t_k$ 乘同一迹。两标量相加为 $t_l(t_l/t_k-t_k/t_l)$。该迹对所有坐标求和后，$k=l+1$ 时为 $c_l$，$k=l-1$ 时为 $c_{l-1}$。这是由坐标乘法与维数得到的[相邻球谐迹公式](port-cycle.md#球谐转移)。最后将外部核的 $q_l$ 乘入即得 (5)。

## 不同维数的比值

令 $n\ge2$，$r_n(v)$ 为 $n$ 分量单边强度 $v$ 的均值，$a=n-1$。记
$$
            u_n(v)=-\log r_n(v),\qquad
            w_n(v)=\frac{\sinh u_n(v)}{a}.
$$
由[单边微分方程](port-tree-weak.md#边的两个转移系数)，
$$
     u_n'=a/v-2\sinh u_n,\qquad
     w_n'=\sqrt{1+a^2w_n^2}\,(1/v-2w_n).
$$
$r_n'$ 是单边点积的严格正方差，故 $u_n',w_n'<0$，括号也严格为负。对 $n'>n$，有 $w_{n'}(v)<w_n(v)$ 在 $v$ 近零时成立，因为 $r_n(v)\sim v/n$，而 $n/(n-1)$ 严格递减。若两解第一次相交，右端的平方根在较大维数下严格较大，所乘括号严格负，故较大维数的导数反而严格较小，与首次相交矛盾。因此
$$
       D_l\le \frac{N+2l-1}{N-1}D_0,
$$
且 $l>0$ 时严格。由 $u_N'<0$ 得 $D_0>(N-1)/\beta$。另一方面 $1/r_N(\beta)=N/\beta+r_{N+2}(\beta)$，而 [单边系数随维数严格下降](port-tree-weak.md#边的两个转移系数)，这证明 (2)。

## 加权望远镜

现在对 (5) 的分子和分母先去掉共同权 $q_l t_l$，比较任意前缀。由上一步，
$$
   \sum_{l=0}^m(c_l D_l-c_{l-1}D_{l-1})=c_m D_m
       \le D_0 c_m \frac{N+2m-1}{N-1}=D_0\sum_{l=0}^m d_l.
$$
因 $q_l t_l$ 非负不增，分部求和得 $\sum_a b_{a,e}\le D_0$。若去掉 $e$ 后两端仍连通，则 $q_1>0$，且 $t_1>t_2$，此时使用 $m=1$ 的严格不等式还得 $\sum_a b_{a,e}<D_0$。

对 (4) 求分量和，取 $h_{xy}=v_x-v_y$，便有
$$
             (Lv)^{\mathsf T}G(Lv)\le D_0\, v^{\mathsf T} L v .
$$
给定零和的 $f$，取 $v=L^{-1}f$ 即得 (1)。在每个坐标方向有不同正边强度 $\beta_j$ 时，证明照旧，只须使用边权 $r_N(\beta_j)/(1-r_N(\beta_j)^2)$ 的正 Laplace 矩阵，此时 (1) 右侧不再另乘常数。

本页的反射步骤用到了整族平行镜面，不能从有限环链的逐边比较直接推到缺少反射的任意图。
