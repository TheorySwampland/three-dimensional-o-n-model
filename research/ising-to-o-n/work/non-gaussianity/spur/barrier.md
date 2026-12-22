# 首根上冲时的双臂损失

**研究推导，待复核。** 采用[前缀的秩一方向](direction.md)的有限零场球面图和实轴记号。下文 $X^a$ 代表任一同样规范的实色，$z=X^1+\mathrm i X^2$。固定当前图，先不取极限。令 $f\ge0$，$u,v\ge0$，
$$
 \begin{gathered}
    V=V(f,f),\quad W_u=V(u,f)>0,\quad W_v=V(v,f)>0,\qquad
           d=V^2-\langle X^1(f)^4\rangle/3,\\
    B(u,v)=\tfrac18\langle z_u z_v\bar z_f^2\rangle,\qquad
       D_u=V-\frac{B(u,f)}{W_u},\qquad
       J(u,v)=\frac{B(u,v)}{W_u W_v}.
 \end{gathered}
$$
$B$ 是两条指定普通桥 $u\to f,v\to f$ 的联合质量，因两种配对相同且每对复内积为二。$J$ 是这份质量与两条各在原图抽取的质量乘积之比。$D_u$ 是单桥以后同窗方差在均值上的损失。只要求 $W_u,W_v$ 为正，不要求离零有间隔。

## 有限图的不等式

当 $d>0$ 时，置 $r_u=D_u/\sqrt d$。则
$$
 \boxed{\begin{aligned}
     &0\le r_u\le1,\qquad 0\le J(u,u)\le1-r_u^2,\\
     &|1-J(u,v)-r_u r_v|^2\le
         (1-r_u^2-J(u,u))(1-r_v^2-J(v,v)).
 \end{aligned}}                                                     \tag{1}
$$
两行都允许一般非负窗。

由[同号二腿型](mixed.md#同号两腿的双线性型)，$W_u W_v-B(u,v)$ 是逐项非负的半正定型，且在 $f,f$ 上取值 $d$，在 $u,f$ 上是 $W_u D_u$。投掉 $f$ 的一维方向，再除以 $W_u W_v$，所得正半定核为 $1-J(u,v)-r_u r_v$，这给出这两行。

## 单点时的下界

以下取 $u=\mathbf1_x$，$X_x$ 的全部分量组成的自旋向量长度为 $r_x^{\rm spin}$。有
$$
             J(u,u)\ \ge\
                \frac{W_u^2}{(r_x^{\rm spin})^2 V}
                  =\frac{W_u^2}{N V(u,u)V}.                         \tag{2}
$$
证明时给定除第一、二轴以外的全部坐标。设两轴平面内的长度为 $p_j$，条件方向为 $\xi_j=e^{\mathrm i\theta_j}$，角度服从铁磁 XY。记角期望为 $E_\theta$。对 $a_j=f_j p_j$，置
$$
   A=\sum_j a_j E_\theta(\xi_j\bar\xi_x),\qquad
   B=\sum_{jk}a_j a_k E_\theta(\xi_j\xi_k\bar\xi_x^2),\qquad
   C=\sum_{jk}a_j a_k E_\theta(\xi_j\bar\xi_k).
$$
有 $A^4\le B C$。确实在[双角 Gram 式 (3)](../../infrared/sharpness/flow.md#平方恒等式)中取整数电荷表 $j+k-2x$ 和 $j-k$，两者奇偶相同。它们的内积就是 $E_\theta(\xi_j\bar\xi_x)E_\theta(\xi_k\bar\xi_x)$，两个平方范数分别为 $B,C$ 内对应的角矩。用权 $a_j a_k$ 取直和并作 Cauchy 即得。

现有
$$
    2W_u=\mathbb E p_x A,\qquad
       8B(u,u)=\mathbb E p_x^2 B,\qquad 2V=\mathbb E C.
$$
因此
$$
     4W_u^2\le\mathbb E p_x^2\sqrt{BC}
         \le (8B(u,u))^{1/2}
                    \left(2(r_x^{\rm spin})^2 V\right)^{1/2}.
$$
平方整理即 (2)。这一步未使用各组平方振幅有序。

## 任意弱起端桥上的结论

回到[秩一方向](direction.md)的序列，初始方差一且初始亏损趋零，终点窗 $f$，当前剩余图 $q_\tau$，活动点 $x_\tau$。用当前图读 (1)、(2)，$u=\mathbf1_{x_\tau}$。记首根参数为 $a_\tau$，任取固定 $\eta>0$，以下上确界只在未结束且 $a_\tau\ge\eta$ 的前缀上取，空集取零。则依概率
$$
 \boxed{\qquad
       \sup_\tau\left[
         J(u,u)+\frac{W_u^2}{V(u,u)}
          +\sup_{v\ge0:W_v>0}|J(u,v)-(1-r_v)|
                          \right]\longrightarrow0 .
        \qquad}                                                     \tag{3}
$$
确实由[单根结论](single.md)，在这些前缀上一致有 $V=1+a_\tau+o_{\mathbb P}(1)$，$d=a_\tau^2+o_{\mathbb P}(1)$，且 $V$ 一致紧。$B(u,f)/W_u$ 是给定前缀的末图方差预测，由[弱腿末图 (1)](../unmarked/extra/weak.md#结论)与鞅极大不等式一致趋一。因此 $r_u$ 一致趋一，(1)、(2) 给出结论。

特别地，若取任一这样的前缀再读到终止，在其余量上重取**同一旧活动点**到 $f$ 的响应，和停下时该响应之比的条件期望正是 $J(u,u)$，因为两条路径的配分比相消。故出现上冲时，后续一条桥虽恢复固定磁窗的二点，却必须使这根局部腿的相对响应趋零。现有末图估计没有对此处的局部腿作相对下界。
