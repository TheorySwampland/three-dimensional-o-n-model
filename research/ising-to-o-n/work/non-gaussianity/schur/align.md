# 真首达移荷差的平方完成

**研究推导，待复核。** 在[同总荷负型式](metric.md)中，把所有候选首达点一起代入，可以分开两种费用。第一种是两步移荷的方向变化，第二种只在要求逐点均方时出现。两种费用都还没有消去。

## 两步的量

取[真面预测移荷](metric.md#记号与结论)的有限图、面点 $i$ 及开侧非负窗 $f$。全篇令 $g=h=f$，用同一 $f$ 从左侧出发。选可见 $F$ 使每处系数模至多 $f_i$。以下各个整数表上的二次内积都已对面可见坐标积分。用 $q$ 表总荷零的表，$k$ 表总荷一的表。记
$$
  \begin{gathered}
    \psi(q)=\psi_q,\quad Z(k)=\psi_{z_f;k},\qquad
                  Q(q)=\psi_{|z_f|^2;q},\\
      a_i(q)=r_i U_{i;q}/\psi(q),\qquad
          (T u)(k)=\sum_i a_i(k-\delta_i)u(k-\delta_i),\\
      A(q)=(T^*Z)(q)=\sum_i a_i(q)Z(q+\delta_i),\qquad
               A_\pm(q)=\tfrac12[A(q)\pm A(-q)] .
  \end{gathered}
$$
$\psi,Z,Q$ 均按[真镜面](rotation.md#半图与端核)的同一方式除以全图配分平方根。$T\psi=Z$，且 $a_i(q)=a_i(-q)\ge0$。由[内部两端角系数的上界](rotation.md#给定可见自旋的证明)，在固定有限图上 $a_i$ 有界，因此各个算子和积分可按通常的平方空间理解。

置
$$
   G=\langle|z_f|^2\rangle,\quad B=\langle z_f\bar z_{\theta f}\rangle,\qquad
   \delta_4=\tfrac12\left(\|Q\|^2-
                  \langle z_f\bar z_{\theta f}|z_{\theta f}|^2\rangle
                                      -(G-B)^2\right).
$$
因此 $\|\psi\|^2=1,\ \|Z\|^2=B,\ \langle \psi,A_+\rangle=B,\
\langle\psi,Q\rangle=G$。$\|Q\|^2=\langle |z_f|^2|z_{\theta f}|^2\rangle$。沿用[磁链子列上的首穿投影](particle.md#记号)时，W 给 $\delta_4=o(1)$，因为相应的两份四点依次为 $G^2+B^2+o(1)$ 和 $2GB+o(1)$。

在固定 $k$ 处用[负型式](metric.md#记号与结论)的 $p_i,m_i,m_f,D$，写
$$
 \begin{aligned}
   w_i&=a_i(k-\delta_i)p_i/Z(k),\qquad
           \bar m=\sum_i w_i m_i,\\
   I&=\int Z(k)\sum_{i,j}
           a_i(k-\delta_i)a_j(k-\delta_j)D_{ij}\,d\lambda,\\
   I_0&=\int Z(k)^3\sum_i w_i\, D_{ii}/p_i^2\,d\lambda .
 \end{aligned}
$$
$w$ 是给定 $(v,k)$ 后的首达点概率，$d\lambda$ 在这里用总荷一的表。原真首达移荷积分是
$$
             \mathcal E=\int Z^2\sum_i w_i(m_i-m_f)^2\,d\lambda.
$$
对只取加权均值的版本，定义
$\mathcal E_{\rm av}=\int Z^2(\bar m-m_f)^2 d\lambda
             =\|T\psi_F-\psi_{F z_f}\|^2$。

## 两份估计

有
$$
 \boxed{\begin{aligned}
   \mathcal E_{\rm av}
           +\tfrac12\|Q-(G-B)\psi-A_+\|^2
          &\le \delta_4+\tfrac12\big(\|A_+\|^2-I\big),\\
   0\le\mathcal E-\mathcal E_{\rm av}
          &\le \tfrac12(I-I_0).
 \end{aligned}}                                                      \tag{1}
$$
第一行右端的差只用局部移荷后的 $a_i$，
$$
 \boxed{\begin{aligned}
      \|A_+\|^2-I
         =\|A_-\|^2+
            \tfrac12 \sum_{i,j}\int Z(q+\delta_i) Z(-q+\delta_j)
               [a_i(q')-a_i(q)] [a_j(q')-a_j(q)]\,d\lambda,
            \qquad q'=q+\delta_i-\delta_j .
 \end{aligned}}                                                      \tag{2}
$$
这里改用总荷零的表。相同位置、任意固定 $q$ 处的奇部也可写为
$$
      2A_-(q)=\sum_{i,j}\psi(q')\big[
                       a_i(q)a_j(q')-a_j(q)a_i(q')\big] .
$$
因此不随整数表变化的系数会使 (2) 消失。但即使此时，逐点版也还多一份 $I-I_0$。

证明第一行时，在[负型式 (1)](metric.md#记号与结论)中用面指标上的 $w_i/p_i$ 和新增窗 $f$ 上的 $-1/Z$，与 $p$ 正交。乘 $Z^2$，恢复与另一半的内积，得到
$$
         \mathcal E_{\rm av}
               \le\langle A,Q\rangle-
                 \tfrac12\langle z_f\bar z_{\theta f}
                                           |z_{\theta f}|^2\rangle
                   -\tfrac12 I .
$$
因 $Q$ 为偶，$\langle A,Q\rangle=\langle A_+,Q\rangle$。按 $\psi$ 的方向先扣掉已知常数再配平方即得 (1) 第一行。第二行使用
$$
  \sum_i w_i(m_i-\bar m)^2
        =\tfrac12\sum_{i,j}w_iw_j(m_i-m_j)^2
$$
和[逐对式 (2)](metric.md#记号与结论)。这一步不要求不同的 $w_i$ 相互独立。

最后把 $I$ 的变量换成 $q=k-\delta_i$，得
$$
 I=\sum_{i,j}\int Z(q+\delta_i) Z(-q+\delta_j)
                                      a_i(q)a_j(q')\,d\lambda .
$$
将 $a_j(q')$ 换为 $a_j(q)$ 就得到 $\langle A(q),A(-q)\rangle$。这两份积分都可用变换 $(q,i,j)\leftrightarrow(q',j,i)$，两次相减取平均即给 (2)。奇部公式直接由 $T\psi=Z$ 得到。

(1) 联用 (2) 的用意是把比较 $\mathcal E_{\rm av}$ 时的完整磁四点消去。右边是面荷的两步差，内部步列及所有时间都由实际首段系数给出。没有假定这些系数在一次移荷下接近不变。
