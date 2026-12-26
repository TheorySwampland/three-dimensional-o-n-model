# 有噪声的整球报告保留远腿的实际二点

**有限图定理与原格推论，研究推导待复核。** 取任意有限铁磁零场 XY 图，可先用任意 $0\le q_i\le1$ 削弱。记 $s_i=\sqrt{q_i}(\cos\theta_i,\sin\theta_i)$，读数和指数中的每一腿均用这个振幅。考虑非负表 $f$ 及独立标准平面高斯 $\zeta_i$，记
$$
    S_f=\sum_i f_i s_i,\qquad
    \mathcal Y_i=\sqrt{\lambda_i}\,s_i+\zeta_i,\qquad
    H_{fi}=E[S_f\cdot s_i],\qquad
    V_\lambda(f)=\sum_i\lambda_i H_{fi}^2 .
$$
精度 $\lambda_i\ge0$，外腿 $f$ 可以与观测支撑相交。这里的二点在**实际削弱图**上算。

## 结论

写 $\Lambda=\operatorname{diag}(\lambda_i)$，$K_0(i,j)=E[s_i\cdot s_j]/2$。有绝对常数 $c,C>0$，当 $A_0=\sqrt\Lambda K_0\sqrt\Lambda$ 满足 $\|A_0\|\le c$ 时，
$$
  \boxed{\qquad
       \frac{V_\lambda(f)}{2(1+\|A_0\|)}
        \le E|E[S_f\mid\mathcal Y]|^2
        \le C e^{C\operatorname{Tr} A_0^4}\,V_\lambda(f) .
       \qquad}                                                       \tag{1}
$$
左边只用线性回归，对两个分量各用报告协方差 $I+A_0$ 即得。右边允许报告的维数、$\operatorname{Tr} A_0^2$ 乃至 $\operatorname{Tr} A_0^3$ 无界。

精度较大时可换用辅助非负纵场 $h$。令 $K_h$ 为单色横向二点，$m_i=E_h s_i^1$，取固定 $M=64$，写
$$
      L=M\Lambda,\qquad A=\sqrt L K_h\sqrt L,\qquad
       N=m^{\mathsf T}Lm,\qquad
       U_h(f)=m(f)^2+\|\sqrt L K_h f\|^2 .
$$
只要 $\|A\|\le 1/100$，便有
$$
       E|E[S_f\mid\mathcal Y]|^2
            \le C \exp\!\big(C(N+\operatorname{Tr} A^4)\big) U_h(f).
                                                                    \tag{2}
$$
辅助场只在右端使用。取 $h=0$ 即得 (1)。

## 两张正图

将报告精度提高到 $L$，写 $U=\sqrt L s$，取
$$
  S_0=A(I-2A)^{-1},\qquad Q=\mathcal N(0,(I+S_0)\otimes I_2).
$$
相对于 $Q$，设 $p$ 是提高精度后的报告密度，$n$ 是向量测度
$E[S_f\mathbf1_{\{U+\zeta\in dy\}}]$ 的密度。取两份独立原图，用上标 $1,2$ 区分，记
$$
 D=\tfrac12(U^1+U^2)^{\mathsf T}(A\otimes I_2)(U^1+U^2),
 \qquad \xi=S_f^1\cdot S_f^2 .
$$
对两份报告作高斯积分，写 $E_1$ 为两层零场增边 $U^1\cdot U^2$ 后的真实平均，有
$$
 \begin{aligned}
     \|p\|_{L^2(Q)}^2
       &=\frac{\det(I-A)^2}{\det(I-2A)}\, E e^{U^1\cdot U^2}\ E_1 e^{-D}
            \le \exp\!\big(C(N+\operatorname{Tr} A^4)\big),\\
     \frac{\|n\|_{L^2(Q)}^2}{\|p\|_{L^2(Q)}^2}
       &=\frac{E_1[\xi e^{-D}]}{E_1 e^{-D}}
         \le \frac{E_1[\xi e^{D}]}{E_1 e^{D}} .
 \end{aligned}                                                       \tag{3}
$$

第一行是[匹配高斯与三次迹的抵消](../winding/second.md#匹配高斯的平方积分)在两张独立图上的情形。具体地，该处 (4) 的交叉块取零，$C_0=\operatorname{diag}(A,A)$。增边量由[竖边增压 (2)](../winding/rung.md#竖边的三个估计)控制在 $\operatorname{Tr}A^2+C(N+\operatorname{Tr}A^4)$。同处的横向核预解式与均值估计给[三次迹的系数 (7)–(8)](../winding/second.md#三次迹的系数)，即
$$
        E_1 D\ge 2\operatorname{Tr}(A^2+A^3)-C(N+\operatorname{Tr}A^4).
$$
再用[中心化负二次型 (9)](../winding/second.md#中心化负二次型)，和对数行列式的 $\operatorname{Tr} A^2+2\operatorname{Tr} A^3+O(\operatorname{Tr} A^4)$ 相加。这里所有增边与读数的振幅都可以预先移入边权、场和端权，零振幅处也适用。

第二行的不等式只用零场 Ginibre。给 $E_1$ 下的整张双层图再取一份独立副本，以撇号区分。对任意 $k\ge0$，
$$
        E_1^{\otimes2}[(\xi-\xi')(D-D')^k]\ge0 .
$$
确实 $\xi,D$ 都是非负系数的余弦偶极和。逐项用[偶数个能量差 (3)](../arm/even.md#有限图的偶次不等式)，奇数个差由交换副本为零。求和即得 $E_1^{\otimes2}[(\xi-\xi')e^{D-D'}]\ge0$，正是 (3)。这样处理外腿无需把 $e^{-D}$ 展开后逐项取绝对值。

## 正图上的交叉响应

(3) 末项的底图是已有竖边的双层图再加正的偶极 $D$。先用 Ginibre 增场至两层都有 $h$。将两种增边一起从零增至一，写
$$
    P=\begin{pmatrix}0&I\\I&0\end{pmatrix},\qquad
    W=P+\begin{pmatrix}A&A\\ A&A\end{pmatrix},\qquad
    \mathcal L=\operatorname{diag}(L,L).
$$
所加作用是 $\tfrac12 s^{\mathsf T}\sqrt{\mathcal L}W\sqrt{\mathcal L}s$，两色求和。对角项是常数。$W$ 逐项非负，$\|W\|\le 2$。以 $K_x,m_x$ 表增边比例 $x$ 时的横向核和纵向磁化，令 $C_x=\sqrt{\mathcal L}K_x\sqrt{\mathcal L}$，$b_x=\sqrt{\mathcal L}m_x$。由[普通边导数 (1)](../../large-charge/derivative.md)和 Ward，
$$
          C_x'\le C_x W C_x,\qquad b_x'\le C_x W b_x
                          \qquad\text{逐项}.
$$
记 $f_j$ 为只在第 $j$ 层读 $f$ 的表，$w_j(x)=\sqrt{\mathcal L}K_x f_j$，同样有 $w_j'(x)\le C_x W w_j(x)$。预解式给
$$
   \sup_x\|C_x\|\le2\|A\|,\qquad
   \sup_x\|b_x\|\le 2\sqrt{2N},\qquad
   \sup_x\|w_j(x)\|\le2\|\sqrt L K_h f\| .
$$
这里 $0\le x\le1$，矩阵的比较解是 $(I-x C_0W)^{-1}C_0$，向量右端同用 $(I-x C_0 W)^{-1}$ 作用在初值。最后再用
$$
       \partial_x K_x(f_1,f_2)\le w_1(x)^{\mathsf T}W w_2(x),
       \qquad \partial_x m_x(f_j)\le w_j(x)^{\mathsf T}W b_x .
$$
初始交叉项为零。由纵向连通核不超过横向核，(3) 的末项至多
$$
             2K_1(f_1,f_2)+m_1(f_1)m_1(f_2)
                       \le C(1+N)\,U_h(f).
$$
特别两枚外腿各须保留一次进入观测表的实际响应或辅助磁化。

## 恢复真实的报告律

从高精度报告乘 $1/\sqrt M$ 再补独立标准差 $\sqrt{1-1/M}$ 的高斯，得到原报告。参考 $Q$ 同时送到 $Q_0$，新密度记 $p_0,n_0$。两端白化后，高斯通道的相关算子范数至多 $\sqrt{2/M}$。按[超收缩、反超收缩与插值](../winding/mirror.md#体积的条件密度)，
$$
       \|n_0\|_{L^4(Q_0)}\le C\|n\|_{L^2(Q)},\qquad
       \int p_0^{-2}\,dQ_0\le\bigg(\int p^2\,dQ\bigg)^{2/3}.
$$
第二式用 $r=3/4$，足够的相关系数是 $1/\sqrt{12}$。对余下的高斯收缩用条件 Jensen。于是
$$
       E|E[S_f\mid\mathcal Y]|^2=\int |n_0|^2/p_0\,dQ_0
               \le \|n_0\|_{L^4(Q_0)}^2
                                     \bigg(\int p_0^{-2}\,dQ_0\bigg)^{1/2}.
$$
代入 (3) 即得 (2)。

## 球中的实际二点

取三维最近邻自由 XY 的 $\beta_\chi$，沿用[真角预测判据](projection.md)的 $X_r,a_r=X_r/r^3$，$B=Q_r(o)$。只在当前半径假设
$$
                X_l/X_r\le C_0(l/r)^p
                       \qquad(1\le l\le r),\qquad p>3/4 .          \tag{4}
$$
对任意有限自由子图、减边与振幅削弱，在 $2B$ 上作全部两色报告，$\lambda_i=t/X_r$。当 $0<t\le c_0$ 时有
$$
   \boxed{\qquad
       E_q|E_q[S_f\mid\mathcal Y]|^2
                    \asymp \frac{t}{X_r}\sum_{i\in 2B}(H^q_{fi})^2 .
        \qquad}                                                     \tag{5}
$$
常数只依赖 (4)。事实上恢复全格给 $\|A_0\|\lesssim t$。对 $G$ 截在 $Q_{4r}$，由位置比较及 (4) 在壳上求和，
$$
      \sum G^{4/3}\lesssim r^3 a_r^{4/3},\qquad
      \operatorname{Tr} A_0^4
         \lesssim (t/X_r)^4 r^3\|G*G\|_2^2
         \lesssim (t/X_r)^4 r^3\|G\|_{4/3}^4\lesssim t^4 .
$$
故 (1) 适用。尤其对[远端体窗](projection.md#一个球上的预测)，不论实际图如何产生，
$$
     \frac{a_r}{a_R}E_q|E_q[S_f\mid\mathcal Y]|^2
                              \lesssim t\, m_B^q(f)/\sqrt{a_R}.      \tag{6}
$$
这里只用 $H^q_{fi}\lesssim\sqrt{a_R}$。对距离 $R$ 的单点，预测平方至多 $Ct a_R^2/a_r$。因此[真角预测判据 (1)](projection.md#一个球上的预测)在软报告下已成立。由 (5)，这里用非线性报告预测比只用线性预测至多多出固定因子。仍须控制真角观测在这个单位上的额外贡献。

在[正下密度的二荷增长纪录](../winding/prefix.md#结论)上，还可将 (5) 的上界用于任意 $t>0$，额外乘
$\exp(C(t+t^{1/\delta}))$，其中 $\delta$ 取所引文的值。注意该文的 $a_r$ 在这里写成 $\sqrt{a_r}$。确实在报告支撑上取
$$
   h_i=L_{ii}\sqrt{a_r}\,C_1(1+t^{\theta/\delta}),\qquad
               \theta=(1-\delta)/2 .
$$
由所引文 (1) 对任意削弱图的磁化上界和 Ward，取 $C_1$ 足够大使 $\|A\|\le1/100$。由 $\sum_i L_{ii}a_r\lesssim t$ 及同一行和估计，
$$
 N\lesssim t+t^{1/\delta},\qquad
 U_h(f)\lesssim (1+t+t^{1/\delta}) V_\lambda(f).
$$
第二式用 $K_h\le K_0$ 逐项及 $m(f)=K_h(f,h)$。四次迹由 (4) 给 $O(t^4)$，可缩小 $\delta$ 至 $1/4$ 以下，也可在此用 $\|A\|\le1/100$ 和该纪录上 $\operatorname{Tr} A_0^2\lesssim t^2$ 给 $O(\min(t^2,t^4))$。用 (2) 即得此增强。
