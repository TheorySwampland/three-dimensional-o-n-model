# 真实首达前缀之后的整份占据

**研究推导，待复核。** 在三维零场自由 XY 的 $\beta_\chi$，取[无接触且四点收敛到 Wick 的子列](stability.md#三维无接触的-wick-子列)。以下极限在该列上。记 $N=R^3$，$X=X_R$，以单个点积二点 $G$ 为单位。取一张坐标格点镜面 $S$，两侧开半空间记为 $L,H$。在运动尺度 $R$ 上，$E\subset L$ 为固定有界盒的格点，$D\subset H$ 也为固定有界盒的格点，二者各离 $S$ 至少 $cR$，$c>0$ 固定。令
$$
       g=G|_{D\times D}/X,\qquad
       V=\operatorname{diag}v,\quad 0\le v_i\le B\quad(i\in D).
$$
端点 $a\in E,b\in D$ 时，在[双副本开迹](../../ising-i/trace.md) $M_{ab}$ 中从 $a$ 沿和方向走到第一次抵达 $S$，停在该点初次配对以前。前缀读数 $A$ 可任意使用起点、已读步列、另一方向和已用绝对时间，允许读取首达位置。要求 $|A|\le1$，不使用末端 $b$。各点的绝对时间 $T_i$ 仍为[配对的份额](erasure.md)，只在开迹上取和。

## 结论

对 $D$ 上的实表 $h$，定义
$$
    F_s^A(h)=\frac1{NX}\sum_{a\in E,b\in D}
              h_b\int A
                  \exp\!\left[-\frac sX\sum_{i\in D} v_i T_i\right]\,dM_{ab}.
$$
则有
$$
  \boxed{\qquad
       F_1^A(h)=F_0^A\big((I+V g/2)^{-1}h\big)+o(1)
                      \qquad(|h|\le1).
     \qquad}                                                       \tag{1}
$$
误差对 $A,v,h$ 一致，$B$ 固定。可把有限对称自由盒上的绝对误差先取穷竭上极限。

这里的首达是按实际格步次序选择，计入时间很短的跨越。(1) 只处理与镜面隔开的区域。如果把极限二点看作某一过程的 Green 核，(1) 给出了任意前缀筛选后，后方占据的入口公式；它未把入口强行指定在极限镜面上。

证明先在有限自由盒进行。面积和体积可用固定倍的 $N$ 取代，所有定标行和一致有界。取全格极限时，固定中性荷的开迹几乎必然有限，见[两份流的配对](../../embedding/association/alpha-prefix.md)。关于原有二点、四点的全部估计也可先取对称盒极限。下文用 $o(1)$ 表示这样的依次极限，常数可依赖 $B$ 及两只盒的固定几何。

## 前缀和删圈的两种次序

按[前缀质量 (3)](prefix.md#读出一段)先从初图走到首达点 $Y$。记 $\lambda_a$ 为只收入已走边及其方向、绝对时间和余图背景配分比的测度，置 $\lambda=N^{-1}\sum_{a\in E}\lambda_a$。$Y$ 本身的时间没有扣。条件于这些资料，在余图上以 $v_i/X$ 在 $D$ 内启动[双副本删圈](erasure.md)，时刻 $s$ 的有向核除以 $X$ 记为 $k_s$。下文 $\mathbb E_\lambda$ 同时指按 $\lambda$ 积分及按这份条件过程取期望。则
$$
     F_s^A(h)=\mathbb E_\lambda[A\, k_s(Y,h)],\qquad
     -2\partial_s F_s^A(h)
       =\mathbb E_\lambda\left[
              A\sum_{x\in D} k_s(Y,x)v_x(k_s h)_x\right].         \tag{2}
$$
用 $k_s(Y,h)$ 表示将第二个位置按 $h$ 求和。$A$ 不读余图。这里用到了首达前不可能花掉 $D$ 内的时间。

也可先在原图上以相同速率删圈到 $s$，所得有向核除以 $X$ 记 $\bar k_s$。再从这个状态走前缀到 $S$，用同样的 $1/N$ 起端权和此时相应的前缀测度。两次序给出相同的记录权及同一个最终状态。事实上在给定所有选出路径、绝对时间和辅助方向后，逐点仅要求已用时间和小于初始平方半径。每段终止后的背景变化可相加，移动端位于 $Y$ 时仍有一枚正外腿，不在段中另配。余图配分的平方只保留首尾比值。把根闭迹从前缀之后挪到前缀之前，等待因子只可能在有速率的点改变，而这些点还没有任何前缀时间。故等式也允许读到最后状态的任意非负函数。

特别有
$$
 \begin{aligned}
     \mathbb E_\lambda k_s(Y,x)
           &=\frac1N\sum_{a\in E} E\bar k_s(a,x),\\
     \mathbb E_\lambda[k_s(Y,x)(k_s h)_z]
           &=\frac1N\sum_{a\in E} E[\bar k_s(a,x)(\bar k_s h)_z],
                            \qquad x,z\in D .
 \end{aligned}                                                       \tag{3}
$$
第一行在另一次序合上终点 $x$。第二行还用[前缀的外荷比守恒](prefix.md#守恒)，$z,h$ 的支持在 $D$，前缀不会遇到新增的负端。可在该守恒中取整个 $H\cup S$ 作停止集。


## 均匀点和被选端点

在前缀、删圈记录及 $x\in D$ 上比较两个有限测度，用右侧表示相对于 $\lambda$ 及其条件过程和 $x$ 计数测度的密度，
$$
       d\nu_s=k_s(Y,x),\qquad
       d\rho_s=r_s/N,\qquad r_s=k_s(Y,\mathbf1_D).
$$
二者总量一致有界。对任意固定 $0\le s\le1$，乃至随列选取 $s$，有
$$
             \rho_s(U)\to0\quad\Longrightarrow\quad\nu_s(U)\to0
                                                                    \tag{4}
$$
对任意可测事件 $U$ 成立。

先在 $s=0$ 证明
$$
       \lim_{L_0\to\infty}\limsup
            \mathbb E_\lambda\sum_{x\in D}
                       k_0(Y,x)\mathbf1_{\{k_0(Y,x)>L_0 r_0/N\}}=0 .
                                                                    \tag{5}
$$
把 $D$ 分成边长与 $\delta R$ 可比的格盒，每盒至少 $c_\delta N$ 个点。对同一小盒内的 $x,x'$，
$$
      \mathbb E_\lambda |k_0(Y,x)-k_0(Y,x')|
                          \le C\sqrt\delta/N .
$$
这正是首达前缀质量随终点平移的总变差估计。每个起点处，第一份流的源从 $a-x$ 换成 $a-x'$，第二份真空不动。前缀只读 $L$ 以及接到 $S$ 的边。按[反射范数比较](split.md#把两个负端稍微分开)，第一份未归一有源律的变化为 $O(\sqrt\delta\,X/N)$，再除以 $X$。把 $k_0(Y,x)$ 换成小盒平均，按 $x$ 和前缀的总一阶误差即 $O(\sqrt\delta)$。小盒平均逐样本至多 $r_0/(c_\delta N)$，故在 $L_0>2/c_\delta$ 时 (5) 的尾质量至多为两倍这一阶误差，得证。

在任一 $s$，逐前缀有 $E[k_s(Y,x)]\le k_0(Y,x)$ 和
$E[k_s(Y,x)^2]\le k_0(Y,x)^2$。故先去掉 (5) 中的例外，所付 $\nu_s$ 质量仍有同一上界。余下位置中 $k_s(Y,x)>L_1 r_0/N$ 的 $\nu_s$ 质量至多
$$
      \frac{L_0}{L_1}\,\mathbb E_\lambda r_0 .
$$
这是先用二阶矩除以门槛，再用 $k_0(Y,x)\le L_0 r_0/N$。事件 $r_s<\xi r_0$ 至多付 $\xi\mathbb E_\lambda r_0$，因为可以把 $x$ 求和。其它部分 $d\nu_s\le (L_1/\xi)d\rho_s$。依次确定 $L_0,L_1,\xi$ 即得 (4)。

## 以未指定端点作参考

写 $b_s=(I+s gV/2)^{-1}g$。下面证明对任意一致有界的确定非负 $d$ 有
$$
       \int |(k_s d)_x-(b_s d)_x|\,d\rho_s=o(1).                   \tag{6}
$$
先在全图删圈，再读前缀。由[二点稳定性](stability.md#结论)应用于 $E\cup D$ 及扩零速率，$\bar k_s|_{D\times D}d$ 与 $b_s d$ 的归一平方误差趋零。全图确定预解式在 $D$ 上的限制就是 $b_s$，由展开或块方程可见。以 $r_s$ 作权时，先对前缀积分，给因子
$N^{-1}\sum_{a\in E}\bar k_s(a,\mathbf1_D)$，它有一致的二阶矩，因为 $\bar k_s(a,x)$ 的二阶范数至多 $G_{ax}/X$。故只把 $\bar k_s d$ 换成 $b_s d$ 的费用可由 Cauchy 消去。

还需证明读前缀造成的行变化小。在全图删圈末态令
$$
       M_i=\bar k_s(i,\mathbf1_D),\qquad
       W_{ax}=X^{-2}\overline{\mathcal W}_{ax;dd},
$$
上横线表示在同一末态读取。以 $r_s$ 为权读前缀，正是按末图从 $a$ 到 $\mathbf1_D$ 的完整开迹测度，取其首达前缀，总质量为 $M_a$。于是[终图平方给的停时一阶界 (3)](terminal.md#在开迹前缀上的应用)给
$$
 \begin{aligned}
     \int |(k_s d)_x-(\bar k_s d)_x|\,d\rho_s
         &\le\frac C{N^2}
             \sum_{a\in E,\ x\in D} E\sqrt{M_a M_x W_{ax}} .
 \end{aligned}
$$
这里先对初始状态固定的末图走前缀，再用上述读法交换。右边以 Cauchy 分出
$N^{-2}\sum_{a,x} E M_a M_x=O(1)$
及 $N^{-2}\sum_{a,x} E W_{ax}=o(1)$。后一项是[缺损生存律](erasure.md#同一个缺损的生存律)和初图的四点 Wick 收敛，先用定标一致有界测试的绝对值放大即可。这就证明 (6)。

## 只从一侧控制误差

取 $\mathbf1\le u\le 2\mathbf1$，令
$$
        d_s=(I+s Vg/2)u,\qquad C_*=gu,\qquad
                        N_x(s)=(k_s d_s)_x-(C_*)_x .
$$
$d_s$ 一致有界、非负，$b_s d_s=C_*$。由 (6) 和 (4)，$N_x(s)$ 在 $\nu_s$ 下依测度趋零。负部有一致上界，故
$\int v_x N_x(s)_-\,d\nu_s=o(1)$。正部改用 (3)，得到

$$
  \int v_x N_x(s)\,d\nu_s
     =\frac1N\sum_{x\in D}
             E\left[
          (\bar k_s^\mathsf T\mathbf1_E)_x\,
              v_x\,((\bar k_s d_s)_x-(C_*)_x)\right]=o(1).
$$
第一向量的归一平方均值有界，最后误差的归一平方均值由二点稳定性趋零。两式合并得
$$
                     \int v_x |N_x(s)|\,d\nu_s=o(1).
$$
对 $s$ 一致，因为各步都允许沿格距列任取 $s\in[0,1]$ 和一致有界的确定测试。由 (2)，
$$
       \partial_s F_s^A(d_s)=-\tfrac12\int A v_x N_x(s)\,d\nu_s .
$$
从零积到一得 $F_1^A((I+Vg/2)u)=F_0^A(u)+o(1)$，由线性组合允许任一一致有界的确定实表 $u$。两个泛函在归一二阶范数上都有一致上界，因可去掉绝对值至多一的路径筛选与时间衰减，再用初始二点行列和。最后用[多项式逼近](stability.md#撤去测试的变化)撤去 $I+Vg/2$，得到 (1)。

整个证明对首达位置 $Y$ 没有要求逐样本正则性。(4) 中的一致绝对连续性是在未来的端点位置 $x$ 作一次体积平均后得到的，未主张给定 $Y$ 时有点态 Harnack 不等式。
