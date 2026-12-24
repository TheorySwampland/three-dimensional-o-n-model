# 任意有界单点读数中的高次谐波

研究推导，待复核。沿用[三份磁场的乘积](third.md)的三维最近邻零场铁磁 XY，$0<\beta<\beta_c$。以下估计对全格自由态及各键取值在 $[0,\beta]$ 的任意有限自由子图成立。记 $\nu$ 为圆周上的均匀概率测度。不需要给单点读数预设 Fourier 系数的可和性。

## 结论

各点的实函数 $f_x\in L^\infty(\nu)$ 允许不同，仅有限个不为零。若每个 $f_x$ 都满足
$$
                  \int f_x(\theta)e^{\mathrm i k\theta}\,d\nu=0
                            \qquad(|k|\le2),
$$
则
$$
        \boxed{\qquad
              \log\left\langle e^{\sum_x f_x(\theta_x)}\right\rangle
                      \le C_\beta\sum_x \|f_x\|_\infty^2 .
              \qquad}                                               \tag{1}
$$
这里常数只依赖温度参数，特别允许在远离低次项的任意多谐波之间作组合。证明把每个点保留的随机性和其邻近自旋传递来的条件均值分开。前者不需要 Fourier 展开。后者在每个高次谐波上有额外的小因子。

## 分离标签的费用

记 $c(A)=\langle z^A\rangle$。若 $A$ 的各非零分量都为 $\pm1$，则对每个整数 $q\ge3$ 有
$$
       0\le c(qA)\le b_q^{\|A\|_1} c(A)^3,\qquad
             b_q>0,\qquad \sum_{q\ge3} b_q<\infty .                 \tag{2}
$$
其中 $b_q$ 只依赖 $q,\beta$。不要求不同点有大于一的距离。

事实上[逐次减一的定向比较](third.md#从乘积到谐波)给
$c(lA)\le 2^{l\|A\|_1} c((l-1)A)c(A)$。对 $q\ge6$ 最多连用六步得
$$
              c(qA)\le 2^{6q\|A\|_1}c(A)^6 .
$$
另按格点奇偶性，选覆盖支撑至少一半点的一类。给定另一类后，所取各点条件独立，各点角律是场强至多 $6\beta$ 的 von Mises 律。因此
$$
               c(qA)\le \epsilon_q^{\|A\|_1/2},\qquad
      \epsilon_q=\sup_{t\le6\beta,\ t\ge0}\frac{I_q(t)}{I_0(t)}
                             \le \frac{(3\beta)^q}{q!}.
$$
末步用 Bessel 级数。两式取几何平均，对 $q\ge6$ 可取 $b_q=2^{3q}\epsilon_q^{1/4}$。$3\le q\le5$ 用原来的逐次减一即可。

## 给定一类格点后的平均

先把所有 $f_x$ 限在一类格点，记 $\mathcal F$ 为另一类的全部自旋。设 $F_{q,x}=\mathbb E[z_x^q\mid\mathcal F]$。对任意复系数 $a_x$ 有
$$
 \log\mathbb E\exp\!\left(\sum_x\operatorname{Re}(a_x F_{q,x})\right)
              \le C_\beta(\epsilon_q+b_q^2)\sum_x|a_x|^2
                                           \qquad(q\ge3).           \tag{3}
$$
先将 $|a_x|>1/2$ 的点用 $\epsilon_q |a_x|\le 2\epsilon_q |a_x|^2$ 提出。其余点写 $U_x=\operatorname{Re}(a_x F_{q,x})$，则 $e^{U_x}\le (1+U_x)\exp(C\epsilon_q^2|a_x|^2)$。由条件独立和 (2)，
$$
 \begin{aligned}
 \mathbb E\prod_x(1+U_x)
     &=\mathbb E\prod_x(1+\operatorname{Re}(a_x z_x^q))\\
     &\le\mathbb E\prod_x
           (1+b_q|a_x|\operatorname{Re}(z_x^{(1)}z_x^{(2)}z_x^{(3)}))\\
     &\le \mathbb E\exp\left(b_q\sum_x |a_x|
                  \operatorname{Re}(z_x^{(1)}z_x^{(2)}z_x^{(3)})\right).
 \end{aligned}
$$
右边是三份独立全格自由态，有限图时把 (2) 中 $c(A)$ 增大到全格即可。最后一步是期望的级数比较，单项式的 Fourier 平均都非负，未用每个乘积因子非负。[三份磁场估计 (1)](third.md#结论)给 (3)。

写 $g_x=\mathbb E[f_x(\theta_x)\mid\mathcal F]$。逐点对条件密度作 Fourier 展开，得
$$
             g_x=\sum_{q\ge3}\operatorname{Re}(a_{q,x}F_{q,x}),
                    \qquad |a_{q,x}|\le 2\|f_x\|_\infty .
$$
级数绝对收敛。因为 $\sum_{q\ge3}(\sqrt{\epsilon_q}+b_q)<\infty$，在 (3) 上按与 $\sqrt{\epsilon_q}+b_q$ 成比例的权用 Hölder，即得
$\log\mathbb E e^{\sum g_x}\le C_\beta\sum\|f_x\|_\infty^2$。给定 $\mathcal F$ 后，$\sum(f_x-g_x)$ 是条件独立的有界中心化和，用 Hoeffding 引理即可得 (1)。两类格点同时出现时最后用一次 Cauchy 即可。

## 对嵌入 Ising 簇的读数

令 $X_x=\cos\theta_x$，$r_x=|X_x|$。在给定全部幅值后对第一色的符号取 Ising 的 Edwards–Sokal 开边，内部耦合为 $J_{xy}r_xr_y$。在有限自由图中给定幅值及开边后，各个簇 $C$ 的符号独立公平。对任意有限支撑实权 $w_x$ 及有界实函数 $b_x$，设
$$
      \bar b_x=
            \frac{\int |\cos\theta|\, b_x(|\cos\theta|)\,d\nu}
                 {\int |\cos\theta|\,d\nu},\qquad
      S_C=\sum_{x\in C}w_x(b_x(r_x)-\bar b_x).
$$
则
$$
          \boxed{\quad
             \mathbb E\prod_C\cosh(t S_C)
                         \le \exp\left(C_\beta t^2
                                     \sum_x w_x^2\|b_x\|_\infty^2\right).
          \quad}                                                    \tag{4}
$$
这是在 (1) 取 $f_x=t w_x\operatorname{sgn}(X_x)(b_x(r_x)-\bar b_x)$。该函数关于整体半转为奇，关于角反号为偶，且其一次余弦系数已扣净。若保留完整的簇连通关系取局部极限，(4) 也传到相应极限。

特别是在 $V$ 个点上取权一，其余处取零，且 $\|b_x\|_\infty\le1$，则
$$
       \mathbb E\sum_C S_C^2\le C_\beta V,\qquad
       \Pr\{\max_C |S_C|\ge t\sqrt V\}\le2e^{-c_\beta t^2}.
$$
因而同时对所有远大于 $\sqrt V$ 的簇，固定的幅值测试都按 $r\,d\nu/\nu(r)$ 的平均集中。这里簇的大小只计指定窗口内的点。例如 $b_x(r)=r$ 时，这个平均是 $\pi/4$。没有对给定整张开边表后的任意条件律断言同样的集中，也没有把簇内的幅值当成独立变量。
