# 有向荷环的高斯阈值与四阶亏损

## 判据

取整数 $N\ge2$，有限零场铁磁球面模型或其有限窗口的弱极限。选取 $n$ 个非负线性组合的向量自旋 $Y_i$，可包含窗口权与尺度归一化。置
$$
    Z_i=(Y_i^1+\mathrm iY_i^2)/\sqrt2,\qquad
    G_{ij}=\mathbb E Z_i\bar Z_j=\mathbb E Y_i^1 Y_j^1 .
$$
$G$ 的本征值按递减顺序排列，设 $\lambda_1=1$，取单位非负首本征向量 $v$。记
$$
   \delta=1-\frac12\mathbb E|Z_v|^4
          =1-\frac13\mathbb E(Y_v^1)^4,\qquad
      Z_v=\sum_i v_i Z_i,\qquad Y_v^1=\sum_i v_i Y_i^1 .
$$
两种写法相等来自平面旋转对称。对整数 $m\ge2$ 取 $m$ 份独立副本，约定上标 $m+1$ 回到 $1$，定义
$$
 \mathcal Z_m(t)=\mathbb E
       \exp\left(t\sum_{a=1}^m\sum_{i=1}^n Z_i^{(a)}
                               \overline{Z_i^{(a+1)}}\right),
                         \qquad t\ge0.
$$
当 $m=2$ 时指数正是两个实分量的普通重叠。一般 $m$ 的指数可以是复数，但配分为实数，具有非负展开。比较对象是协方差为 $G$ 的圆复高斯向量，此时 $0\le t<1$ 有
$\mathcal Z_m^{\rm Gauss}(t)=\det(I-t^m G^m)^{-1}$，首个极点在 $t=1$。

考虑一列模型，允许 $n$ 改变，假设
$$
         \lambda_2\le1-\gamma,\qquad \operatorname{Tr}G^2\le L,
                      \qquad 0<\gamma\le1,\quad L<\infty .            \tag{1}
$$
只有一个本征值时约定第二个为零。以下三者等价。

* $\inf\delta>0$。
* 存在固定整数 $m\ge2$ 使 $\sup \mathcal Z_m(1)<\infty$。
* 存在 $m_0$ 和 $\epsilon>0$，对每个固定 $m\ge m_0$ 都有
  $\sup \mathcal Z_m(1+\epsilon)<\infty$。

若 $\delta\ge\delta_0>0$，可取 $m_0\le C/(\gamma\delta_0)$ 和 $\epsilon\ge c\gamma\delta_0$，其中 $C,c>0$ 为绝对常数。本结论无需平方谱尾一致趋零。这里用足够多副本的有向环，与[实重叠的双层极点比较](../pole.md)的适用范围不同。

## 对称张量

沿用[标号矩估计](capacity-wick.md)的有序列表矩阵，置
$$
             T_k(A,B)=\frac1{k!}\mathbb E[Z_A\bar Z_B],\qquad
                     Z_A=\prod_{i\in A}Z_i .
$$
$T_k$ 非负、实对称且半正定。令 $T_0=1$。按各副本独立的整体相位对称，环上的各条有向边必须恰好展开同样的次数，故
$$
                   \mathcal Z_m(t)=\sum_{k\ge0}
                           t^{mk}\operatorname{Tr} T_k^m .            \tag{2}
$$
有限自旋系统的有界性保证展开绝对收敛。高斯情况下 $T_k$ 是 $G^{\otimes k}$ 在对称张量上的限制，在正交补为零，所以逐阶计算得上节的高斯生成函数。若按实积分定义高斯配分，$t<1$ 时也绝对收敛，由
$\sum_a |\langle Z^{(a)},Z^{(a+1)}\rangle|\le\sum_a |Z^{(a)}|^2$ 即可。

由[近似积和式上界 (6)](capacity-wick.md#实标号与重叠)及 (1)，
$$
         \operatorname{Tr}T_k^2\le e^{2k}
            \prod_{j\ge2}(1-\lambda_j^2)^{-1}
               \le e^{2k+L/\gamma}.                                  \tag{3}
$$
第一步因为 $G^2$ 的第 $k$ 个完全齐次对称多项式，至多为去掉一个特征值一后全部阶数之和。下面要把 (3) 中的指数增长用算子范数逐层抵消。

## 非负源的严格收缩

令 $F(p,q)=\mathbb E \exp(p\cdot Z+q\cdot\bar Z)$，两个向量都逐项非负。沿第一组同一方向有
$$
  F(s p,q)=\prod_j(1+s b_j),\qquad b_j\ge0,\qquad
  \sum_j b_j=p^\top Gq,\qquad
  \sum_j b_j^2=D(p,q)
      =(p^\top G q)^2-\tfrac12\mathbb E Z_p^2 \bar Z_q^2.             \tag{4}
$$
事实上由[稳定逼近](charge-pole.md#平面荷与普通实稳定性)，一元多项式的根全负。依照[极点极限](charge-pole.md#通过极限)的论证，最多还需一个因子 $e^{cs}$，$c\ge0$。而 $F(s p,q)=F(\sqrt s p,\sqrt s q)$ 在 $s\ge0$ 至多按 $\exp(O(\sqrt s))$ 增长，故 $c=0$。原函数在零处的前两阶导数由荷平衡给出 (4)。

固定 $q\ge0$，$D(\cdot,q)$ 是半正定二次型，且
$$
                   D(a,q)\le \|a\|^2\|Gq\|^2
                             \quad(a\text{ 任意实列}).                \tag{5}
$$
半正定性见[任意签的同荷比较](charge-pole.md#四点亏损与一个离散方差恒等式)，也可将 $q$ 作为 $U$，再对 $a$ 按原点集展开。二次型矩阵逐项非负且不超过 $(Gq)(Gq)^\top$，因负对数 Hessian 的逐项符号及标号矩非负。取 $a$ 的逐项绝对值即得 (5)。由对称性也可固定 $p$ 后交换两组。

取任意单位非负 $q$，令 $p=Gq$，并置 $w=\nabla_p\log F(p,q)$，这里导数对第一组变量取，随后代入 $p=Gq$。由非负系数及同组对数混合偏导非正，有 $0\le w\le p$ 逐项成立。因此
$$
       \|w\|^2\le p^\top w
            =\sum_j\frac{b_j}{1+b_j}
            \le\|p\|^2-\tfrac12 D(p,q).                              \tag{6}
$$
最后一步利用 $\sum b_j=\|p\|^2\le1$。由 (5) 的半范数三角不等式，
$$
      \sqrt{D(p,q)}
        \ge\sqrt{D(v,v)}-\|p-v\|-\|q-v\|
        \ge\sqrt\delta-2\|q-v\| .
$$
若 $\|q-v\|\le\sqrt\delta/4$，则 (6) 保证 $\|w\|^2\le1-\delta/8$。否则
$$
     1-\|p\|^2\ge \gamma(1-\langle q,v\rangle^2)
                \ge\gamma\|q-v\|^2/2>\gamma\delta/32 .
$$
于是所有单位非负 $q$ 同时满足
$$
                  \|w\|\le\exp(-\gamma\delta/64).                     \tag{7}
$$

## 算子范数

给定 $k\ge1$，取 $T_k$ 最大本征值 $\Lambda$ 的一个单位逐项非负本征张量 $a$。这是有限维非负矩阵，亦可对最大 Rayleigh 商向量逐项取绝对值。取单位非负 $q$ 使
$$
                 A(q)=\langle a,q^{\otimes k}\rangle
$$
最大，最大值严格正。仍令 $p=Gq$，取上节的 $w$。与[正荷源逐次负关联](capacity-wick.md#固定负荷源)相同，此次在 $p$ 处应用，正系数则允许先从零移到 $p$。得到逐项估计
$$
    T_k q^{\otimes k}
      =\nabla_p^k F(0,q)
      \le\nabla_p^k F(p,q)
      \le F(p,q)\, w^{\otimes k}.
$$
(4) 保证 $F(p,q)\le e$。故
$$
       \Lambda A(q)\le e A(w)\le e\|w\|^k A(q).
$$
这一步只在一个非负向量的张量幂上测试，仍然控制完整算子范数。结合[未作位移的算子界](capacity-wick.md#配对上界)，得到
$$
          \boxed{\qquad
                  \|T_k\|_{\rm op}\le
                     \min\{1,\exp(1-k\gamma\delta/64)\}.
                 \qquad}                                             \tag{8}
$$

## 高斯极点

若 $\delta\ge\delta_0>0$，取 $\theta=\gamma\delta_0/64$，
$m\ge 8/\theta+4$ 及 $1\le t\le e^{\theta/2}$。由 (3)、(8)，
$$
  t^{mk}\operatorname{Tr}T_k^m
       \le \exp\left(L/\gamma+m-2+
                    [2-(m-2)\theta+m\theta/2] k\right)
       \le \exp(L/\gamma+m-2-2k)
$$
对 $k\ge1$ 成立。故 (2) 对每个此类固定 $m$ 一致有界。若要对所有 $m$ 同时一致，可改用 $t=1$ 或 $t=e^{c_0/m}$，其中 $c_0>0$ 固定且充分小。这是因为 $\|T_k\|\le1$，所以 $\operatorname{Tr}T_k^m$ 随 $m$ 不增。对固定 $t>1$ 不能要求上界与 $m$ 无关，因为 (2) 中一次项已至少为 $t^m$。

反向无需 (1)。在 (4) 取 $p=q=v$，$b_j$ 为概率权重。由独立抽取 $k$ 次标号无重复的概率，
$$
 \begin{aligned}
      \langle v^{\otimes k},T_k v^{\otimes k}\rangle
        &=\frac{\mathbb E|Z_v|^{2k}}{k!}
          =k!\sum_{j_1<\cdots<j_k} b_{j_1}\cdots b_{j_k}\\
        &\ge1-\binom k2\delta .
 \end{aligned}
$$
因此在 $k\le(m\delta)^{-1/2}$ 时，
$\operatorname{Tr}T_k^m\ge(1-1/(2m))^m\ge1/2$。由 (2) 得
$\mathcal Z_m(1)\ge c/\sqrt{m\delta}$。这就证明了判据。
