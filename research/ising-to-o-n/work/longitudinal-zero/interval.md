# 全纯角流的两切点和区间公式

[次数速度的散度](gram-current.md)中扣去的非负交量，可以改成同一条源迹上许多段的端距平方。沿迹的重访全部保留。若再投影掉有场平面次数，所得两切点公式只需改一个交比；但改动后的区间系数未必保持原符号。

## 端点和配对

仍在[二分四分量图](fock.md)上，先令 $l,r$ 都支在 $\mathcal B$，不要求它们互相分离。也允许 $l=r$。无场和有场两面的次数分别写 $p,q$，两边波函数的系数分别写 $a_p,c_q$，$b_{ij}=J_{ij}/2$。沿用[次数权](occupancy.md#删去一组次数)
$$
      W(p,q)=\prod_i \frac{p_i!q_i!}{(p_i+q_i+1)!} .
$$
记 $|p|$ 为总次数。游走 $\omega=(v_0,\ldots,v_k)$ 的 $n(\omega)$ 记录各点访问次数，包含两个端点，长度零记一次。令 $b(\omega)=\prod_{a=1}^k b_{v_{a-1}v_a}$。以下用 $\nu=p+q$，对多重指标 $u$ 置
$$
        F_\nu(u)=\prod_i\frac{(\nu_i+1)!}{(\nu_i+u_i+1)!}.
$$

有基本展开，对 $i,j\in\mathcal B$ 及任意非负函数 $H$，
$$
 \begin{aligned}
 &\sum_P W(P,q)\, a_{P-e_i} a_{P-e_j} H(P)\\
   &\qquad=\sum_{p,\omega:i\to j} W(p,q)\,a_p^2 b(\omega)
                           F_{p+q}(n(\omega)) H(p+n(\omega)).
 \end{aligned}                                                       \tag{1}
$$
这是无场 $x$ 平面两个单项式的配对。为核对次数权，暂以独立形式变量 $s_v$ 标记各点次数，用独立标准圆复高斯 $g_v$，令 $x_v=\sqrt{s_v}\,g_v$。取
$$
          \mathbb E\!\left[x_i\bar x_j E_x(x)\overline{E_x(x)}\right].
$$
先按单项式配对得左边系数中的 $\prod P_v!$，尚未乘各点 $q_v!/(P_v+q_v+1)!$。从 $x_i$ 起反复作高斯分部， 当前腿每次在点 $v$ 收取 $s_v$，若接到末端就停止，否则沿对面指数中一条边以 $b_{vw}$ 转移，每次交换两种共轭方向。两端同色，所有到达 $j$ 的游走长度均为偶数，故都可停止。剩余两个指数给 $\prod p_v!a_p^2$，总次数为 $p+n(\omega)$。乘回尚缺的各点阶乘即得 (1)。在任一固定次数下路径有限，所以可作形式计算。最后对非负项求和即可。

用下列正测度，不另作概率归一，
$$
  d\mathcal P_{l,r}(p,q,\omega)=
     \frac{W(p,q)a_p^2c_q^2}{\mathcal Z}
              l_{v_0} r_{v_{2m}} b(\omega) F_\nu(n(\omega)),
   \qquad  \omega=(v_0,\ldots,v_{2m}).
$$
只取两端属于 $\mathcal B$ 的游走。由 (1) 及[单色端点 (1)](gram-current.md#单色端点)，它的质量为 $2 l^\top K r$。

## 两个切点

记 $X^l(f)=\sum_{i\in\mathcal B} f_i X_i^l$。在路径上简记
$f_a=f_{v_{2a}}$，$g_a=g_{v_{2a}}$，$0\le a\le m$。置
$$
      d_0 f=f_0,\quad d_a f=f_a-f_{a-1}\quad(1\le a\le m),\qquad
      d'_m g=g_m,\quad d'_b g=g_b-g_{b+1}\quad(0\le b<m).
$$
对 $0\le a\le b\le m$，写
$$
 L_a=\sum_{c<2a}e_{v_c},\quad
 R_b=\sum_{c>2b}e_{v_c},\quad
 M_{ab}=n(\omega)-L_a-R_b .
$$
即两边段均不含各自切点，中段含切点。令 $N=\nu+n(\omega)$，定义
$$
       W_{ab}=
                  \prod_i
          \frac{(N_i+1)!\,(N_i-L_{a,i}-R_{b,i}+1)!}
               {(N_i-L_{a,i}+1)!\,(N_i-R_{b,i}+1)!}.
$$
则
$$
  \boxed{\qquad
       \frac{\langle X^l(f),X^r(g)\rangle}{\mathcal Z}
           =\int\sum_{0\le a\le b\le m}
                           W_{ab}\,d_a f\,d'_b g\,d\mathcal P_{l,r} .
            \qquad}                                                  \tag{2}
$$
这里 $f,g$ 取实。特别 $W_{0b}=W_{am}=1$，前后两段点集不相交时 $W_{ab}=1$。

由[全纯散度的递推](fock.md#只读总次数的速度)，$X^l(f)$ 在次数 $P,q$ 的系数为
$$
 \begin{aligned}
 c_q\sum_{i\in\mathcal B}a_{P-e_i}\bigg[
 l_i f_i+\sum_{\substack{j\in\mathcal B\\ k\in\mathcal A}}
        b_{ik}b_{kj}(f_i-f_j)
                  \frac{\phi_j^l(P+q+e_k)}{P_k+q_k+2}\bigg].
 \end{aligned}                                                       \tag{3}
$$
确实次数上升项为 $(P_i+q_i+1)\phi_i^l(P+q-e_i)f_i$，代入两次递推后，第二步转到 $j$ 的一项要与从 $j$ 的散度得到的 $-f_j$ 相加。含 $l_k$ 的项因 $k\in\mathcal A$ 消失。

对方括号再用无限游走展开，恰是所有从左源到 $i$ 的偶长度前段，收取 $d_a f$、边积、源权及 $F_{P+q}(L_a)$。后段同理，接上时反向。把两系数相乘后用 (1)，中段游走从 $i$ 到另一切点，$P=p+M_{ab}$。除去实际完整游走已含的阶乘后还要乘
$$
      \frac{F_\nu(M_{ab}) F_{\nu+M_{ab}}(L_a)
                             F_{\nu+M_{ab}}(R_b)}{F_\nu(n(\omega))}
                       =W_{ab}.
$$
这也覆盖两个切点相同时的零长度中段。全部展开绝对收敛，例如对 (3) 把差值改成绝对值，方括号在固定图上有一致界，因 $\phi_i^l$ 有固定图上界。再按 (1) 求和并对两份系数用 Cauchy 即可。

## 非负区间系数

对 $1\le a\le b<m$ 定义
$$
           C_{ab}=W_{ab}-W_{a-1,b}-W_{a,b+1}+W_{a-1,b+1}.
$$
则 $C_{ab}\ge0$。对固定 $N$，每个点的阶乘交比随 $L_{a,i}$ 和 $R_{b,i}$ 各自不减，混合单位差也非负。例如将 $L_{a,i}$ 增加一给出的倍数为
$(N_i-L_{a,i}+1)/(N_i-L_{a,i}-R_{b,i}+1)$，它至少为一并随 $R_{b,i}$ 不减。各点相乘再作任意多步增量，性质保持。

在 (2) 中用
$$
    W_{cd}=1+\sum_{1\le a\le c\le d\le b<m}C_{ab}.
$$
同一剖面 $g=f$ 时得到
$$
 \boxed{\begin{aligned}
  \frac{2\langle X^l(f),X^r(f)\rangle}{\mathcal Z}
     =\int \bigg[&f_0^2+f_m^2+\sum_{j=1}^m (f_j-f_{j-1})^2\\
                &+\sum_{1\le a\le b<m} C_{ab}
            \left\{\sum_{j=a}^{b+1}(f_j-f_{j-1})^2-
                              (f_{b+1}-f_{a-1})^2\right\}\bigg]d\mathcal P_{l,r}.
 \end{aligned}}                                                      \tag{4}
$$
确实区间内两点乘积的和等于
$-\sum_{a\le i<j\le b+1}(f_i-f_{i-1})(f_j-f_{j-1})$。
常数一项则按 $\sum_{d\ge c} d'_d f=f_c$ 望远镜。这是一条逐区间的等式。若两段只在同一点重访产生额外系数，区间端点可能很近，不能只用 $C_{ab}\ge0$ 断言所有修正项非正。

## 先投影掉场平面

把 $X^l(f)$ 和 $X^r(g)$ 都投影到[只读无场面](occupancy.md#只用无场平面的全纯测试)的子空间 $\mathscr K$，结果记作 $\overline X^l(f),\overline X^r(g)$。以
$$
          B'_p=B_p/\prod_i p_i!
              =\sum_q c_q^2 \prod_i\frac{q_i!}{(p_i+q_i+1)!}
$$
为次数权，则 (2)、(4) 在投影后的两向量上成立，只须在 (2)、(4) 中将 $W_{ab}$ 及其混合差改用
$$
       \boxed{\qquad
         \overline W_{ab}=
            \frac{B'_{P+L_a} B'_{P+R_b}}
                 {B'_P B'_{P+L_a+R_b}},
                 \qquad P=p+M_{ab}.
             \qquad}                                                 \tag{5}
$$
其中 (3) 是投影前的中间式，投影时应将方括号按 $\mathbb P_P$ 平均。正是因为
$$
     \mathbb E_{P}\, F_{P+q}(L)=B'_{P+L}/B'_P ,
$$
前后段的两个阶乘因子分别换成这两个均值，再除以将两个访问表合并后的均值，才得到 (5)。中段仍用 (1)，完整路径的 $q$ 可在 $\mathcal P_{l,r}$ 中求和。这里的投影不同于先投影速度再取散度，但因 $D_{i,x}$ 保持 $\mathscr K$，它们在最后再投影之后相同。

由此 (4) 在投影后仍有明确的区间读数。式 (5) 的混合差一般不再能用上节逐点阶乘比较。以下给出一个只看次数权的算例。

取只有一条边的两点图，$h=0$。此时
$$
  B'_{(p_1,p_2)}
     =\sum_{k\ge0}\frac{b^{2k}}{(p_1+k+1)!(p_2+k+1)!}.
$$
对于 $b>0$，
$B'_{P+e_1}B'_{P+e_2}<B'_P B'_{P+e_1+e_2}$。事实上后式除以 $(B'_P)^2$ 的差就是按 $k$ 的概率权取两个同向严格递减函数
$(P_i+k+2)^{-1}$ 的协方差。故 (5) 中两个不交的单点增量也可使交比小于一。此算例只涉及次数权的单位差，不声称是两个源都正时完整单条迹的反例。

在判据中，投影后每一侧的**速度**已有[线性上界 (3)](occupancy.md#删去一组次数)。若用它们的散度投影来控制交量，仍需处理 (5) 不同点之间的作用。当前只给出了完整的交比和区间公式。
