# 添加一条随机绕圈的二阶费用

研究推导，待复核。用[有向标记](label.md)的两块模型、均匀三向偏移和守恒流律 $\mathbb P$。取每一步都沿正坐标的任意简单绕圈 $\pi$，给圈上的每条有向边加一枚角箭，令所得概率律相对于原守恒流律的密度为 $Y_\pi$。不同的绕圈可以重合一部分。注意此处是先对被动块和半径积分，再取密度。

## 结论

对任意两条这种圈，
$$
 \boxed{\quad
        \mathbb E Y_\pi=1,\qquad
        \mathbb E(Y_\pi Y_\sigma)
                \le \prod_{e\in\pi\cap\sigma}
                                  (1+C L^C/\lambda_e).
        \quad}                                                     \tag{1}
$$
$L=\log(2+H)$，$H=2+\max_j\lambda_j^+$。右边只读同向重叠的边，不读仅共享的点。被动块的存在不要求预先控制逆半径的整次矩。

## 半径因子的方向

对任何 $t\ge0$，$\log B(t)$ 在各个坐标间超模。事实上以 $a^t Z_Q(a)$ 作权，格条件来自给定半径的被动圆周配分或被动符号配分。它们对各处被动振幅的混合二阶对数导数非负，由普通圆周或实号的正关联以及单条点积的非负性。改成活动平方时两个符号一起改变，单点权不影响格条件。故 $\operatorname{Cov}(\log a_i,\log a_j)\ge0$，对角也是如此。于是 $s,t,u\ge0$ 时
$$
                   B(t+s)B(t+u)\le B(t)B(t+s+u).                    \tag{2}
$$
这亦允许向量 $s,u$ 有公共支撑。

写 $d_\pi=t(\mathbf1_\pi)$，即圈上每点一，圈外为零。在 $n\ge\mathbf1_\pi$ 时，
$$
          Y_\pi(n)=\frac{B(t(n)-d_\pi)}{B(t(n))}
                           \prod_{e\in\pi} n_e/\lambda_e .
$$
其它处取零。对两条圈同时满足这一支持要求的 $n$，将公共边的 $n_e^2$ 写成 $n_e(n_e-1)+n_e$，令 $S$ 为选择后一项的那些边。非零项中
$$
        n'=n-\mathbf1_\pi-\mathbf1_\sigma+\mathbf1_S\ge0,\qquad
                \partial n'=\partial\mathbf1_S .
$$
此时有
$$
  \frac{B(t(n)-d_\pi) B(t(n)-d_\sigma)}{B(t(n))}
                         \le C^{|S|} B(t(n')).                      \tag{3}
$$
若 $S$ 为空，这是 (2)。一般情形，在接触 $S$ 的点暂把 $d_\pi,d_\sigma$ 都换成零，每项改动至多一。由[单点比较](label.md#一处改变与熵)只花 $C^{|S|}$。改变后两份删量可同时从 $t(n)$ 减掉，故 (2) 适用，所得参数表只在这些点与 $t(n')$ 相差有界数，再用一次单点比较即得 (3)。

## 没有未消去的阶乘

将各项乘原律后，降阶乘正好把 $n$ 换成 $n'$，只余 $\prod_{e\in S}\lambda_e^{-1}$。为每个 $S$ 放开 $n'$ 除净出量外的限制，(3) 给出
$$
   \mathbb E(Y_\pi Y_\sigma)
      \le \sum_{S\subseteq\pi\cap\sigma}
                      \frac{Z_{\partial\mathbf1_S}}{Z_0}
                                    \prod_{e\in S}\frac{C}{\lambda_e}.
$$
由[有向插入 (1)](label.md#结论)即得 (1)。$Y_\pi$ 有均值一，因为保证每条圈箭至少存在一枚后，减去整条圈是向原守恒表的一一对应。
