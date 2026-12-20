# Q1　用一个横向正二次型精确合并温度响应

在[同址标签](contact.md)的有限偶周期立方体上，$q\ge1$，$M_q=\langle\bar X^{2q}\rangle$，自旋倾斜期望为 $\langle\cdot\rangle_q$，图期望为 $\mathbb E_q$。标量 $P$ 是所有标签路径的普通格边总步数。记 $n_i$ 为全部配对数，$v_i$ 为属于标签路径的配对数，含端点，定义
$$
    \tau=\sum_i\frac{2v_i}{N+2n_i},\qquad
    \lambda_q=\frac{\mathbb E_qP}{\mathbb E_q\tau}.
$$
$Y$ 是与 $X$ 正交的单位分量。对任一分量 $F$ 定义
$$
  Q_F=\frac1V\sum_i F_i^2,\qquad
  A_F=\frac\beta V\sum_{ij}F_i F_j,\qquad
  H_F=\lambda_q Q_F-A_F
     =(\lambda_q-3\beta)Q_F+\frac{\beta}{2V}\sum_{ij}(F_i-F_j)^2 ,
$$
每条无向近邻边只计一次。

## 一　结论

对所有有限盒、所有 $q\ge1$，
$$
 \boxed{\begin{gathered}
    3\beta\le\lambda_q\le N/2+3N(1+\beta),\\
    \frac1q\partial_{\log\beta}\log M_q
     =-\frac{NV}{q}\big(\langle H_Y\rangle_q-\langle H_Y\rangle\big)
     =-\frac{NV}{q}\big(\mathbb E_q\langle H_Y\rangle_v
                                             -\langle H_Y\rangle\big).
 \end{gathered}}                                                      \tag{1}
$$
右端下标 $v$ 指按标签路径访问表删路后的零场自旋律，每点升至 $N+2v_i$ 维，仍只用前 $N$ 维相互作用。$\lambda_q$ 每次按原温度的图律选定，右边没有对它求导。若取 $q\to\infty,\ q=o(V)$，由[矩的极限](contact.md#三让标签数增长)，$M_q^{1/q}\to m_*^2$。固定 $q$ 时用全盒球面极限，同样能区分有序与失序。

故若 $\alpha<\theta$，$m_*(\alpha)>0$，则对任一上述选法，
$$
 m_*(\theta)=0\quad\Longleftrightarrow\quad
  \int_\alpha^\theta\frac Vq
       \big(\mathbb E_q\langle H_Y\rangle_v-\langle H_Y\rangle\big)
                     \frac{d\beta}{\beta}\longrightarrow+\infty .      \tag{2}
$$
左侧所检验的失序包括磁化率无穷。此处一个分量的正二次型已包含路径与闭环的全部补偿。没有把删路对能量的影响估成绝对值再同路径长度比较。

## 二　两种剪接

剪开一条副本，改加一对 $X$ 标签再减去改加一对 $Y$ 的结果，闭环部分消去。对点上配对剪开时多出两个次序和单点分母。由[剪接计数](alternating.md#二带号测试与删去一条副本)得到
$$
 \frac{\mathbb E_qP}V=\langle A_X-A_Y\rangle_q,\qquad
 \frac{\mathbb E_q\tau}V=\langle Q_X-Q_Y\rangle_q .                  \tag{3}
$$
原先有 $2q$ 枚同色标签时证明仍成立。两个新 $X$ 若分别接到旧标签，接回后确定一条带标记路径。两个新 $Y$ 只能互接。故 $\langle H_X\rangle_q=\langle H_Y\rangle_q$，其余各轴再由对称相等。对原律也相等。各轴 $H$ 之和是 $\lambda_q-\beta U/V$，其中 $U$ 为近邻点积总和。两律相减给出 (1) 第一等式。

在 $\bar X^{2q}$ 之外再插仅用 $Y$ 轴的多项式。原来的标签必两两接成路径，不会接到这些新标签。给定全部原标签路径并删去它们，余下的球面分母按[逐环分解](partition.md#二删环与另一轴的全部观测)从 $N+2v_i$ 起算，故该多项式的倾斜均值正好是残图自旋均值的平均。取 $H_Y$ 得第二等式。

## 三　正二次型的下界

事实上在 $\bar X^{2q}$ 倾斜的有限盒中对每个实零和测试 $p$ 有
$$
                \langle X(p)^2-Y(p)^2\rangle_q\le0 ,
                   \qquad X(p)=\sum_i p_iX_i .                     \tag{4}
$$
令 $z=X+\mathrm iY$，$z(f)$ 为整盒均值（$f_i=1/V$）。反荷源固定为 $f$，在正荷源 $w$ 上对配分先取 $q-1$ 次沿 $f$ 的导数。由[荷源定理](charge.md)式 (1)，所得函数的对数 Hessian 半负定，连续到 $w=0$，因函数在那里严格正。沿 $p$ 的一阶项由平移不变性为零。二阶项按荷平衡只留下一项，故
$$
           \langle z(p)^2 z(f)^{q-1}\overline{z(f)}^{q+1}\rangle
                                      \le0 .
$$
将 $(\Re z(f))^{2q}\Re(z(p)^2)$ 关于共同角度平均，积分只留下此实期望乘 $2^{-2q}\binom{2q}{q-1}>0$，即证 (4)。特别，原图逐轴等方，加入高阶纵向标签后，任意非零频率上纵向模的二阶矩都不超过横向模。

对 $p=\delta_i-\delta_j$ 求和，用 (3) 即得 $\mathbb E_qP\ge3\beta\mathbb E_q\tau$。另有 $v_i\ne0$ 时 $n_i\ge1$ 和 $\sum_i v_i=P+q$，所以
$$
           \lambda_q\ge \frac{N+2}2
                          \frac{\mathbb E_qP}{\mathbb E_qP+q}.        \tag{5}
$$

## 四　上界与标签数无关

记 $t_i=2v_i/(N+2n_i)$，$k_i$ 为接触该点的边副本数，$l_i$ 为该点标签数。因 $2n_i=k_i+l_i$，$t_i\le1$，得
$$
    P+q=\frac N2\tau+\frac12\sum_i(k_i+l_i)t_i
              \le\frac N2\tau+\frac12\sum_i k_i t_i+q .
$$
要对 $t_i$ 加权后的 $k_i$ 作一致估计。在 (3) 第二式只取单点，用共同旋转的分部积分，
$$
 M_q\mathbb E_q t_i
   =\langle\bar X^{2q}(X_i^2-Y_i^2)\rangle
   =2q\langle\bar X^{2q-1}\bar Y X_iY_i\rangle .                      \tag{6}
$$
这对每条边用任意不同强度也成立，因为共同转动不动各边。逐边取幂系数即使再带 $k_i$ 也保留等式。

右端是非负系数的分量标签之和。固定每枚标签的位置和各坐标绝对值，在边上按分量展开，积分各点符号。可行性只限制奇偶，故给定所有边各色奇偶后，每个副本数是 Poisson 变量条件于给定奇偶，原参数 $u$ 至多为 $\beta$。均值分别是 $u\tanh u$ 与 $u\coth u$，均不超过 $1+\beta$。因此
$$
           \mathbb E_q[k_i t_i]\le6N(1+\beta)\mathbb E_q t_i .
$$
代回即得 (1) 上界。这个论证没有对每点有几个标签作任何先验限制。

## 五　有序极限与尚需的单侧界

在固定有序点，对任意固定 $q$，或 $q\to\infty,\ q=o(V)$，
$$
         \lambda_q\ \longrightarrow\ \frac{3\beta b}a ,
                 \qquad 3\beta\le \frac{3\beta b}a
                    \le N/2+3N(1+\beta).                             \tag{7}
$$
固定 $q$ 时用[同址式 (3) 的证明](contact.md#二路径和闭环的精确分配)，(3) 两个右端分别趋于 $2q(3\beta b)/(N+2q)$ 与 $2qa/(N+2q)$。增大标签数时用[经验态选择](localpair.md#四同址的阶乘矩)，两式分别趋于 $3\beta b$ 与 $a$。这里 $a\ge m_*^4>0$。特别，所得 $H_Y$ 在纯态极限的均值不再随磁化方向改变。有限盒的 (1) 已经精确，不需要估计 (7) 的收敛速度。

还可直接看两种符号相反的效应。删去路径后某点升维，半径损失的平均恰为
$$
  \langle Q_Y\rangle-\mathbb E_q\langle Q_Y\rangle_v
                 =\frac{\mathbb E_q\tau}{NV}.
$$
这是 (3) 和各轴平方和为一的结果。故 $H_Y$ 中的非负质量项的变化方向已定，剩下的是横向梯度平方的增加能否超过这部分。即使二次型半正定，也不能逐环境把梯度平方的期望排序。只要能沿一列 $q$ 在 (2) 控制两项合计增加的变温积分为 $O(q/V)$（只需上界），便能排除重入。
