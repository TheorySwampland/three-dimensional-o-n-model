# 独立稀疏真角表下的原格一步预测差商

**研究推导，待复核。** 取三维零场自由 XY 在 $\beta_\chi$ 的全格态及[单盒二点平方上界](grid.md#反射向量的整体界)。沿用 $a,b_a,K,L$，$p_0=a^3b_a^2$。不要求存在极限或标准柱曲率。给出整张独立掩膜及选中位置的完整真角，每点保留概率 $p_i\le T p_0$，位置位于 $1\le|z|_\infty\le L$。称该报告为 $Y$。

## 结论

以 $F_s$ 表将任意 $[-1/8,1/8]^3$ 中的有界真自旋读数 $F$ 向 $s$ 移动，$|F|\le1$，允许私有随机数。记 $\nabla^\alpha$ 为 $k$ 份正负坐标一步差商。设 $|s|_\infty\le1/8$，所用差分小盒留在 $[-1/4,1/4]^3$ 内。取 $U=(1+T)(1+K)L$。则
$$
   \boxed{\quad
       \|E[\nabla^\alpha F_s\mid Y]\|_{L^p}
             \le\left(e^{(C U)^C}p(1+k)\right)^{C k},
                      \qquad k=|\alpha|\ge1,\quad p\ge1 .
   \quad}                                                          \tag{1}
$$
对掩膜也按真律平均，$F$ 不依赖它。掩膜已知后可以在选中位置自适应读取任意子表，或作任意独立随机降级，结论不变。若有[非零全格距极限](../normalization.md)，则还可用
$$
                 \big(C U p(1+k)\big)^{C k}                         \tag{2}
$$
替代，归一按[真角全阶矩](../channel/angle.md)的格点二点单位。与[逐胞高斯版本](cell.md)的区别在于原始角度报告保留每个位置的一切谐波。

## 从增强掩膜到原掩膜的复参数

每点把擦除和出现记为 $*$ 和 $\theta$。以 $\gamma_p$ 表给定保留率表的掩膜加独立 Haar 参考，本节下标 $p$ 只指概率表。设 $2p_i\le1$，用 $\gamma_{2p}$ 作增强参考。若不成立，$p_0\le C K a^{3/2}$ 意味 $a^{-1}\le(C U)^C$，(1)、(2) 已由直接展开得到。

若 $f$ 满足每点固定其它变量时有
$$
              f(*)=\int f(\theta)\,d\theta ,
$$
记 $P_i f$ 为换成 $f(*)$ 的结果，定义
$$
             T_z=\prod_i[P_i+z(1-P_i)] .
$$
对 $1<r\le2$，有
$$
     \boxed{\qquad
      \|T_z f\|_{L^r(\gamma_p)}
           \le\|f\|_{L^r(\gamma_{2p})},
                \qquad {\rm dist}(z,[0,1])\le c(r-1).
     \qquad}                                                       \tag{3}
$$
说明复参数下的逐点估计。对 $a_0,h\in\mathbb C$，置
$$
     B(h)=|a_0+h|^r-|a_0|^r
                       -r |a_0|^{r-2}\Re(\overline{a_0}h),
$$
零点的一阶项取零。有
$$
 B(h)\ge c(r-1)|h|^2(|a_0|+|h|)^{r-2},\qquad
 |\nabla B(w)|\le C|h|(|a_0|+|h|)^{r-2}
                                  \quad (|w|\le2|h|).
$$
下界沿线积分 $|\cdot|^r$ 的最小 Hessian 特征值。上界在 $|a_0|\ge4|h|$ 时用该段 Hessian 范数，其余用两项一阶导数相加。因 $B(t h)\le B(h)$ 对 $0\le t\le1$ 成立，故上述复邻域内 $B(zh)\le2B(h)$。取 $f(\theta)=a_0+h(\theta)$，$\int h=0$，比较
$|a_0|^r+p_i\int B(zh)$ 与 $|a_0|^r+2p_i\int B(h)$ 即得单点收缩。其它点的仿射条件保持，逐点应用即得 (3)。

## 保留点数与谐波阶数分开

设 $N(s)$ 为用 $F_s$ 加权的相对密度。对每个掩膜它只取决于所选位置，因此在原、增强参考上是同一个函数，且有 (3) 所需的逐点条件。由[重抽角的正矩估计](synthetic.md#先换掉相邻保留点)，可取 $r-1\ge(C U)^{-C}$，使
$$
                     \|N(s)\|_{L^r(\gamma_{2p})}
                                   \le e^{(C U)^C}.                 \tag{4}
$$
令 $N_j(s)$ 为 $T_z N(s)$ 的 $z^j$ 系数。每个位置 $\theta$ 的非零频率属于 $1-P_i$ 项，零频属于 $P_i$ 项。故第 $j$ 阶只数恰有 $j$ 个非零频率的位置，位置内保留全部非零谐波。对 $m$ 阶中心差商，
$$
     \|\nabla^\nu N_j(s)\|_{L^2(\gamma_p)}^2
      \le\frac{T^j}{j!}
       \sum_{\mathbf k\in(\mathbb Z\setminus\{0\})^j}
                 \|\nabla_s^\nu f_{j,\mathbf k}(\mathbf x-s)
                                            \|_{L^2(D^j)}^2 ,        \tag{5}
$$
$D$ 为外盒，$f_{j,\mathbf k}$ 见[全部谐波估计](angular.md#结论)。事实上对固定掩膜 Parseval 后，每个指定支撑出现的概率恰为各点 $p_i$ 的乘积。再用 $p_i\le T a^3 b_a^2$、位置平稳性以及互异标签的 $j!$ 种次序即得 (5)。故 (5) 开方至多
$$
                     (C U(1+j+m))^{C(1+j+m)} .                      \tag{6}
$$
这里不需要把导数转到被读的格点角度上。

## 复域与实轴的两次插值

对 $|u|\le1$ 任意，考虑 $h(s)=\int u N(s)\,d\gamma_p$。为使用[实轴插值](newton.md#真实报告)，取 $\delta=c'(r-1)$，$c'$ 充分小，
$$
         \tau=1-e^{-(1+\delta)/\delta},\qquad
         z(w)=-\delta\log(1-\tau w),\qquad
         w_*=(1-e^{-1/\delta})/\tau .
$$
$z(w)$ 把单位圆盘送进 (3) 的复邻域，$z(0)=0$、$z(w_*)=1$。令
$$
        h_n(s)= w_*^n [w^n]\int u T_{z(w)}N(s)\,d\gamma_p .
$$
则 $\sum_n h_n=h$。由 (3)、(4)，$|h_n|\le e^{(C U)^C}w_*^n$，且 $1-w_*\ge e^{-(C U)^C}$。另有 $0\le[w^n]z(w)^j\le(1+\delta)^j$，$j>n$ 时为零。由 (6) 相加，$|\nabla^\nu h_n|\le(C U(1+n+m))^{C(1+n+m)}$。故[小事件对偶](newton.md#真实报告)的参数 $R=e^{(C U)^C}$ 已够，结论就是 (1)。

用全格距单位时，[真角密度的平方估计 (8)](../channel/angle.md#从平方积分到正负矩)直接给 $\|N(s)\|_{L^2(\gamma_{2p})}\le e^{(C U)^C}$。其中对较大盒 $L$ 的幂次可由把格点边长换成 $L/a$、再用二点的正则变化比较得到。此时每个 $N_j$ 在 $\gamma_p$ 下的二次范数为增强表中相应范数的 $2^{-j/2}$ 倍。不再需要复参数，取 $h_j=\int u N_j\,d\gamma_p$，用 (6) 和几何尾，此时实轴插值只须 $R=(C U)^C$，得到 (2)。
