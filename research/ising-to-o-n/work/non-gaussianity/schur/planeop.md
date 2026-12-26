# 中心分配时全部面内箭数的条件协方差

**研究推导，待复核。** [回退的中心首达权](../duplicate/reverse.md)控制面内作用在一段时间上的移荷费。以下只看单一时刻，即恰好各分一半。两枚相距很远的面内有向边，在给定全部面荷以后的计数协方差平方，可按两枚二荷的相关计费。于是 $p<2$ 时，在带一份平衡磁源的参考律下，所有面内边的协方差读数有趋零的欧氏范数。

## 有限图的计数阵

取[面内分配](hop.md#面内作用的分配)在 $c=1/2$ 时的无源分配。$e=(i,j)$ 为面内有向边，$\alpha_e=J_{ij}r_i r_j/4$，$J$ 是全图边强，$d_e=\delta_i-\delta_j$。$L_e$ 读左半图在此方向的副本数。给定真面可见坐标和整数荷 $q$，记
$$
    C_{ef}(q)=\operatorname{Cov}(L_e,L_f\mid v,q),\qquad
            n_e(q)=\mathbb E[L_e\mid v,q].
$$
这里 $f=(k,l)$ 也表示面内有向边。假设度数及边强有统一上界。用 $\psi=\psi_c$，$dP=\psi^2 d\lambda$，其中 $d\lambda$ 为面可见先验投影和总荷零计数的乘积。若端点互异，则
$$
 \boxed{\qquad
         \mathbb E_P |C_{ef}|^2
                   \le C_0 J_{ij}J_{kl}\,
                        \langle z_i z_j\bar z_k\bar z_l\rangle .
     \qquad}                                                       \tag{1}
$$
端点有重合时可统一用常数上界。

确实 $n_e(q)=\alpha_e\psi(q-d_e)/\psi(q)$。对不同的边，
$$
     B_{ef}=\mathbb E[L_e L_f\mid v,q]
              =\alpha_e\alpha_f\psi(q-d_e-d_f)/\psi(q).
$$
按[真面四项交换](palm.md#四个系数的交换)，基指数取 $q-\delta_i-\delta_k$，有
$$
   \big|\sqrt{B_{ef}}-\sqrt{n_e n_f}\big|
       \le\frac{\sqrt{\alpha_e\alpha_f}}{\psi(q)}
           \sqrt{\psi(q-\delta_i+\delta_l)\psi(q-\delta_k+\delta_j)}.
$$
由[一荷改变次数至多一](count.md#允许的计数)，$B_{ef}=n_e(q)n_f(q-d_e)\le n_e(q)(1+n_f(q))$。故乘上两个根式的和再平方，除两个移位系数的乘积和 $\alpha_e\alpha_f/\psi(q)^2$ 以外，只需支付
$$
    C(1+n_e(q-\delta_i+\delta_l))^2
       +C(1+n_f(q-\delta_i+\delta_l))^2.
$$
在第一个移位系数上对次数用条件 Jensen，再和第二份系数拼回。四份半径正好将面相位插入变回实际同号对，给 (1) 的磁矩，另带至多两枚边副本数的平方。具体地，对这两枚边上的平面副本给指数矩，只须把各方向的权都放大到同一固定倍数，再把可见作用也放大，后一步只损失有界的实指数。于是按[真实边重数 (2)](../reconnect/edgecount.md#结论)逐一控制各个允许的配对，至多损失固定倍数。这就得到 (1)。端点重合的粗界由无源各角边副本数四阶矩有界即得。

## 中心的算子估计

固定三维零场最近邻单位球面、整数 $N\ge3$，在[偶周期点积磁化率端点](../../continuity/endpoint.md)取[指定态](../../continuity/sphere.md)，用[面内分配的平稳柱极限](hop.md#相邻两面支付全程)。写
$$
   p=\limsup_{r\to\infty}\log_r(r^3 b_r),\qquad
   \Delta=3-p,\qquad b_r^2=\langle z_0^2\bar z_{r e_1}^2\rangle .
$$
假定 $1<\Delta<2$。$\mathcal B$ 取主镜面上边长至多 $C R$ 的方片中的所有有向格边。对任意固定 $\epsilon>0$，
$$
 \boxed{\quad
      \big\|\,\||C_{\mathcal B}|\|_{\rm op}\,\big\|_{L^2(P)}
                  \lesssim_\epsilon R^{2/(1+\Delta)+\epsilon}.
       \quad}                                                      \tag{2}
$$
阵上的绝对值按逐项取。格距极限以前先取柱体积极限的上极限。

事实上由[指定一步的移标签](../continuation/velocity.md#指定步的删边)可将 (1) 右边两个同号对各合并到一点，故距离 $r\ge4$ 的两条边，协方差平方的均值至多为 $C_\epsilon r^{-2\Delta+2\epsilon}$。用到二荷离轴点值的轴向上界，或[双荷逐腿界](../twoplane/envelope.md#分离多点)取包络幂大于 $\Delta$。在距离 $d$ 处分开。近处每行最多 $O(d^2)$ 条，故算子范数至多 $C d^2$ 乘最大对角元。该最大值的二阶范数至多 $C\log^2(2+R)$，因 $L_e$ 有[统一指数尾](count.md#一份加权估计)，对角元至多是 $L_e^2$ 的条件均值。远处用 Hilbert–Schmidt 范数，其平方均值至多为
$$
         C_\epsilon R^2\sum_{r\ge d} r^{1-2\Delta+2\epsilon}
                        \le C'_\epsilon R^2 d^{2-2\Delta+2\epsilon}.
$$
先取充分小的 $\epsilon$，用 $d=R^{1/(1+\Delta)}$ 取整，再调整 $\epsilon$ 即得 (2)。

## 单时刻的预测

沿同一个[宽二荷纪录](../twoplane/regular.md#结论)，取[两边不同的磁源](../duplicate/reverse.md#两边取不同磁源)中的体磁多项式 $F$ 和平衡的平面腿乘积 $Q$，$F$ 只用可见坐标。无源可取 $Q=1$。写 $W=\psi_{c;Q}$，$m(q)=\psi_{c;F}(q)/\psi(q)$，并置
$$
       T(q)=\left(\sum_{e\in\mathcal B} n_e(q)^2
                          |m(q-d_e)-m(q)|^2\right)^{1/2}.
$$
有
$$
 \boxed{\quad
       \int T\,\psi W\,d\lambda+\|T\|_{L^{4/3}(P)}
          \lesssim_\epsilon R^{-\frac{\Delta-1}{2(1+\Delta)}+\epsilon}.
       \quad}                                                      \tag{3}
$$

从 $t=0$ 走到 $c$，保留这段的所有面内有向边副本数。在末表 $q$ 给定下，令 $V(q)$ 为早表预测 $m_0$ 的条件方差。确定整套副本数后早表已知，所有 $L_e$ 只读这一段。故
$$
    n_e(q)\big(m(q-d_e)-m(q)\big)
          =\operatorname{Cov}(L_e,m_0\mid v,q),\qquad
       T(q)^2\le V(q)\,\|C_{\mathcal B}(q)\|_{\rm op}.
$$
第一式按指定一份副本消去它得到，第二式将协方差向量与任意单位列作内积。因为右侧 $W$ 只看末表，[回退的能量式](../duplicate/reverse.md#两边取不同磁源)给
$$
              \int V\psi W\,d\lambda\lesssim R^{-1}.
$$
而 $\int\|C_{\mathcal B}\|_{\rm op}\psi W\,d\lambda$ 至多是 (2) 左边乘 $\|W\|_2$，后者由固定阶磁矩有界。故 (3) 第一项用 Cauchy 即得。令 $W=\psi$，对两个平方根分别取二阶和四阶范数便得第二项。

因 $n_e(q)n_{\bar e}(q-d_e)=\alpha_e^2$，可把 $T$ 中的 $n_e(q)$ 同时换成 $r_i^2 r_j^2$，上界的任意小幂损失保留。事实上对向边的移荷后次数至多为 $1+n_{\bar e}(q)$。在 $\max_{e\in\mathcal B} n_e\le C_M\log(2+R)$ 的部分只多一个对数；其余可用 $F$ 的固定多项式上界，$P$ 下任意负幂的尾积分，再用 $\|W\|_2\lesssim1$。

## 真首达的密度

取[真首达权](palm.md#单个表) $\lambda_i=r_i U_i Z_i$，$\Gamma=\psi+\psi_{|z_f|^2}$，$d\nu=\psi\Gamma\,d\lambda$（与该页选用的参考律不同）。以 $P_R$ 表上述方片。从每个位置选至多一条片内相邻边 $e(i)=(i,j)$，允许看全记录。则
$$
  \mathcal D(q)=\sum_{i\in P_R}
             \frac{\lambda_i(q)}{\psi(q)\Gamma(q)}r_i^2 r_j^2
                                      |m(q-d_{e(i)})-m(q)|
$$
在 $\nu$ 下按 $2/3$ 阶矩趋零，且可把移位方向反过来。事实上由[单处的首达上界](../duplicate/reverse.md#中心首达权按无源记录回退)，$\lambda_i\le4\psi\Gamma$。所以逐表用 Cauchy 得到 $\mathcal D\le2 T_*\sqrt{L}$，其中 $T_*$ 是 (3) 的替换版本，
$$
          L=\sum_{i\in P_R}\lambda_i/(\psi\Gamma),\qquad
                         \int L\,d\nu\lesssim1 .
$$
由 (3) 先用 $W=\psi$，再用 $W=\psi_{|z_f|^2}$，对两因子以一次及二次矩控制即得。要把这份中心分配的估计升到真首达律上的一次均值，仍需对大 $L$ 的部分作一致可积性估计。
