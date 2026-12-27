# 两时刻的较低矩及单一延拓上的误差变化

**研究推导，待复核。** 取[高阶相对割线](secant.md)。$p=p_z$ 用同一正驻定点，$\mu_{j,n}=(q^1_{j,B_n}+q^2_{j,B_n})/2$，$g^{12}_{j,n}=(q^1_{j,B_n}-q^2_{j,B_n})/(2\mu_{j,n})$。两时刻到驻定点的共同上盖为 $d$，互距上盖为 $d^{m_0}\le\delta\le d$，折扣按原约定。

## 较低矩及所有盒

任取 $1\le s<\rho$，$0<\theta<\rho/s-1$。给定 $C_f,\eta>0$ 后，在 $|j|\le C_f L$ 内有
$$
 \boxed{\quad
      \|g^{12}_{j,n}\|_{s,\mu_{j,n}}
            \le C(1+n)^{3/\min(2,s)}
                        \left(e^{\eta|j|}|\Delta y_0|
                                            +\delta d^\theta\right).
       \quad}                                                       \tag{1}
$$
当 $s=1$ 时可略升矩。固定 $\rho>1$ 且 $\delta$ 为 $d$ 的任意预定正幂以下的尺度时，仍只需固定倍 $L$ 的时间，精确要求是 $\delta\ge d^{m_0}$。

先取 $s>1$，$n\le C_0 L$。预留后段再向粗 $C_1L$ 步，$C_1$ 足以把 $d^{-H}$ 缩至常数，$H>m_0+\theta$ 固定。令
$$
      Z=\Delta(\mathcal Q_z^{[K]}(y_j))|_{B_n}/p_{B_n},\qquad
      Y=\mathbf1_{\{p_{B_n}\le 2\mu_{j,n}\}}
                                   \frac{p_{B_n}}{2\mu_{j,n}}Z ,
$$
$K\ge\rho$ 为整数。由[驻定端的单侧上盖](../analytic/positivepeak.md#正向差只付驻定端的罕见概率)，被删部分有 $p$ 质量任意指定幂 $d^A$。严格说要取原结论中阈值 $d^\tau<\log 2$，若两份 $q/p$ 均不低于 $e^{-d^\tau}$ 则不会被删。由[系数矩 (5)](homolog.md#归一到固定柱)、[一次密度](circle.md)及[两向柱差 (1)](secant.md#结论)，
$$
 \begin{aligned}
     \|Y\|_{\rho,\mu_{j,n}}&\le C(1+n)^{3/2}|\Delta y_j|,\\
     \|g^{12}_{j,n}-Y\|_{1,\mu_{j,n}}
                     &\le C(1+n)^C\delta d^{\rho-1-\epsilon},\\
     \|g^{12}_{j,n}-Y\|_{\rho,\mu_{j,n}}
                     &\le C(1+n)^C\delta d^{-\epsilon}.
 \end{aligned}
$$
各高次密度含 $|\Delta y_j|$ 和至少一份 $O(d^{1-\epsilon})$ 的因子，足以支付 $L$ 的任意固定次幂。第二行撤去保护用 $p$ 下 $Z$ 的较高矩。后两行插值在 $s$ 阶给 $\delta d^\theta$，因
$$
          (\rho-1)\frac{\rho-s}{s(\rho-1)}=\frac\rho s-1 .
$$
第一行用[两向柱差](secant.md#结论)的末行，其小增长率可任意预先指定。对 $h=\lceil C_2 L\rceil\le n\le d^{-H}$，完全沿[整批的补读 (6)–(7)](fraction.md#按完整网格盒补读)处理，$e^{-c h/s}\le d^{m_0+\theta}$，得到
$$
      C(n/h)^{3/\min(2,s)}
                \big(h^{3/2} e^{\eta |j|}|\Delta y_0|+\delta d^\theta\big)
$$
的上盖。余下更大的盒用模一，得 (1)。

## 改用同一份光滑延拓

取 $p_z$ 为[实零集上](mesh.md)的一份正驻定参照，$x_j^i=(q_j^i-p_0)\mathbf F=z+y_j^i$。固定整数 $l\ge\rho$。用[Whitney 延拓](whitney.md#结论) $F^{(l)}$，对固定半宽 $n$ 的柱 $f$ 另取同一分割作出的标量延拓 $Q_f^{(l)}$。在局部其 $C^{l,1}$ 范数至多 $C(1+n)^C\|f\|_\infty$，因同一分割线性应用于检测多项式。置
$$
       r_j^i=u_j^i-F^{(l)}(x_j^i),\qquad
            B_j^i(f)=q_j^i f-Q_f^{(l)}(x_j^i).
$$
则同时有
$$
 \boxed{\begin{aligned}
     |r_j^i|+|B_j^i(f)|/(1+n)^C&\le C d^{\rho-\epsilon},\\
     |\Delta r_j|+|\Delta B_j(f)|/(1+n)^C&\le C\delta d^{\rho-1-\epsilon}
                      \qquad(\|f\|_\infty\le1).
 \end{aligned}}                                                     \tag{2}
$$
第一行由[单端结果 (2)](model.md#结论)。第二行用[相对割线 (1)](secant.md#结论)，在 $z$ 把两份光滑函数截到 $l$ 次，Taylor 余项求一次导数至多 $C(|y_j^1|+|y_j^2|)^l$ 乘相应半宽权。沿两点的线段积分再用 $|\Delta y_j|\le C\delta e^{\lambda|j|}$ 即得。**定义误差的光滑函数不依赖比较时所用的 $p_z$**。例如在一段实际链上，每次比较相邻两个起点时可以重选 $p_z$，只须这一对所用的窗口都符合[两端上盖](polar.md)。

特别一条实际链 $q_j$ 上，取 $q_j^1=q_{j+1}, q_j^2=q_j$，$u_j=x_{j+1}-x_j$。有二阶差分
$$
      u_{j+1}-u_j=
            D F^{(l)}(x_j)u_j+
                       O\big(|u_j|^2+\delta d^{\rho-1-\epsilon}\big).
                                                                    \tag{3}
$$
相同做法对任意两次访问给 $u_t-u_s$ 与 $F^{(l)}(x_t)-F^{(l)}(x_s)$ 的差。只有给出共同驻定参照和两侧所需上盖才使用 (2)–(3)。尤其当实际稳态偏差远大于步长时，(3) 并未把 $r_j$ 本身同一步长比较。
