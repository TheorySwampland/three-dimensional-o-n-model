# 开迹总份额的双侧指数矩

**研究推导，待复核。** [切段计数](count.md)还控制负 Laplace 变换。关键是先用层间角曲率控制没有任何开迹被切中的概率，再把曲率从下估到未改权的一阶项。这使正负两侧都在真实均值处中心化。

## 有限图

沿用[总份额](count.md#未改权的指数矩)的 $R_i,m,G$。取任意实权 $\lambda_i$，置
$$
    A=\operatorname{diag}(\sqrt{|\lambda_i|}),\qquad H=A G A,\qquad
    b=A m,\qquad q=\|H\|_{\rm op}.
$$
若 $q\le1/4$，则有绝对常数 $C$ 使
$$
 \boxed{\quad
    \log\mathbb E\exp\sum_i\lambda_i(R_i-m_i^2)
          \le C\big[\operatorname{tr}(H^2)+b^{\mathsf T}H b\big].
 \quad}                                                             \tag{1}
$$
左边在没有层间边的两份独立物理流上取值。特别对 $\lambda=t f$，$f$ 为任意实函数，记
$$
 V_f=\sum_{ij}|f_i f_j|(G(i,j)^2+m_i m_j G(i,j)),\qquad
 Q_f=\big\|\sqrt{|f|}G\sqrt{|f|}\big\|_{\rm op}.
$$
只要 $f$ 非零，对所有 $u>0$，
$$
     \Pr\left(\left|\sum_i f_i(R_i-m_i^2)\right|>u\right)
               \le 2\exp[-c\min(u^2/V_f,u/Q_f)].                    \tag{2}
$$
这是用正负两侧指数 Markov 及 $|t|\le1/(4Q_f)$。

## 无标概率

先取 $\lambda\ge0$。记正层间强度 $\lambda$ 时的配分比为 $D_\lambda=\mathcal Z_\lambda(0)/\mathcal Z_0(0)$，对应[改权 (1)](segment.md#切段的概率律)。给定改权的未切表，开迹全部无标的概率是 $\exp(-2\sum_i\lambda_i R_i)$。乘回改权，闭圈与余量的因子都至少为一。由[切段计数 (1)](count.md#两个角度试验)在 $z=0$ 的值，
$$
   \mathbb E e^{-\sum_i\lambda_i R_i}
       \le D_\lambda\,\Pr_\lambda(L=0)
       \le D_\lambda e^{-2T_{\rm lay}} .                            \tag{3}
$$
这里 $T_{\rm lay}$ 是把双层全部标签按物理层分成两组的相对角曲率。最后一步用独立 Bernoulli 和取零概率不超过均值负指数，再取截断极限。

## 层间角曲率的下界

令 $K^{11},K^{12}$ 为加正层间边后同层、异层的横向核，$m^\lambda$ 为任一层的纵磁化。使所有竖边有同一相位偏移，等效于两组端标签作同量相对转角。记 $O_i=\cos(\theta_i-\theta'_i)$，$B_i=\sin(\theta_i-\theta'_i)$，则
$$
  T_{\rm lay}=\sum_i\lambda_i\langle O_i\rangle_\lambda
                -\sum_{ij}\lambda_i\lambda_j\langle B_i B_j\rangle_\lambda .
$$
第一项由 Ginibre 至少为 $\sum_i\lambda_i m_i^2=\|b\|^2$。第二项用
$$
             \langle B_i B_j\rangle_\lambda
               \le 2K^{11}(i,j)
                 \left(K^{11}(i,j)+m^\lambda_i m^\lambda_j\right). \tag{4}
$$
确实把 $B_i$ 写成 $Y_i X'_i-X_i Y'_i$，两个带负号的实色矩非负。其余两项各抽去两枚横向腿所连的路，在余图从上估计纵向二点，得到 (4)，见[异色腿比较](axis.md#先折叠后配方向)。

逐项有
$$
      A K^{11} A\le H(I-H^2)^{-1},\qquad
      A m^\lambda\le(I-H)^{-1}b .
$$
第一式可在两层中[按过层次数](fold.md#一条路径穿过两个副本)逐段舍去削弱，同层只留偶数次穿越。第二式把最后一段合到场上给 $m$，或用[双层微分不等式](../charge/difference.md#小盒内真实的双层磁化)。故 (4) 对 $\lambda_i\lambda_j$ 求和至多为
$$
  2\operatorname{tr}\big[H^2(I-H^2)^{-2}\big]
       +2 b^{\mathsf T}H(I-H^2)^{-1}(I-H)^{-2}b
 \le C\big[\operatorname{tr}(H^2)+b^{\mathsf T}H b\big],
$$
其中 $q\le1/2$ 即可。因而
$$
      T_{\rm lay}\ge \|b\|^2-C\big[\operatorname{tr}(H^2)+b^{\mathsf T}H b\big].
$$
由[正侧指数矩的高斯放大](count.md#未改权的指数矩)，$\log D_\lambda\le \|b\|^2+C[\operatorname{tr}(H^2)+b^{\mathsf T}H b]$。代入 (3) 后，一阶项恰为 $-\|b\|^2$，得到 (1) 的负侧。正侧由同一高斯放大直接给出。对有号 $\lambda$，分正负部分用 Cauchy，各自付双倍权。对应算子范数至多 $2q$，二次误差的非负项之和至多放大四倍。这证明 (1)。

## 一条稀疏窗列

在[稀疏窗列](count.md#未改权的指数矩)的三维前提下，任取 $|d_j|\le1$，置 $f_i=\mathcal X_s^{-1}\sum_{j=1}^n d_j\mathbf1_{i\in Q_j}$。有 $Q_f\le C$ 及 $V_f\le C n$。因此以 $C_\epsilon e^{-c_\epsilon n}$ 为例外概率，测试偏差至多 $\epsilon n$。若每窗上还有 $m_i\ge c_0 a_s$，则每条固定的窗列以该概率精度具有至少 $c_0^2 n/2$ 的归一总份额。该结论可同时用于至多 $\exp(c_\epsilon n/2)$ 条预定窗列。它未规定这些份额是否在同一条开迹上，也没有排除回到同一边界的开迹。
