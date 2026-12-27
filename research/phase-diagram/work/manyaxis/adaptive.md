# 隐轴投影中逐点自适应的平方恒等式

**研究推导，待复核。** 用[单符号投影的两次分部](../../../ising-to-o-n/work/uniform-phase-diagram/center/sign.md#二分部积分)和[单列中的四阶式](column.md#只读一根轴)。以下只写纯零场铁磁单位球，隐轴数 $d\ge2$，可见轴数任意正整数。每点可见投影为 $z_i$。给出全部 $z$ 后，取两根不同的隐轴 $T,Y$，记

$$
 K_{ij}=E_z T_i T_j,\qquad W_{ij|kl}=E_z T_i T_j Y_k Y_l,\qquad
 Q_{ij|kl}=W_{ij|kl}-K_{ij}K_{kl}.
$$

$K,W$ 逐项非负。设 $a_i(z)>0$ 和向量 $w_i(z)$ 都光滑，允许读取整个可见表。记

$$
\begin{aligned}
 D_i&=w_i\cdot\nabla_i,\quad b_i=z_i\cdot w_i,\qquad
        g_i(w)=\operatorname{div}_i w_i+\sum_k J_{ik}(w_i-w_k)\cdot z_k,\\
 H&=\sum_i a_i b_i,\quad B_{ij}=g_i(w)a_j+D_i a_j,\quad
                  R=H-\sum_{ij}K_{ij} B_{ij},\\
 m_i&=\sum_j K_{ij}a_j,\qquad M_{ik}=\sum_{jl}W_{ij|kl}a_j a_l .
\end{aligned}
$$

$\nabla_i$ 只对 $z_i$ 求导，$\partial_i w_k$ 以输出为行、输入为列。张量的二次式按四个下标全求和，$Q(B,B)$ 自动只用对称部。

## 变权的平方式

对任意光滑实函数 $F$，
$$
              E[FR]=E\sum_i m_i D_i F .
$$
而且
$$
\begin{aligned}
 E R^2=E\bigg[&
 \sum_i m_i a_i |w_i|^2+
                 \tfrac12\sum_{ik}J_{ik}M_{ik}|w_i-w_k|^2\\
 &+\sum_{ik}M_{ik}\operatorname{tr}(\partial_i w_k\,\partial_k w_i)
             +2\sum_{ijkl}W_{ij|kl} a_l\,\nabla_k a_j\cdot D_i w_k\\
 &+\sum_{ijkl}W_{ij|kl}D_i a_l\,D_k a_j-Q(B,B)\bigg].
                                                               \tag{1}
\end{aligned}
$$

为证此式，令 $v$ 为任一可见向量表。用逐点转动 $\dot z_i=T_i v_i,\ \dot T_i=-z_i\cdot v_i$，作用在 $T_j A$ 及 $T_j Y_k Y_l A$ 上。前式给一次分部，后式给
$$
 E\sum_i W_{ij|kl}[A g_i(v)+v_i\cdot\nabla_i A]
                                      =E[K_{kl}(z_j\cdot v_j)A].
                                                               \tag{2}
$$
一次分部中取 $A=a_j F$，求和即得所称 $E[FR]$。在 (2) 取 $A=a_j B_{kl}$，则
$$
 E R^2
   =E\left[\sum_i m_i D_i H
              -\sum_{ijkl}W_{ij|kl}a_j D_i B_{kl}-Q(B,B)\right].
$$

记 $v^{(i)}_k=D_i w_k$。直接微分给
$$
\begin{aligned}
 D_i g_k(w)&=g_k(v^{(i)})
              -\operatorname{tr}(\partial_i w_k\,\partial_k w_i)
                           +J_{ki}(w_k-w_i)\cdot w_i,\\
 D_iB_{kl}&=a_l D_i g_k(w)+g_k(w)D_i a_l+D_kD_i a_l\\
           &\hspace{2em}+\nabla_k a_l\cdot D_i w_k-\nabla_i a_l\cdot D_k w_i.
\end{aligned}
$$
在含 $g_k(v^{(i)})$ 项用 (2) 及 $A=a_j a_l$。在 $g_k(w)D_i a_l+D_kD_i a_l$ 项用 (2) 及 $A=a_j D_i a_l$。两次分部中不含 $\nabla_k A$ 的右端，分别抵消 $D_i H$ 中微分 $w_l,a_l$ 的项。第一处余下 $\nabla_k (a_j a_l)\cdot D_i w_k$，同交换子的两项合并，在 $(i,j),(k,l)$ 互换后恰是 (1) 中的两倍项。第二处余下 $D_k a_j D_i a_l$。把边项对称化即得 (1)。本计算只在球面上分部，光滑测试到达投影边界时不需要密度正则化。

## 用梯度长度作权

给光滑 $\psi$，置
$$
 p_i=\nabla_i\psi,\qquad a_i=(\epsilon^2+|p_i|^2)^{1/2},\quad
             w_i=p_i/a_i,\qquad \epsilon>0.
$$
此时 $R$ 是泛函 $\tfrac12E[a^{\mathsf T}Ka]$ 的一阶变分。令
$$
 H_{ki}=\partial_i p_k,\qquad C_i=I-w_i w_i^{\mathsf T},\qquad
            A_{ij}=D_i a_j=w_j^{\mathsf T} H_{ji}w_i=A_{ji}.
$$
记 $W^\times(A,A)=\sum W_{ij|kl} A_{il} A_{kj}=E_z(T^{\mathsf T}A Y)^2$。则 (1) 第二行两项分开均非负，因此

$$
 \boxed{\quad
 E R^2\ge E\left[
     \sum_i m_i a_i|w_i|^2+
     \tfrac12\sum_{ik} J_{ik}M_{ik}|w_i-w_k|^2
       + W^\times(A,A)-Q(A+g a^{\mathsf T},A+g a^{\mathsf T})\right].
       \quad}                                                     \tag{3}
$$

确实 $\partial_i w_k=C_k H_{ki}/a_k$，故迹是
$\|C_k^{1/2}H_{ki}C_i^{1/2}\|_{\rm HS}^2/(a_k a_i)$。又
$$
    \nabla_k a_j\cdot D_i w_k
         =(C_k^{1/2}H_{kj}w_j)\cdot(C_k^{1/2}H_{ki}w_i)/a_k .
$$
固定 $k,l$ 时，$W_{ij|kl}$ 作为 $i,j$ 的矩阵半正定。给定所有隐坐标除 $Y$ 轴的符号外，其余符号是零场铁磁 Ising，故 $Y_kY_l$ 的条件均值非负。按此非负权平均 $T_i T_j$ 的外积即得。这一步要求两根不同的隐轴。另由[四腿系数 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/center/sign.md#一四腿系数)，$Q(g a^{\mathsf T},g a^{\mathsf T})\le0$，因为 $a$ 非负。交叉项尚无此结论。

## 所需的实际测试

设存在 $\epsilon\downarrow0$ 和光滑 $\psi_\epsilon$，使上述 $R$ 在 $L^2$ 中趋向 $F-EF$，并使
$$
 \limsup_{\epsilon\downarrow0}
 E[Q(A+g a^{\mathsf T},A+g a^{\mathsf T})-W^\times(A,A)]
                              \le b\,\operatorname{Var}F .
                                                               \tag{4}
$$
这里 $b\ge0$。则有自适应的估计
$$
 \boxed{\qquad
       \operatorname{Var} F
            \le (1+b)\,E\sum_{ij} K_{ij}|\nabla_i F|\,|\nabla_j F| .
             \qquad}                                            \tag{5}
$$
事实上一次分部、$|w_i|\le1$ 及 $K$ 半正定逐项非负给
$$
 (E[FR])^2\le E[a^{\mathsf T}Ka]\,
                  E\sum_{ij}K_{ij}|\nabla_i F|\,|\nabla_j F|.
$$
而 $a_i(1-|w_i|^2)\le\epsilon$，所以 (3) 左侧首项的费用与 $E[a^{\mathsf T}Ka]$ 至多差 $C_V\epsilon\sqrt{E[a^{\mathsf T}Ka]}$，由 $K$ 的 Cauchy 不等式即可。在固定有限图上令 $\epsilon\downarrow0$ 得 (5)。

(5) 与固定权的投影估计不同，右端允许不同样本上梯度集的位置完全不同。证明 (5) 的另一项充分条件是对所有 $\psi_\epsilon$ 把 (4) 左侧的差控制到 $b E R^2$，同时证明所需的非线性像逼近。两项在这里都没有假定已经成立。逐点对任意矩阵 $A$ 放宽且令 $g=0$ 时，(3) 最后一项仍有[逐层反例](hierarchy.md)。所以变权本身只给出正的几何项和实际测试的归约。
