# 两副本重叠的全部指数矩与单窗口大场增压

## 等价判据

固定整数 $N\ge1$，其中 $N=1$ 指 Ising 自旋。考虑一列有限零场铁磁单位球面图，允许采用其有限窗口的弱极限。在每张图中取 $n$ 个非负线性组合 $Y_i$，$n$ 可随图改变。$Y'$ 为独立副本，置
$$
 \begin{gathered}
   G_{ij}=\mathbb E Y_i^1 Y_j^1,\qquad
     v_i=\left(\sum_j G_{ij}^2\right)^{1/2},\qquad
           L=\operatorname{Tr}G^2=\|v\|_2^2,\\
   X_a=\sum_i a_iY_i^1,\qquad
   S=\sum_i Y_i\cdot Y_i',\qquad
   S_{12}=\sum_i (Y_i^1Y_i^{\prime 1}+Y_i^2Y_i^{\prime 2}).
 \end{gathered}
$$
上标数字标示实分量。$N=1$ 时略去 $S_{12}$ 及第 2 项。记 $\sup$ 为对整列取上确界。以下条件等价。

1. 对每个 $t>0$，$\sup\mathbb E e^{tS}<\infty$。
2. 对每个 $t>0$，$\sup\mathbb E e^{tS_{12}}<\infty$。
3. $\sup L<\infty$，且仅用上述一列指定的 $v$ 就有
$$
               \lim_{r\to\infty}\sup
                     \frac{\log\mathbb E e^{rX_v}}{r^2}=0 .            \tag{1}
$$
4. $\sup L<\infty$，且
$$
               \lim_{r\to\infty}\sup\sup_{\|a\|_2\le1}
                     \frac{\log\mathbb E e^{rX_a}}{r^2}=0 .
$$
第 4 项的 $a$ 可带任意符号。两份模型独立同分布且各自关于整体反号对称，前两项取绝对值的指数矩也一样。没有要求 $G$ 具有谱隙，也没有要求 $G$ 的平方谱尾一致消失。

这里 $v$ 无需再单位化。更一般地，可用任一非负列替代第 3 项中的 $v$，只要其二范数一致有界并且它逐项控制行二范数到固定倍数。若 $G$ 有零行，相应 $Y_i$ 几乎处处为零，直接略去。

## 必要性

展开两层指数矩。每个坐标列表给单层矩的平方，故
$\mathbb E e^{tS_{12}}\le\mathbb E e^{tS}$。反向，将 $S$ 写成所有二分量重叠的平均乘 $N/2$，由凸性及旋转对称得
$\mathbb E e^{tS}\le\mathbb E e^{NtS_{12}/2}$。又 $\mathbb E S_{12}^2=2L$。

Ising 情形直接有 $\mathbb E S^2=L$。若全重叠满足所述指数矩界，对任意实列 $a$ 用 Cauchy 不等式比较指数级数，得到
$$
      \mathbb E e^{r X_a}
          \le (\mathbb E e^{t S})^{1/2}
                         \exp\big(r^2\|a\|_2^2/(2t)\big).
$$
确实在第 $k$ 阶，把各个有序坐标列表的矩乘 $t^{k/2}/\sqrt{k!}$，余下权重的平方和再对 $k$ 求和，恰为第二个因子的平方。先送 $r\to\infty$，再送 $t\to\infty$ 即得第 4 项，也得到第 3 项。

## 一层高斯化的证明

以下令 $X=(Y_i^1)_i$，$\Gamma$ 为与之独立的协方差 $G$ 的中心实高斯列。每个长度 $2k$ 的有序标签列表 $I$ 都有
$$
               0\le\mathbb E X_I\le A^k\mathbb E\Gamma_I .
$$
Ising 可由[电流切换与逐次配对](../../os/cluster.md)取 $A=1$，$N\ge2$ 由[标号矩比较 (5)](capacity-wick.md#实标号与重叠)取 $A=e$。这里只用一个实分量。写 $S_1=X^\top X'$，$Q(H)=X^\top H X$。将一个副本按上述矩界换成高斯，类似[一层高斯化](../pole.md#一层高斯化)，有
$$
 \begin{aligned}
       \mathbb E e^{t S}
          &\le\mathbb E e^{Nt S_1}
            \le\mathbb E e^{\sqrt A\,Nt X^\top\Gamma}
              =\mathbb E e^{\lambda Q(G)/2},
                 \qquad \lambda=A N^2 t^2 .
 \end{aligned}
$$
第一步用凸性，第二步在 $2k$ 阶将 $(\mathbb E X_I)^2$ 界为 $A^k\mathbb E X_I\mathbb E\Gamma_I$，奇数阶为零。

设 $\|v\|_2\le C$ 且逐行有 $\sum_j G_{ij}^2\le C^2 v_i^2$，可取 $C\ge1$。置 $E=(G-M v v^\top)_+$，逐项取正部。则
$$
        \|E\|_{\rm HS}^2\le L,\qquad
        \|E\|_{\rm op}\le C^2/M .
$$
事实上 $E_{ij}v_j\le G_{ij}^2/(Mv_i)$，故 $Ev\le C^2 v/M$，再按 $v$ 作对角相似变换即可。$E$ 的矩阵元非负，未必半正定。由展开后的每个 $X$ 矩均非负，用逐项比较 $G\le M vv^\top+E$，再用 Cauchy 不等式，
$$
     \mathbb E e^{\lambda Q(G)/2}\le
         \big(\mathbb E e^{\lambda M X_v^2}\big)^{1/2}
         \big(\mathbb E e^{\lambda Q(E)}\big)^{1/2} .
$$
取 $M=1+4A\lambda C^2\sqrt{\sup L}$。对第二个期望再次逐项用矩比较，
$$
 \begin{aligned}
      \mathbb E e^{\lambda Q(E)}
       &\le\mathbb E e^{A\lambda\Gamma^\top E\Gamma}\\
       &=\det(I-2A\lambda G^{1/2} E G^{1/2})^{-1/2}
            \le \exp(2A\lambda L).
 \end{aligned}
$$
这里 $2A\lambda\|G^{1/2} E G^{1/2}\|_{\rm op}\le1/2$，所以高斯积分与其指数展开绝对收敛。行列式估计使用
$\|G^{1/2} E G^{1/2}\|_1\le\|G\|_{\rm HS}\|E\|_{\rm HS}\le L$，其中左边是迹范数。例如由 Schatten 范数的 Hölder 不等式取指数 $4,2,4$ 即得。

对第一个期望，取一个标准实高斯 $\xi$，有
$$
                \mathbb E e^{\lambda M X_v^2}
                   =\mathbb E_{\xi}\mathbb E
                      e^{\sqrt{2\lambda M}\,\xi X_v}.
$$
由 (1)，给定 $\lambda,M$，对充分大的 $|\xi|$，内层期望一致不超过 $e^{\xi^2/4}$。有界区间内用上述矩估计或非负偶幂系数即可。故两个因子都一致有界，证明第 3 项推出第 1 项。至此完成等价判据。

## 定量形式

令 $P(s)=\log\mathbb E e^{\sqrt{2s}X_v}$。$P(s)/s$ 在 $s>0$ 不增。对 $N\ge2$ 由[一元乘积 (4)](charge-ring.md#非负源的严格收缩)成立，对 Ising 由[单方向 Lee–Yang 乘积](../../loop/overlap.md)成立。因此只须在某个 $s>0$ 知道 $P(s)/s\le a$，就有
$$
                   P(b)\le a(s+b)\quad (b\ge0).
$$
若 $a\lambda M\le1/4$，上面的标量高斯积分至多为 $\sqrt2\,e^{as}$。于是对 $t\ge1$ 有单尺度判据
$$
   \boxed{\qquad
        \frac{P(s)}s\le c\,t^{-4}
               \quad\Longrightarrow\quad
        \log\mathbb E e^{t S}\le C'(t^2+s t^{-4}) .
         \qquad}                                                       \tag{2}
$$
常数只依赖 $C,N$ 及 $L$ 的一致上界。特别地，若对 $s\ge1$ 有 $P(s)\le C_0 s^{1-\alpha}$，$0<\alpha<1$，可取 $s$ 为充分大常数乘 $t^{4/\alpha}$，得到 $O(t^2+t^{4/\alpha-4})$ 的重叠对数矩母函数界。

## 非负源的另一种证明

下面在 $N\ge2$ 给出直接估计平面荷张量的方法。它还导出一个适用于一般非负张量的 Hilbert–Schmidt 比较。该部分的公式重新编号。

### 非负源与张量矩

以下假定第 3 项。置
$$
    Z_i=(Y_i^1+\mathrm iY_i^2)/\sqrt2,\qquad
    F(p,q)=\mathbb E\exp(p\cdot Z+q\cdot\bar Z),\qquad p,q\ge0 .
$$
沿用[有向荷环](charge-ring.md#对称张量)的记号，对有序 $k$ 元列表 $A,B$ 定义
$$
       T_k(A,B)=\mathbb E[Z_A\bar Z_B]/k!,\qquad
                Z_A=\prod_{i\in A} Z_i .
$$
于是
$$
       \mathbb E e^{t S_{12}}
                      =\sum_{k\ge0} t^{2k}\|T_k\|_{\rm HS}^2 .        \tag{2}
$$
目标是让右边的系数有任意小的指数上界。

所需的三个源性质如下。

* $F$ 的系数非负，只有两类荷总次数相同的项。因此
  $F(sv,v)=\mathbb E e^{\sqrt{2s}\,X_v}$。
* 固定一组非负源，$\log F$ 对另一组在整个非负正交体上凹，其 Hessian 逐项非正。前者可对[普通实稳定逼近](charge-pole.md#平面荷与普通实稳定性)在正实点沿任意实方向限制。所得一元多项式根全实，因为最高次齐次化关于每个严格正方向双曲，把该正实点作为双曲方向，再用齐次性即可。下面另给出包含非齐次项的说明。
* 对任意 $p,q\ge0$，按[正荷逐次比较](capacity-wick.md#固定负荷源)，
$$
       T_k q^{\otimes k}
          =\nabla_p^k F(0,q)\le \nabla_p^k F(p,q)
                   \le F(p,q)(\nabla_p\log F(p,q))^{\otimes k}.        \tag{3}
$$
所有张量不等式逐项理解，且 $0\le\nabla_p\log F(p,q)\le Gq$。

具体核对第二项。设 $P$ 为任一非负系数的实稳定逼近，次数为 $l$。齐次化 $H(X,w)=w^lP(X/w)$ 关于 $(e,0)$ 双曲，其中 $e$ 是任意严格正向量。因为 $w$ 取非零实数时，沿 $e$ 的每条实直线的根全实，$w=0$ 由连续性。$H(e,w)>0$ 在 $0\le w\le1$ 成立，故[双曲方向沿分支移动](../../continuity/cone-heat.md#三个实根事实)说明 $(e,1)$ 也为双曲方向。于是 $P(e+t a)=H((e,1)+t(a,0))$ 对任意实 $a$ 只有实根，故 $\log P$ 在 $e$ 的二阶方向导数非正。Hessian 逐项符号另由稳定性给出。由复紧逼近和 $F$ 在实非负源处严格正，两种结论均通过极限并延拓到边界。

### 除去大矩阵元

以下统一假定 $v$ 在保留的点上严格正，$\|v\|_2\le C$，且
$\sum_j G_{ij}^2\le C^2 v_i^2$。对 $M>0$ 取逐项正部
$$
             E=(G-M v v^\top)_+ .
$$
那么
$$
       \|E\|_{\rm HS}^2\le L,\qquad
       Ev\le (C^2/M)v,\qquad \|E\|_{\rm op}\le C^2/M .                \tag{4}
$$
确实，若 $E_{ij}>0$，则 $E_{ij}v_j\le G_{ij}^2/(M v_i)$。逐行求和后，再按 $v$ 作对角相似变换，用最大行和控制谱半径即得 (4)。这一步即使某一列由很少数大元素占据也有效。

取 $s>0$，置
$$
          w^0=\nabla_p\log F(sv,v).
$$
则 $0\le w^0\le Gv$，且由凹性和 $F(0,v)=1$，
$$
               v^\top w^0\le s^{-1}\log F(sv,v)=o(1)
                         \quad(s\to\infty),
$$
其中小量对整列一致。由逐行 Cauchy 不等式，$Gv\le C^2 v$。于是
$$
      \|w^0\|_2^2\le C^2 v^\top w^0
         \le C^2 s^{-1}\log F(sv,v)=o(1).                            \tag{5}
$$

### 一个统一的二次型

给定 $M>0$ 和 $\eta>0$，取固定的大 $s$，使
$$
           \log F(sv,v)\le s\eta,\qquad \|w^0\|_2\le\eta
$$
统一成立。置 $u=v+w^0/\eta$，于是 $\|u\|_2\le C+1$。对任意非负 $q$，先按 $u^\top q=1$ 归一化。利用第二组源的凹性，在 $v$ 作切线比较。由荷平衡和两组源的交换对称，
$\nabla_q\log F(sv,v)=s w^0$。因而
$$
        \log F(sv,q)\le\log F(sv,v)+s(w^0)^\top(q-v)\le2s\eta.
$$
再对第一组源使用凹性，令 $w=\nabla_p\log F(sv,q)$，得
$$
   v^\top w\le2\eta,\qquad
   0\le w\le Gq\le Mv+Eq,\qquad
   \|w\|_2^2\le 2M\eta+\|w\|_2\|Eq\|_2.
$$
因此 $\|w\|_2^2\le 4M\eta+2\|Eq\|_2^2$。由 (3) 并恢复 $q$ 的齐次性，得到
$$
 \boxed{\qquad
  \|T_k q^{\otimes k}\|_2^2
      \le e^{4s\eta}(q^\top H q)^k,\qquad
           H=4M\eta\,u u^\top+2 E^\top E,\qquad q\ge0 .
       \qquad}                                                        \tag{6}
$$
矩阵 $H$ 半正定且逐项非负，有
$$
   \|H\|_{\rm op}\le 4M\eta(C+1)^2+2 C^4/M^2,\qquad
   \operatorname{Tr}H\le4M\eta(C+1)^2+2L.
$$
先取 $M$ 大，再取 $\eta$ 小，最后才按 (5) 选 $s$。由此能让算子范数任意小，同时使迹一致有界。

### 从非负方向到 Hilbert–Schmidt 范数

这里给出适用于一般非负张量的估计。对固定 $k$ 令 $T(A,B)\ge0$，并且关于有序列表 $B$ 的排列对称。假设一个逐项严格正的实对称半正定矩阵 $H$ 满足
$$
                 \|Tq^{\otimes k}\|^2\le D(q^\top H q)^k,\qquad q\ge0.
$$
则
$$
 \boxed{\quad
     \sum_A T(A,B)^2\le D\,\frac{e^{2k}}{k!}\operatorname{per}H_{B,B},
       \qquad
     \|T\|_{\rm HS}^2\le D\, e^{2k} h_k(H).
      \quad}                                                         \tag{7}
$$
这里 $h_k(H)$ 是 $H$ 特征值的 $k$ 次完全齐次对称多项式，$h_0=1$。

设 $B$ 的不同标签出现次数为 $b_i>0$。将 $q$ 限制在这些标签上。由于各项非负，保留 $B$ 及其重排，得到
$$
      \left(\frac{k!}{\prod b_i!}\right)^2
           \sum_A T(A,B)^2
       \le D\inf_{q>0}\frac{(q^\top H q)^k}{\prod q_i^{2b_i}} .        \tag{8}
$$
令 $K=H_{B,B}$，按 $B$ 中的重数复制行列。把每个 $q_i$ 写成相应 $b_i$ 个变量 $y_j$ 的和。各组和固定时，组内取等使乘积最大，故 (8) 中下确界等于
$$
     \frac1{\prod b_i^{2b_i}}
             \inf_{y>0}\frac{(y^\top K y)^k}{\prod_{j=1}^k y_j^2}.
$$
存在 $y>0$ 满足 $y_j(Ky)_j=1$，可极小化
$\tfrac12 y^\top K y-\sum_j\log y_j$。矩阵半正定、对角严格正且逐项非负，所以目标在正正交体内趋于无穷远或靠近边界时趋于正无穷。此时
$D_y K D_y$ 是双随机矩阵，$D_y=\operatorname{diag}(y)$。将其各行的一次式相乘，容量为一，由行内带权算术几何均值不等式及列和为一即得。[容量下界 (4)](capacity-wick.md#容量计算) 故给出
$$
        \Big(\prod_j y_j^2\Big)\operatorname{per}K
                               =\operatorname{per}(D_y K D_y)
                                      \ge k!/k^k.
$$
把此 $y$ 代入上面的下确界，$y^\top K y=k$。整理 (8) 即得
$$
     \sum_A T(A,B)^2
       \le \frac{D}{k!}\left(\frac{k^k}{k!}\right)^2
          \prod_i\left(\frac{b_i!}{b_i^{b_i}}\right)^2
                               \operatorname{per} H_{B,B}.
$$
这就给出 (7) 的第一式。再对全部有序列表 $B$ 求和，利用
$\sum_B\operatorname{per} H_{B,B}/k!=h_k(H)$，得到第二式。最后的恒等式可将 $H^{\otimes k}$ 乘以所有置换的平均，再取迹。整个论证没有要求 $(q^\top H q)^k$ 本身是实稳定多项式。

### 第二种证明的结论

在 (6) 中应用 (7)。$H$ 逐项严格正，因为 $u\ge v>0$。给定 $t>0$，选参数使 $e^2 t^2\|H\|_{\rm op}\le1/2$。由 (2)，
$$
 \mathbb E e^{tS_{12}}
     \le e^{4s\eta}\det(I-e^2t^2H)^{-1}
     \le\exp\left(4s\eta+2e^2 t^2\operatorname{Tr}H\right).
$$
右侧对模型列一致有界。这就证明了第 3 项推出第 2 项，完成等价性。

在单个尺度上，上式只用到
$\log F(sv,v)\le s\eta$ 与 $\|w^0\|_2\le\eta$。若只给出
$\log F(sv,v)/s=a$，则由 (5) 即得 $\|w^0\|_2\le C\sqrt a$。特别地，对 $t\ge1$，取 $M$ 为充分大固定常数乘 $t$，$\eta$ 为充分小固定常数乘 $t^{-3}$，只需某个 $s$ 满足
$$
                    \log F(sv,v)/s\le c\,t^{-6},
$$
就有 $\log\mathbb E e^{tS_{12}}\le C'(s t^{-3}+t^2)$。这里 $c,C'$ 仅由 $C$ 及 $L$ 的一致上界确定。
