# Q1　奇偶子格之间的穿越与自身长度的严格正响应

[相邻层的平均穿越](deficit.md)还含路径自身和其余副本两种响应。这里把两层换成立方格的两个子格，只用一条带标签路径。利用所有最近邻边都换子格，可逐边判定一个修正后的自身长度项的符号。修正只需读取原图的访问数。

## 一　单条路径与变温

三维边长 $L\ge4$ 的偶周期立方体，$V=L^3$，零场，$N\ge3$。写 $\epsilon_i=(-1)^{i_1+i_2+i_3}$，以 $Y,Z$ 为两根正交轴，
$$
      P_+=V^{-1}\sum_iY_i,\qquad P_-=V^{-1}\sum_i\epsilon_iY_i,
         \qquad G_\pm=\langle P_\pm^2\rangle,\quad R=G_-/G_+ .
$$
按 $G_+$ 展开球面配对，用两个独立均匀的 $Y$ 标签，允许重合。归一化后的图律用 $\mathbb E$。有一条连接标签的路径，普通格边步数为 $\ell$，计全部格边副本为 $K$。设 $I$ 为两端处于不同子格的指标，则
$$
          S=1-2I=(-1)^\ell,\qquad
          R=\mathbb E S,\qquad
          \partial_{\log\beta} R=\operatorname{Cov}(S,K).             \tag{1}
$$
路径可为零步。每点总配对数 $n_i$ 含标签所占的配对，$n_i(P)$ 只计标签路径上的配对。定义
$$
   T=\ell+6\beta\sum_i\frac{n_i(P)}{N+2n_i},\qquad
   B=K-T .
$$
$B$ 是闭环步数再扣除显式修正，可为负。

**结论。** 对每一条边 $e=ij$ 写 $k_e(P)$ 为路径在该边的副本数。则
$$
 \boxed{\quad
    \mathbb E\left[S\left(k_e(P)+\beta\frac{n_i(P)}{N+2n_i}
                          +\beta\frac{n_j(P)}{N+2n_j}\right)\right]\le0,
       \qquad
    2\operatorname{Cov}(I,T)\ge R\,\mathbb E T>0 .
   \quad}                                                            \tag{2}
$$
特别，固定不同子格的两端条件比同子格条件有更大的平均 $T$。对目标只需处理
$$
 \partial_{\log\beta}\log R
    =\frac{\operatorname{Cov}(S,B)}{R}-\mathbb E T
                               +\frac{\mathbb E[ST]}{R}
    \ \le\ \frac{\operatorname{Cov}(S,B)}{R}-\mathbb E T.              \tag{3}
$$
一般的非负矩比较不能直接对 $P_-$ 使用。这里的符号来自单侧荷源 Hessian 在特定带号方向上的零一阶导数。

## 二　带号测试与删去一条副本

令 $z=Y+\mathrm iZ$，$p_i=\epsilon_i/V$，$v=\mathbf1_i+\mathbf1_j$ 为边的两端指标之和（$p$ 用全格点作指标）。固定反向荷源 $v$，在正向荷源为零处用[单侧对数凹](charge.md)式 (1)，沿实向量 $p$ 得
$$
       \langle(p\cdot z)^2(v\cdot\bar z)^2\rangle
                         \le 2\langle(p\cdot z)(v\cdot\bar z)\rangle^2=0 .
                                                                         \tag{4}
$$
确实先在正象限内部用 Hessian 半负定，再连续到原点，故 $p$ 可带号。平面荷守恒只留下反向源同次数项，给出因子二。右端为零，因为交换键两端的格反射保持 $v$，并反转整个 $p$。左端由全局平面转动平均等于
$$
            4\langle P_-^2[(Y_i+Y_j)^2-(Z_i+Z_j)^2]\rangle .
$$

对任意两点 $i,j$，考虑在 $P_-^2$ 外加 $Y_iY_j-Z_i Z_j$。两个新标签彼此连接的所有图完全消去。余图中它们分别连到两个旧标签。若 $i\ne j$ 为近邻，将两个新标签接成一条带标记副本，配对数不变。反向则是在路径上标记一条该边副本并剪断。故
$$
       \frac{\beta}{G_+}\langle P_-^2(Y_iY_j-Z_i Z_j)\rangle
                       =\mathbb E[S k_e(P)] .
$$
若两点相同，删掉两个新标签并把其原搭档配回。反向是在路径上选该点一个配对切开，两种新标签次序，球面分母多一个因子 $N+2n_i$。因此
$$
       \frac1{G_+}\langle P_-^2(Y_i^2-Z_i^2)\rangle
                       =\mathbb E\left[S\frac{2n_i(P)}{N+2n_i}\right] .
$$
重合标签仍按编号计，故包含端点与零步情形。用 $\beta/(2G_+)$ 乘 (4) 中实分量的括号期望即得 (2) 第一个断言。求和得 $\mathbb E[ST]\le0$，再用 $R>0$ 及 $\mathbb E T>0$ 得第二个断言。

修正也可由每边把指数改写成 $\beta|s_i+s_j|^2/2-\beta$ 看出。加的自环项总和为常数 $3\beta V$，对 $S$ 的总协方差为零。把每点两条同址标签作上述剪接，落到路径的自环数在平均中恰给 $T-\ell$，乘 $S$ 后仍成立。因此将剩余项写成 $B$ 并未改动实际热导数。没有由此单独判定 $\operatorname{Cov}(I,\ell)$。

## 三　重入必须补偿的尺度

均匀地在正逆温紧区间上，
$$
          c/V\le G_-\le C/V,\qquad
          G_+\longrightarrow m_*^2/N
$$
（后式对收敛温度列取极限温度的值）。下界只需给定一个子格，另一子格各点独立且条件方差有正下界。上界用[周期红外界](../continuity/endpoint.md)在 $(\pi,\pi,\pi)$ 的 Laplace 特征值 $12$。全盒平均的二阶矩极限见[全穿越](cross.md#六极限)。因此若 $a<b$，$m_*(a)>0=m_*(b)$，有
$$
 \boxed{\quad
    \int_a^b\left[\frac{\operatorname{Cov}(S,B)}{R}-\mathbb E T\right]
                 \frac{d\beta}{\beta}
                \ \ge\ \log\frac{R(b)}{R(a)}
                       \longrightarrow+\infty .
      \quad}                                                         \tag{5}
$$
更具体地，令 $a_\beta,b_\beta$ 为[闭环两种长度](loop.md)的单点、邻点纵横差。在有序温度，
$$
       \lim\frac{\mathbb E T}{V}
                  =\frac{6\beta(a_\beta+b_\beta)}{N+2} >0 .           \tag{6}
$$
把第二节的删边等式中 $P_-$ 改为 $P_+$，图上 $S$ 改为一。由此
$$
    \frac{\mathbb E T}{V}=
      \frac{3\beta}{2G_+}
         \left\langle P_+^2[(Y_i+Y_j)^2-(Z_i+Z_j)^2]\right\rangle
                \qquad(i\sim j).
$$
全盒平均与固定局部读数的联合极限可用固定大窗替换平均再送窗宽至无穷，见[球面分类](../continuity/sphere.md)与[闭环两种长度](loop.md)。在方向 $u$ 的纯态，上式方括号的均值为 $2(a_\beta+b_\beta)(u_Y^2-u_Z^2)$，全盒读数平方为 $m_*^2 u_Y^2$。在方向上积分用 $\mathbb E_u[u_Y^2(u_Y^2-u_Z^2)]=2/[N(N+2)]$ 即得 (6)。

故在有序区内部，(3) 右侧显式减项已达体积阶。即使在两个有序点之间，$\log R$ 的净变化也仅为有界量，不能期待把闭环项一概界成小量。若向右首次失序，真正要排除的是补偿路径项后仍有 (5) 的发散正余量。
