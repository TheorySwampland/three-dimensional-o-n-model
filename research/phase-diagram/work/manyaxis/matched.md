# 将同点迁移率改为半径四次后，只须一份非线性能量估计

**研究推导，待复核。** 用[有界对角补全](self.md#异点核的有界对角补全)、[非线性像稠密](nonlinear.md)及[四点差](rectangle.md)。仍在有限铁磁图隐去两根轴。$t_i=r_i^2=1-|z_i|^2$，$K$ 是给出可见表后的隐轴二点。图的最大度和入射边总强度有固定上界。取足够大的固定 $C_0$，使
$$
          U_{ij}=\frac{K_{ij}}{t_i t_j}\quad(i\ne j),\qquad
          U_{ii}=C_0,\qquad U\succeq I .
$$
在边界按延拓值。以下 $0<\tau\le1$，记
$$
   K^\tau=\operatorname{diag}(t) U\operatorname{diag}(t)
                                  +\tau\operatorname{diag}(t),
          \qquad d_i=C_0 t_i^2+(\tau-1/2)t_i .
$$
所以 $K^\tau=K+\operatorname{diag}(d)$。尤其仅同点部分改变。

## 一份散度

按[自适应选权](adaptive.md#用梯度长度作权)令
$p_i=\nabla_i\psi$，$a_i=(\epsilon^2+|p_i|^2)^{1/2}$，$w_i=p_i/a_i$。对 $\mu$ 即真实可见边缘写
$$
    R^\tau_\epsilon=R_\epsilon-\operatorname{div}_{\mu}
                                                 ((d_i p_i)_i).
$$
这里 $\operatorname{div}_{\mu}$ 为相对于可见密度的散度。$d_i$ 在球边界为零，故
$$
       \mu[F R^\tau_\epsilon]
                =\mu\sum_i (K^\tau a)_i w_i\cdot\nabla_i F .
                                                                    \tag{1}
$$
每个固定 $\epsilon,\tau>0$，其在可见光滑测试上的像仍稠密于 $L^2_0(\mu)$。确实将[球面提升](nonlinear.md#升到球面再作线性椭圆正则化)中矩阵 $G$ 的对角换为 $C_0t_i+\tau$。完整阵是 $\operatorname{diag}(r) U\operatorname{diag}(r)+\tau I$，一致正定且逐项非负。在所引证明中同点通量现在是光滑有界的正系数乘 $q_i$，显式导数仍满足该文 (4)。光滑化半径时不改对角，取参数小到只损失 $\tau/2$ 的本征值下界。其余椭圆正则化、转动交换和回到原通量完全相同。

## 对所有测试的等价形式

对固定 $\tau$、任意 $b>0$，以下两项等价。

1. 对所有可见光滑 $F$，令 $v_i=|\nabla_i F|$，则
   $$
               \operatorname{Var}F\le b\,\mu[v^{\mathsf T}K^\tau v].
                                                                    \tag{2}
   $$
2. 对任意固定光滑 $F$，存在 $\epsilon\downarrow0$ 和可见光滑 $\psi_\epsilon$，使 $R^\tau_\epsilon\to F-\mu F$ 于均方且
   $$
           \limsup_{\epsilon\downarrow0}\mu[a^{\mathsf T}K^\tau a]
                                              \le b\operatorname{Var}F .
                                                                    \tag{3}
   $$

由 (3) 到 (2) 只用 (1)、$|w_i|\le1$ 和 $K^\tau$ 的非负性及半正定性，故也适用于单个目标 $F$。反向任取使散度逼近的序列。设 $E_\epsilon=\mu[a^{\mathsf T}K^\tau a]$，则
$$
    E_\epsilon\le
       \mu[\psi_\epsilon R^\tau_\epsilon]+C_{\rm graph}\epsilon\sqrt{E_\epsilon}
       \le\sqrt{b E_\epsilon}\|R^\tau_\epsilon\|_2
                                  + C_{\rm graph}\epsilon\sqrt{E_\epsilon}.
$$
首式因 $a_i-|p_i|^2/a_i\le\epsilon$，次式对 $\psi_\epsilon$ 用 (2)。取极限即得 (3)。

## 对数读数只需一项

对 $F_\tau=f((\frac12\log(t_i+\tau))_i)$，取 $b_i=|\partial_i f|$ 在该表上的值。有
$$
     |\nabla_i F_\tau|\le b_i/(t_i+\tau),\qquad
          v^{\mathsf T}K^\tau v\le b^{\mathsf T}U b .
$$
此处 $b$ 表向量。若 (3) 对每个 $F_\tau$ 具有共同的常数 $b_*$，则令 $\tau\downarrow0$ 得
$$
    \operatorname{Var} f(\ell)
      \le b_*\,\mu\!\left[\sum_{ij}U_{ij}
                              |\partial_i f(\ell)||\partial_j f(\ell)|\right].
                                                                    \tag{4}
$$
先对有界光滑 $f$ 且梯度有界使用，再按光滑逼近传给有界 Lipschitz 测试。若只在某一份 Lipschitz 测试上检验 (3)，可直接将 $F_\tau$ 代入 (1)，再用有限维表密度在内点绝对连续，梯度经平移 $t\mapsto t+\tau$ 在各内紧集按一次均值收敛，最后截去边界，得到同一结论。因而在[隔离信号](self.md#对真实三维问题的充分条件)上，只须一份 (3) 的 $n^{o(1)}$ 估计，不再单独要求原解的无权梯度界。

## 改动只在一个线性算子

记 $P\psi=-\operatorname{div}_\mu((d_i\nabla_i\psi)_i)$，并记 $m=K a$，$M$ 为[四点差式](rectangle.md)中的四腿。设 $A_{ij}=w_j^{\mathsf T}(\partial_i p_j) w_i$，$H_{ij}=A_{ij}/(a_i a_j)$，$L=\operatorname{diag}(C\mathbf1)-C$，$C=\operatorname{diag}(a)K\operatorname{diag}(a)$。将原来的[自适应下界 (3)](adaptive.md#用梯度长度作权)与[矩阵平方界](rectangle.md#恒等式)合用即有
$$
 \begin{aligned}
      \mu[(R^\tau_\epsilon)^2]\ \ge\ &
         \mu\sum_i m_i a_i |w_i|^2
           +\tfrac12\mu\sum_{ij} J_{ij} M_{ij}|w_i-w_j|^2\\
        &+\mu\big[W^\times(A,A)-\|L^{1/2}HL^{1/2}\|_{\rm HS}^2\big]\\
        &+2\mu[R_\epsilon P\psi]+\mu[(P\psi)^2].
 \end{aligned}
$$
新加入的 $P$ 不含解的梯度长度或四腿系数。不能单独丢掉最后一行，因 $d_i$ 可为负。本页未证明 (3) 中所需的图列一致上界。
