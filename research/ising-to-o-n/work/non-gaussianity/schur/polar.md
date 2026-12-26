# 高斯割的极坐标与同一条首穿边上的旋转导数

**研究推导，待复核。** 对[首段的产生算子](../onset/create.md)所用的全色高斯割，只将其中一张平面的角改成整数指标。半径与其余实坐标连续披露。旋转时出现的两份普通导数都由相邻割的预测增量支付。若把旋转位置限制在另一侧首穿的同一条格边，这两份普通导数合计至多为一次过割质量的平方根乘 $O(R^{-1/2})$。仍有离散移位项。

## 极坐标的正转移

在有限镜像图沿用[首次穿割](../onset/landing.md#精确首达式)的记号，$c_e=\sqrt{J_e}$，$a_e=e^{-t}c_e$，$b_e=e^t c_e$，$0\le t\le1$。边强有固定上界。写高斯记录
$$
        y_e=(r_e\cos\phi_e,r_e\sin\phi_e,v_e),
           \qquad x_e=v_e^1,\qquad r_e>0 .
$$
真实自旋仍记 $s=(\operatorname{Re}z,\operatorname{Im}z,V)$，$X=V^1$。半图的每条出边 $e$ 给因子
$$
           \exp\left(l_e y_e\cdot s_{i(e)}-
                                     l_e^2 |s_{i(e)}|^2/2\right),
                 \qquad l=a,b,c .
$$
这里 $r_e$ 没有上界，且不是[真面上的旋转](rotation.md)中的球面坐标。将各半图函数按 $\phi$ 展开，右侧先作镜像。无插入的系数写 $\psi_{l,k}$，除以全图配分平方根，$k$ 是每条出边一枚整数。参考测度 $d\lambda$ 是标准高斯的 $(r,v)$ 投影乘计数测度。给定全部其余实坐标及内部平面半径，展开平面角的正权即可见 $\psi_{l,k}\ge0$。只要半图连通，零总荷表上系数严格正。带可见实窗 $X_g$ 或平面窗 $z_g$ 的系数记为 $\psi_{l,X_g;k},\psi_{l,z_g;k}$，后者支在总荷一并对 $g\ge0$ 非负。

$\psi_a\psi_b d\lambda$ 是记录概率。记 $Q_t$ 为相关系数 $e^{-t}$ 的 Mehler 算子。在每个 $k$ 的 Fourier 空间，它对 $r,v$ 保正，因为极角核的 Fourier 系数是正的修正 Bessel 函数。按[同一组 Mehler 演化](../onset/create.md#同一组-mehler-演化)，有
$$
        Q_t\psi_b=\psi_c,\qquad Q_t\psi_c=\psi_a ,
$$
同样作用于有源系数。总荷零处写 $m_{l,k}=\psi_{l,X_g;k}/\psi_{l,k}$。有
$$
 \boxed{\quad
   \mathbb E_t m_b^2-\mathbb E_0 m_c^2
        =2\int_0^t\mathbb E_s \sum_e
               (|\partial_{x_e}m_b|^2+
                 |\partial_{r_e}m_b|^2+
                    |\nabla_{v_e\setminus x_e}m_b|^2)\,ds .
      \quad}                                                        \tag{1}
$$
在积分中 $b=e^s c$。事实上 $Q_t$ 的生成元在每条边用
$$
     \Delta_{v_e}-v_e\cdot\nabla_{v_e}
         +\partial_{r_e}^2+(r_e^{-1}-r_e)\partial_{r_e}
                                                   -k_e^2/r_e^2 .
$$
对 $\int\psi_a\psi_{b,X_g}^2/\psi_b$ 微分并用自伴，末项完全消去。可先逐个 $k$ 算积分的端点差。$r_e\downarrow0$ 时 Fourier 系数有 $r_e^{|k_e|}$ 的因子，其余对 $r_e^2$ 光滑；无源系数的余项在有限端点严格正，由正角级数保留最低项可见。无穷远处按高斯尾截断，固定表时分子及所需导数仅有多项式和实指数增长，分母去掉零端因子后可用同一角级数给实指数下界。再按 $k$ 求和，预测有界且右侧非负。

在[首穿的三维柱极限](../onset/landing.md)下，对距割 $c_* R$ 以外的固定定标磁窗 $g$，有
$$
           \int_0^1\mathbb E_t\sum_e
                    (|\partial_{x_e}m_b|^2+|\partial_{r_e}m_b|^2)\,dt
                                                            \le C/R .
                                                                    \tag{2}
$$
只用 $3/2<\rho<2$ 宽二荷纪录，不用 W。理由与[真面位移的支付](hop.md#相邻两面支付全程)相同。对可见读数，真实整层上的 $(V,k)$ 到这份割记录为正转移，每条出边用上面的实高斯核以及角 Fourier 系数 $I_{|k_e|}(b_e r_e |z_{i(e)}|)$，所有方向按面荷配平。故 $m_b$ 的平方均值至多为靠近 $g$ 的下一道中心割预测平方均值。两个中心割的 Parseval 公式给相应的真实镜像二点，它们之差至多 $C/R$。用 (1) 即得。

## 旋转与标记

右侧半图用 $b$。$W_{ed;q}$ 是固定高斯记录时下列函数的第 $q$ 个系数
$$
            \tfrac12 b_e b_d \Psi_b K^\circ_{i(e),i(d)} .
$$
$\Psi_b$ 是未作 Fourier 展开的半图函数，含同一归一。$K^\circ$ 是不接边界场的半图内部普通桥，按 $z,\bar z$ 的两端单位。这里用实际自旋上的场 $b_e y_e$，二次常数 $-b_e^2/2$ 只留在 $\Psi_b$，在 $K^\circ$ 的余图上不重新改变这一常数。这是对半图内部自旋求场响应时的约定，与下文首段的 $L_l$ 有区别。$W_{ed;q}$ 非负，由[直接游程的角配对](rotation.md#给定可见自旋的证明)得到。

对总荷一的 $k$，记 $q_e=k-\delta_e$。置
$$
             G_{e,q}= r_e \partial_{x_e} m_{b,q}
                           -x_e\partial_{r_e} m_{b,q}.
$$
则
$$
 \boxed{\quad
     \psi_{b,z_g;k}
      =\sum_e \psi_{b,q_e}G_{e,q_e}
          +\sum_{e,d} r_e x_d W_{ed;q_e}(m_{b,q_e}-m_{b,q_d}).
      \quad}                                                        \tag{3}
$$
确实旋转导数在这条高斯记录上是
$$
  e^{\mathrm i\phi_e}\left(r_e\partial_{x_e}
                    -x_e\partial_{r_e}+\mathrm i x_e r_e^{-1}\partial_{\phi_e}\right).
$$
将全部记录共同转动，方向等变性给 $\Psi_{b,z_g}$。单独一处作用在 $\Psi_b$ 上，由普通桥先接到一枚场腿，效果是
$\sum_d(r_e e^{\mathrm i\phi_e}x_d-x_e r_d e^{\mathrm i\phi_d})W_{ed}$。
在 $\psi_{b,q_e}m_{b,q_e}$ 上用乘法公式，交换 $e,d$ 即得 (3)。

在左侧用非负定标窗 $f$，取任意首穿测试 $|\chi|\le1$，记
$$
        F_{l,e;k}^\chi
                =\big(\Psi_l L_l^\chi(f,i(e))\big)_k ,
                  \qquad F_{l,e}=F_{l,e}^1.
$$
如[真正的首段](../onset/landing.md#精确首达式)，这里在剩余半径上**同时改动高斯因子的二次项**。因此 $Q_t F_{c,e}^\chi=F_{a,e}^\chi$。给定首段后剩余半径上的角系数仍非负，所以 $|F_{l,e;k}^\chi|\le F_{l,e;k}$。按[首段产生](../onset/create.md#产生一根割边腿)，标记的左侧 $z_f$ 腿在第 $e$ 条割边结束其首段时，总荷一的系数为
$$
      Y_{a,e;k}^\chi=
          \frac{a_e}2\big(r_e-\partial_{r_e}+(q_e)_e/r_e\big)
                                                F_{a,e;q_e}^\chi .
                                                                    \tag{4}
$$
最后一项 $(q_e)_e$ 是整数表 $q_e$ 在边 $e$ 的数。这里保留了高斯产生算子的导数，不能把 (4) 简化为真面上的 $r_e F_{a,e;q_e}^\chi$。对无测试的各项求和为 $\psi_{a,z_f;k}$。

## 同一条边

将 (3) 与 (4) 在记录上配对，左边对 $e$ 取和后即读到带 $\chi$ 的首穿。只取右边普通导数的位置恰为这条首穿边的部分。它满足
$$
 \boxed{\quad
  \int_0^1\sum_e\int\sum_{\sum k=1}
             |Y_{a,e;k}^\chi|\,\psi_{b,q_e}|G_{e,q_e}|
                                \,d\lambda_0\,dt
                              \le C\sqrt{S(f)/R}.
       \quad}                                                       \tag{5}
$$
$\lambda_0$ 仅含 $r,v$ 的高斯投影，$S(f)$ 为[只过割一次的原图质量](../onset/landing.md#精确首达式)。$f,g$ 取上述分离定标窗，故 $S(f)$ 一致有界。实际上 (5) 在有绝对值的积分中成立，允许逐条边、逐份记录选择有界测试。若要将其解释为原桥上的真实前缀测试，不能给 $\chi$ 预读对侧记录的权利。

为证 (5)，写 $n=|q(e)|$ 及
$$
      w_e=1+|y_e|^4+n^2+n^2(1+|v_e|^2)/r_e^2 .
$$
在 $q=k-\delta_e$ 上，
$$
        (r_e^2+x_e^2)|Y_{a,e;k}^\chi|^2
                   \le C J_e\,w_e F_{a,e;q}^2.                     \tag{6}
$$
确实固定首段及余半径以后，再固定全部自旋的可见块，角系数只在此处含一份 $I_n(a_e r_e |\widetilde z_{i(e)}|)$，$|\widetilde z_{i(e)}|\le1$，其余角权非负。由 $I_n'(x)=I_{n+1}(x)+(n/x)I_n(x)$ 及 $I_{n+1}(x)\le I_n(x)$，径向导数绝对值至多是 $a_e+n/r_e$ 乘未筛选系数。代入 (4) 即得 (6)。

以下给出加权的单侧平方估计
$$
     \sum_e J_e\int w_e F_{a,e}^2\frac{\psi_b}{\psi_a}\,d\lambda
                                  \le C S(f).                       \tag{7}
$$
由此及 (6)，用 $|G_{e,q}|\le(r_e^2+x_e^2)^{1/2}
                (|\partial_{x_e}m_{b,q}|^2+|\partial_{r_e}m_{b,q}|^2)^{1/2}$，
对 (5) 左边作一次 Cauchy，再用 (2) 即证。

### 极坐标权在 Mehler 算子下的变化

按每个 $q$ 的正转移作 Cauchy，给
$$
       F_{a,e}^2/\psi_a\le Q_t(F_{c,e}^2/\psi_c).
$$
由自伴性，只须估计 $Q_t(w_e\psi_b)$。对任何 $0\le t\le1$，
$$
                          Q_t(w_e\psi_b)\le C w_e\psi_c.             \tag{8}
$$
具体地，先给定全部实际自旋的可见分量，$e$ 处系数含有
$e^{b_e v_e\cdot V_{i(e)}} I_n(b_e r_e |z_{i(e)}|)$，其余与 $y_e$ 无关且非负。令 $\rho=e^{-t}$，$\tau=1-\rho^2$，$t>0$。$Q_t$ 作用后，在这份权下的 $v_e'$ 为均值 $\rho v_e+\tau b_e V_{i(e)}$、协方差 $\tau I$ 的高斯，与 $r_e'$ 独立。置 $r=r_e$，后者的密度正比于
$$
        u e^{-u^2/(2\tau)} I_n(Au) I_n(Du),\qquad
            A=\rho r/\tau,\quad D=b_e |z_{i(e)}|,\quad u>0.
$$
在此密度下
$$
      \mathbb E u^4\le C(1+r^4+n^2),\qquad
           \mathbb E u^{-2}\le 1/(\rho^2 r^2)\quad(n\ge1).
$$
第一式可对 $u$ 分部积分。对 $p=0,2$，上面使用的 Bessel 导数界给
$$
      \mathbb E u^{p+2}\le
       (p+2+2n)\tau\mathbb E u^p+\tau(A+D)\mathbb E u^{p+1}.
$$
取 $p=0$ 再取 $p=2$，用平方不等式吸收即得。为证第二式，把 $I_n(Du)$ 换成 $u^n$ 只会放大负二次矩，因为被去掉的商递增。展开 $I_n(Au)$，可知 $u^2/(2\tau)$ 按先取均值 $\rho^2 r^2/(2\tau)$ 的 Poisson 变量 $L$、再取形状参数 $n+1+L$ 及率一的 Gamma 变量混合。故
$$
       \mathbb E u^{-2}\le\frac{1}{2\tau}\mathbb E\frac1{n+L}
             \le \frac{1}{2\tau}\mathbb E\frac1{1+L}
             \le\frac1{\rho^2 r^2}.
$$
$D=0$ 且 $n>0$ 的项在原积分中为零。将这些估计用于 $w_e$，即得 (8)。

### 回到中心割

用 $\mathcal F_e(y)=\Psi_c(y)L_c(f,i(e))$ 表全部实坐标上的未筛选分子。由 Parseval，(8) 以后要估计的是
$$
 \begin{aligned}
 \int w_e F_{c,e}^2\,d\lambda
   &=\int\left[(1+|y_e|^4)\mathcal F_e^2+
        \left(1+\frac{1+|v_e|^2}{r_e^2}\right)
                     |\partial_{\phi_e}\mathcal F_e|^2\right]d\gamma\\
   &\le C\int\mathcal F_e^2\,d\gamma .
 \end{aligned}
$$
$\gamma$ 表全部实坐标的标准高斯。确实 $\mathcal F_e$ 是正的线性指数混合，$y_e$ 这一组的每份线性系数范数至多 $c_e$，故
$|\partial_{\phi_e}\mathcal F_e|\le c_e r_e\mathcal F_e$。它的平方乘 $d\gamma$ 在这组坐标上是均值有界的高斯混合，四次矩可按总质量计费。最后
$$
             \tfrac12\sum_e J_e\int\mathcal F_e^2\,d\gamma=S(f)
$$
由[正好一次过割的配对](../onset/landing.md#精确首达式)得到。这证明 (7)。

所以筛选首穿时，若要在 (3) 中取得固定的磁配对正底，不能只用同一位置的 $r,v$ 导数。(5) 未上控在其它位置取普通导数的和，也没有舍去离散的荷表移位差。
