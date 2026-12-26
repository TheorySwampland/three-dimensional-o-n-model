# 同时截断所有区间的低磁化部分

研究推导，待复核。沿用[场腿路径](bridge.md)的弱场同阶序列，$u=M^{1/5}$，$h\asymp u^{11}$。指标 $p,q$ 为同一路径上的访问编号，$I(p,q)$ 为两者间的闭区间。记
$$
       m_{pq}=m_{x_p}(a^{I(p,q)}),\qquad
       Q_{pq}=Q_{x_p}(a^{I(p,q)}).
$$
$m$ 乘回活动半径，$Q$ 是单位圆周的二次谐波。对每个 $p$，允许看完整条路径后选择 $q$。空集上的最大值约定为零。则
$$
 \boxed{\begin{aligned}
   \mathbb E_\sigma\sum_p\max_{q:m_{pq}\le\delta u}Q_{pq}
                             &\le C\delta &&(0<\delta\le1),\\
   \mathbb E_\sigma\sum_p\max_{q:Q_{pq}>K m_{pq}^4}Q_{pq}
                             &\le C K^{-1/5} &&(K\ge1).
 \end{aligned}}                                                       \tag{1}
$$
这里可在每一步内连续释放长度，最大值改成对连续时刻的上确界。第一式在单独一个完整方向的终值上由[按导数选标记](bridge.md#按实际导数选择访问)的矩估计可见。以下用转动控制首次越过某一磁化水平之前已经累积的二次谐波。

## 加一枚荷

在[投影前缀](prefix.md)中取不带最后倍数的 $P_i^\circ$，记 $x=m_i$，$A_i=a_i Q_i$。给定活动半径后的单位角读数写成 $C(k,l)=E_a(\omega_i^k\omega_j^l)$。由[反号超模及同号子模](../pressure/cross.md#两处的反号比较)，
$$
  C(1,0)\,[C(2,-1)-C(2,1)]
       \ge C(2,0)\,[C(1,-1)-C(1,1)] .
$$
两点相同时也成立，可把两枚源标号分别置于同一处。用[末端角读数](transfer.md#在转动公式里保留一枚末端)，乘回半径即得
$$
                 T_{ij}Q_i\le 2 x L_2(i,j)/a_i .                    \tag{2}
$$

## 沿激活过程积分

从编号 $p$ 开始，按 $p,p+1,\ldots,n$ 的顺序释放长度，$i=x_p$。对这段过程用 $d\log m_i$ 表示沿每个连续单坐标增量的积分。对 $0<t\le u$ 有
$$
       \boxed{\qquad
          \mathbb E_\sigma\sum_p
            \int_{\{m_i\le 2t\}} Q_i\,d\log m_i
                                     \le C\,t/u .
               \qquad}                                              \tag{3}
$$
设 $f(x)=\min(x,2t)$。由[两段释放](bridge.md#相反的释放顺序)的第一式，段内可用任意非负被积函数，乘回因子 $hM$ 后，(3) 左侧等于
$$
      2\sum_j P_i^\circ\big(
                T_{ij} w_j Q_i\, x^{-1}\partial_j f(x)\big)
            \le 4\sum_j P_i^\circ\big(
                w_j L_2(i,j) a_i^{-1}\partial_j f(x)\big).
$$
这里已用平移消去体积，$\partial_j$ 始终对活动平方半径求导。对上界使用[带末端转动 (5)](transfer.md#在转动公式里保留一枚末端)第二式，取 $k=2$ 和测试 $f(x)/(a_i+\eta)$，$\eta>0$。该测试可以有负导数，使用的是等式。将对分母的导数移到右边，舍去 $w_i x f/(a_i+\eta)$ 对应的非正项，令 $\eta\downarrow0$，得到上界
$$
    2 P_i^\circ\big(Q_i f(x)\big)
           +4 P_i^\circ\big(w_i L_2(i,i) a_i^{-2} f(x)\big).
$$
截断可先取光滑逼近，左侧由单调收敛传极限。因 $4 L_2(i,i)=a_i x-C_3(i)\le a_i x$，所需两项矩为
$$
          P_i^\circ(Q_i)\le C M^3,\qquad
          P_i^\circ(w_i x/a_i)\le C M^3 .                          \tag{4}
$$
第一项见[单位角矩 (4)](bridge.md#两个方向上的总量)。第二项与[局部费用 (5)](interval.md#起点与总量)相同，只有一枚活动正荷，因此接回后共三条通到场的路。除以 $a_i$ 在 Beta 积分上可行，因这一枚正荷要求至少一个活动普通端，第一参数未除之前至少为二。局部度数矩仍按固定倍吸收。于是右侧至多为 $C t M^3$，除以 $hM$ 即得 (3)。

## 从一次越过到全部截断

若最终 $m_{p,n}\le 2t$，从 $p$ 开始的正向过程的 $Q$ 至多为 $Q_{p,n}$。由[访问时的读数 (3)](bridge.md#两个方向上的总量)和 (4)，
$$
    \mathbb E_\sigma\sum_p Q_{p,n}\mathbf1_{\{m_{p,n}\le2t\}}
               \le \frac{2t}{hM} P_i^\circ(Q_i)\le C t/u .
$$
若最终 $m_{p,n}>2t$ 且有某一时刻 $m_i\le t$，则以后从 $t$ 到 $2t$ 的连续上升中，$Q_i$ 不会降低。故 (3) 中相应的积分至少是先前低磁化部分的 $Q$ 上确界乘 $\log 2$。取 $t=\delta u$，再用反向对称性给出 (1) 第一式。

另有
$$
            \mathbb E_\sigma\sum_p \max_q Q_{pq}^2\le C u^4 .
$$
只需看两端。对正向终值用 $x Q_i^2\le C_3^{\rm unit}(i)$、[单位角矩和访问公式](bridge.md#两个方向上的总量)，上界为 $C M^4/(h M)$。当 $Q_{pq}>K m_{pq}^4$ 且 $m_{pq}>\delta u$ 时，必有 $Q_{pq}>K\delta^4 u^4$。因此 (1) 第二式的左侧至多为 $C(\delta+1/(K\delta^4))$。取 $\delta=K^{-1/5}$ 即得。

## 对混合增量的作用

在[区间增量](interval.md#端点读数)中取 $Z_{pq}=m_{pq}^2$。设 $\mathcal B_p$ 包含满足 $q\ne p$、$G_{x_p x_q}\le L M^2$、$x_q\ne x_p$ 且 $Q_{qp}>K m_{qp}^4$ 的全部 $q$，无其它项。则
$$
          \mathbb E_\sigma
             \left(\sum_p\left(\sum_{q\in\mathcal B_p}
                                  d_{pq}\right)^2\right)^{1/2}
                      \le C(1+L)^{3/5}K^{-1/10}.                   \tag{5}
$$
对每行先用 Cauchy，第一因子用 $d_{pq}/\sqrt{Q_{qp}}$，另一因子的平方至多是 (1) 第二行求和号里的量对 $q$ 的总和。对 $p$ 求和并对期望再用 Cauchy，代入[区间释放平方和 (2)](../pressure/interval.md#结论)及 (1) 即得。

这给出了两个方向及所有子区间共同的删项费用。在[交替递推](closed.md#同一对编号的两次使用)中其余项的平方和还可能随 $K$ 增长，不能把 (5) 的负幂当作能吸收指数放大的误差。
