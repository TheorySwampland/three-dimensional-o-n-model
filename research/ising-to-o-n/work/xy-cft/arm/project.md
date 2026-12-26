# 两层差响应及切段核由单层实色路控制

**研究推导，待复核。** 在[双层切段网络](segment.md)中，用一次共同高斯场把两层条件独立。按[任意实向量场的协方差比较](../../continuity/real-wick.md#被标记的一条路)，差响应的整个二阶矩可由原纵场的两条实色路表示。换回单层时要保留各条路的对角损失和两张余图的耦合配分比。

## 平方密度下的路

有限铁磁 XY 图，单位圆，非负纵场 $h$。$Z_p(H)$ 表示按 $p_i\in[0,1]$ 削弱全部振幅、场和读数的配分，$H_i$ 为任一实平面向量。把沿第一轴的 $h$ 也记为 $h$。对两层有同样的普通边和场，在每个 $i$ 加竖边 $\lambda_i\ge0$，记
$$
 B_{p,q}=\left\langle\exp\sum_i\lambda_i
                          s_i\cdot s_i'\right\rangle_{p,h\,;\,q,h},
            \qquad B=B_{1,1},
$$
其中底下两层独立，$s_i,s_i'$ 已含各自振幅。层间耦合后的真平均记为 $\langle\,\cdot\,\rangle_\lambda$。取独立标准平面高斯 $\xi_i$，令
$$
            H_i=h_i e_1+\sqrt{\lambda_i}\xi_i,\qquad
  d\eta(\xi)=\frac{Z_1(H)^2}{\mathbb E_\xi Z_1(H)^2}\,d\gamma(\xi).
$$
在 $\eta$ 下按 $H$ 取两份独立条件样本，积分后恰得耦合图。确实
$$
 \mathbb E_\xi Z_p(H)Z_q(H)
       = e^{\frac12\sum_i\lambda_i(p_i^2+q_i^2)}
                         Z_p(h)Z_q(h) B_{p,q}.                       \tag{1}
$$

令 $K^\circ_H(a,b)$ 为单层原振幅、场 $H$ 下两枚标腿在实色配对中直接相连的核，归一使 $K^\circ_h=K_h$ 为原纵场的单分量横向核。$a,b$ 可以是任意非负权。按[抽路公式](vacuum.md#记号与抽路)，用 $d\mu_{ab,h}(p)$ 表示原纵场横向开路，记
$$
 d_\lambda(p)=\exp\left[-\tfrac12\sum_i\lambda_i(1-p_i^2)\right],
 \qquad L(a,b)=\int d_\lambda(p)\sqrt{B_{p,1}/B}\,d\mu_{ab,h}(p).
$$
则有
$$
 \boxed{\begin{aligned}
   \mathbb E_\eta K^\circ_H(a,b)
       &=\int d_\lambda(p)\frac{B_{p,1}}B\,d\mu_{ab,h}(p),\\
   \mathbb E_\eta K^\circ_H(a,b)K^\circ_H(c,d)
       &=\iint d_\lambda(p)d_\lambda(q)\frac{B_{p,q}}B
                    \,d\mu_{ab,h}(p)\,d\mu_{cd,h}(q)\\
       &\le L(a,b)L(c,d) .
 \end{aligned}}                                                     \tag{2}
$$
事实上
$$
   K^\circ_H(a,b) =
       \int\frac{Z_p(H)Z_1(h)}{Z_p(h)Z_1(H)}\,d\mu_{ab,h}(p).
$$
这里实向量场不必同向，但抽去指定相连路后，其余场的有号展开精确求和为正配分。乘平方密度并用 (1)，得到两式。由[两图增边比较](vacuum.md)，$B_{p,q}\le\min(B_{p,1},B_{1,q})$，故可用几何平均放大。特别 $L\le K_h$ 逐项成立。

## 非负切段核

把两层的端标签统一加在相同格点。写
$$
 K^-_\lambda(a,b)=\tfrac12\langle(Y_a-Y'_a)(Y_b-Y'_b)\rangle_\lambda,
 \qquad B_i^*=\sin(\theta_i-\theta'_i),\qquad
 O_i=\cos(\theta_i-\theta'_i).
$$
由[实场比较](../../continuity/real-wick.md#被标记的一条路)，$\|\operatorname{Cov}_H(s_i,s_j)\|_{\rm op}\le K^\circ_H(i,j)$。设 $\sigma_i^2=\langle O_i\rangle_\lambda$，$\sigma_{ij}^2=\langle O_i O_j\rangle_\lambda$，均取非负平方根。则
$$
 \boxed{\begin{aligned}
 0\le K^-_\lambda(a,b)
       &\le\int d_\lambda(p)\frac{B_{p,1}}B\,d\mu_{ab,h}(p)
                           \le L(a,b)\le K_h(a,b),\\
 0\le\langle(Y_a-Y'_a)B_i^*\rangle_\lambda
       &\le 2\sigma_i L(a,i),\\
 0\le\langle B_i^* B_j^*\rangle_\lambda
       &\le 2\sigma_{ij} L(i,j).
 \end{aligned}}                                                     \tag{3}
$$
因而[切段网络 (5)](segment.md#能量及直接贯穿)的三个不同标签系数都可用原图上的一条实色路从上估计。非负性由该网络，零耦合位置可取极限；第一式也由折叠得到非负性。

为证上界，记 $m_i^H=\langle s_i\rangle_H$，$M_{ij}^H=\langle s_i s_j^{\mathsf T}\rangle_H$。则
$$
     \sigma_i^2=\mathbb E_\eta |m_i^H|^2,\qquad
     \sigma_{ij}^2=\mathbb E_\eta \|M_{ij}^H\|_{\rm HS}^2 .
$$
第一式的差响应等于 $\eta$ 下单层条件协方差的平均。第二式在给定 $H$ 后，两个副本条件独立，所测量为
$$
     2\left[\operatorname{Cov}_H(Y_a,Y_i)(m_i^H)^1
                    -\operatorname{Cov}_H(Y_a,X_i)(m_i^H)^2\right].
$$
绝对值至多 $2K^\circ_H(a,i)|m_i^H|$。第三式给定 $H$ 后等于 $2\det M_{ij}^H$。由于 $M_{ij}^H$ 与 $\operatorname{Cov}_H(s_i,s_j)$ 只差秩至多一的矩阵，较小奇异值至多为 $K^\circ_H(i,j)$。较大奇异值至多为 $\|M_{ij}^H\|_{\rm HS}$。两式各用 Cauchy 和 (2)，得到 (3)。

## 任意有号层间相位的一个后果

在 $\lambda=0$ 时对两层设置相反的端角速度，在层间加边后允许各竖边有不同相位速度。取两组端权 $u,v$，速度 $0,1$，位置速度 $b_i\in\mathbb R$。由[切段能量 (4)](segment.md#能量及直接贯穿)及 (3)，
$$
 \begin{split}
     T-K^-_\lambda(u,v)
        \le{}&2\sum_i\lambda_i\sigma_i
             [b_i^2L(u,i)+(1-b_i)^2L(v,i)]\\
        &+4\sum_{i<j}\lambda_i\lambda_j\sigma_{ij}
                                L(i,j)(b_i-b_j)^2,\qquad T=K_h(u,v).
 \end{split}                                                        \tag{4}
$$
左侧可以从下估为
$$
              \int \left(1-d_\lambda(p)\frac{B_{p,1}}B\right)
                                                      d\mu_{uv,h}(p).
$$
(4) 允许 $\lambda$ 任意大。它仍需控制一条连接两个位置标签的实色路的损失；只用 $L\le K_h$ 一般不足以求和。
