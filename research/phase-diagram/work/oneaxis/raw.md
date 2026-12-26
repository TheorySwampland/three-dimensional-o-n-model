# 加大点场的对角方差后，切向导数代价有一致上界

**研究推导，待复核。** 采用[内部位移](../centerstep/stiffness.md)的两张真实长短柱。把未归一化的点场直接作平方输运，而非将边读数配对后才求和。点场协方差可加任意正的对角补偿。下面界定大参数时导数中的切向部分，并把剩余部分的一个估计归到两场夹钝角的概率权。

## 真实点场

在共同段有 $n$ 个格点，端层大小 $S$。以 $\mathcal A$ 表共同段的邻接矩阵。固定 $\beta,N$，取 $a\ge 12\beta+1$，置
$$
                         K_a=a I+\beta\mathcal A
$$
并在每个自旋分量上相同地作用。两图的读数分别按各自的全图自旋取样，再在共同段上取
$$
               H=K_a X+\xi,\qquad \xi\sim\mathcal N(0,K_a)
$$
且高斯独立于自旋。重记第二图的点场为 $K$，$K$ 不指矩阵 $K_a$。在下文两份场作平方欧氏代价的最优配对，$K=T(H)$，$U=DT$，$d=H-K$。记
$$
     \mathcal W=a^{-2}\mathbb E|d|^2,\qquad
     \mathcal D=\mathbb E\operatorname{Tr}(U+U^{-1}-2I).
$$
取 $a\ge C_0\log(2n)$，常数可依赖 $\beta,N$。所有下述常数都不依赖 $a,n$。

设两场的势为 $V_0,V_1$，即密度为 $e^{-V_b}$。给定读数后，高斯密度中的 $-X^{\mathsf T}K_a X/2$ 抵消共同段全部实际作用，只多一个常数。故
$$
           \nabla V_b(H)=K_a^{-1}H-m_b(H)
$$
且内部点 $i$ 有 $(m_b(H))_i=\mathfrak m(H_i)$，这里 $\mathfrak m=\nabla\log\Phi_N$ 是单球面在实场下的均值。端层在给定延长部分的自旋后，单点实场只多一个模长至多 $6\beta$ 的向量。因此在 $|H_i|\ge a/2$ 的端点有
$$
            |(m_b(H))_i-\mathfrak m(H_i)|\le C/a.                   \tag{1}
$$
事实上 $\mathfrak m(r u)=M(r)u$ 对单位向量 $u$ 成立，且在 $r\ge1$ 时有
$0\le1-M(r)\le C/r$ 及 $0\le M'(r)\le C/r^2$，由[单点估计](../centerstep/complex.md#单点曲率)中 $1-u\cdot X_i$ 的矩即得。这里用的是两种真实长短端，未对任意端权断言 (1)。

两份点场为正光滑全空间密度，[微转动的正则性](micro.md#固定反对称矩阵)同样适用。分部时先作紧支截断。固定有限图时，$U,U^{-1}$ 的迹分别在两边可积，因对单个坐标作单向分部，导数非负，而场有二阶矩，得其积分有限。对线性增长且一阶导数增长受控的测试可用下述有界截断或直接按正部、负部积分。

## 切向部分

取光滑 $0\le\eta\le1$，在 $[0,1/4]$ 为一，在 $[1/2,\infty)$ 为零。置
$$
     P(h)=I-(1-\eta(|h|/a))\widehat h\widehat h^{\mathsf T},
                \quad Q(h)=P(h)^2,\qquad\widehat h=h/|h|.
$$
在零处取 $P=I$。令 $P_H,Q_H$ 为逐点的分块对角矩阵，$P_K,Q_K$ 同理。以
$L_U=U^{1/2}-U^{-1/2}$ 及 $E_\pm$ 表示 $U$ 在 $[1,\infty)$ 与 $(0,1)$ 上的谱投影。则
$$
  \boxed{\quad
      \mathbb E\big(\|P_H L_U E_+\|_{\rm HS}^2
                        +\|P_K L_U E_-\|_{\rm HS}^2\big)
                                  \le C(\mathcal W+S).
          \quad}                                                    \tag{2}
$$
在正常模长处，$P_H$ 恰好取第一张场的切向分量，$P_K$ 取第二张场的切向分量。大伸长及大压缩所用的两份场不同。

记 $\operatorname{div}Q_H$ 按矩阵的行作散度。用 $H,K$ 各自分部一次，
$$
 \begin{split}
   \mathbb E\operatorname{Tr}\big[Q_H(U-I)+Q_K(U^{-1}-I)\big]
    =\mathbb E\, d\cdot\big[&
       Q_K\nabla V_1(K)-Q_H\nabla V_0(H)\\
          &+\operatorname{div}Q_H-\operatorname{div}Q_K\big].
 \end{split}                                                       \tag{3}
$$
右侧至多为 $C(\mathcal W+S)$。为见此，$\operatorname{div}Q$ 是 $C/a^2$ Lipschitz，$Q$ 是 $C/a$ Lipschitz。写
$K_a^{-1}=a^{-1}I+R_a$，由几何级数有 $\|R_a\|_{\rm op},\|R_a\|_{\infty\to\infty}\le C/a^2$。两张场所有点的模长都在 $[a/2,2a]$ 时，$Q_H$ 消掉 $H/a-\mathfrak m(H)$，$Q_K$ 同理。对余下项用
$$
       |Q_H R_aH-Q_K R_aK|\le C|d|/a^2
$$
及 (1)，配合 Cauchy 即得。该事件外的误差为至多一，增大 $C_0$ 即可。确实各点场与 $a X_i$ 的差是有界向量加方差 $a$ 的高斯，每个坏点概率至多 $C e^{-ca}$，而 $H,K,d$ 的任意固定阶矩只按 $n,a$ 的固定幂增长。这里取坏事件估计的都是 (3) **右侧**，没有在坏事件上直接舍弃输运导数。

另一方面左侧逐样本为
$$
    \|P_H U^{1/2}-P_K U^{-1/2}\|_{\rm HS}^2
                                   -\|P_H-P_K\|_{\rm HS}^2 .
$$
末项的期望至多 $C\mathcal W$。在第一范数内右乘 $E_+$，将 $P_K$ 换成 $P_H$ 的误差只需 $\|P_H-P_K\|_{\rm HS}$，因为 $U^{-1/2}E_+$ 为收缩。在 $E_-$ 上相反操作即证 (2)。

## 钝角以外的径向导数

置 $\ell=\log(2na)$。在第 $i$ 点省略下标，写 $H_i=r u,\ K_i=s v$，$u,v$ 为单位方向，$c=u\cdot v$。记
$$
                 \mathcal O=\mathbb E\sum_i (-u_i\cdot v_i)_+ .
$$
则
$$
 \boxed{\quad
       \mathcal D
           \le C\big[(a\ell)^{1/3}+a^{1/4}\ell^{3/4}\big]
                         (\mathcal W+S)+C\sqrt{a\ell}\,\mathcal O .
        \quad}                                                       \tag{4}
$$
这里没有把球面上的钝角视作不存在。事实上当只知道 $u$ 和 $v$ 在 $u^\perp$ 上的投影时，$u\cdot v$ 可有两种符号。下面先用正支，再显式保留另一支。

由双向分部，
$$
       \mathcal D=\mathbb E\,d\cdot
                 [m_0(H)-m_1(K)-K_a^{-1}d] .
$$
取 $b=C_1\sqrt{a\ell}$，增大 $C_0$ 保证 $b\le a/4$。下文对场的普通矩估计可限在所有 $r,s$ 都离 $a$ 不超过 $b$ 的好集上，取 $C_1$ 充分大，其余至多付一。由 (1) 和 $R_a$ 界，右侧可用 $\mathfrak m$ 及 $I/a$ 置换，上界只增加 $C(\mathcal W+S)$。逐点有
$$
 \begin{split}
   d_i\cdot[\mathfrak m(H_i)-\mathfrak m(K_i)-d_i/a]
      &=(r-s)[M(r)-M(s)]-(r-s)^2/a\\
      &\quad +(1-c)[s M(r)+r M(s)-2rs/a]\\
      &\le C |d_i|^2/a^2+(1-c)(2a-r-s).
 \end{split}                                                        \tag{5}
$$
用到 $M\le1$，$M'(r)\le C/a^2$，以及
$-2(r-a)(s-a)\le(r-s)^2/2$。直接由 (5) 及好集上
$1-c\le C|d_i|^2/a^2$ 只得 $C\sqrt{a\ell}\,\mathcal W+C S$ 的界。

对 $0<\epsilon\le1/2$ 令
$$
   f_\epsilon(q)=1-\sqrt{1-\min(q,1-\epsilon^2)},\qquad
   \phi_i=f_\epsilon\left(\frac{|(I-uu^{\mathsf T})K_i|^2}{a^2}\right).
$$
因为 $f_\epsilon$ 的 Lipschitz 常数至多 $1/(2\epsilon)$，且
$|1-|c|-f_\epsilon(1-c^2)|\le C\epsilon (1-c)$，在好集上有
$$
       |1-c-\phi_i|
           \le 2(-c)_++C\left(\epsilon+\frac b{a\epsilon}\right)(1-c).
                                                                    \tag{6}
$$
换 $H,K$ 的顺序同理。下面估计保留第一份径向涨落的一项，
$$
       \mathbb E\sum_i (a-r)\phi_i
                 \le C(\mathcal W+S)
                         +\frac{C}{\epsilon}
                                     \sqrt{\mathcal D(\mathcal W+S)} .
                                                                    \tag{7}
$$

为证 (7)，令 $\chi(r)$ 是在 $r\le a/2$ 为零，在 $r\ge3a/4$ 为一的光滑截断，值在零和一之间，导数至多 $C/a$。由 (1) 及 $R_a$ 界，在好集上
$$
           a-r=-a\chi(r) u\cdot(\nabla V_0(H))_i+O(1).
$$
又 $0\le\phi_i\le C|d_i|^2/a^2$，所以可在相应总期望中作此替换，只多付 $C(\mathcal W+1)$。对 $H$ 分部。$u\cdot\nabla_{H_i}\phi_i$ 在保持 $K_i$ 固定时为零，且 $\operatorname{div}_{H_i}(\chi u)$ 至多为 $C/a$。故只剩
$$
             -\mathbb E\sum_i \chi(r) u^{\mathsf T} U_{ii} b_i,
                   \qquad b_i=a\nabla_{K_i}\phi_i .
$$
测试在根号截点处可先作 Lipschitz 光滑逼近；亦可用复合函数的几乎处处链式法则，恰在截点的平坦部分取导数零。因 $\chi$ 避开 $r=0$，所需梯度均可由 $C_\epsilon(1+\operatorname{Tr}U)$ 支配。这里已经去掉好集限制。

令 $B=\bigoplus_i\chi(r)b_i u^{\mathsf T}$。有
$$
      P_H B=B,\qquad \operatorname{Tr}B=0,\qquad
      \|B\|_{\rm op}\le C/\epsilon,\qquad
      \mathbb E\|B\|_{\rm HS}^2\le C\mathcal W/\epsilon^2 .
$$
确实 $b_i$ 始终垂直于 $u$，且
$|b_i|\le C\min(1,|d_i|/a)/\epsilon$，因为截断以后投影过大时导数为零。将
$$
              U-I=L_U^2 E_+ +R,\qquad
              \|R\|_{\rm HS}^2\le\operatorname{Tr}L_U^2
$$
逐特征值分解。在大于一的一侧余项为 $1-\lambda^{-1}$，小于一的一侧为 $\lambda-1$。因此
$$
 \begin{split}
    \big|\mathbb E\operatorname{Tr}(U B)\big|
       &\le\mathbb E\big[
          \|B\|_{\rm op}\|P_H L_U E_+\|_{\rm HS}\|L_U\|_{\rm HS}
              +\|B\|_{\rm HS}\|L_U\|_{\rm HS}\big]\\
       &\le\frac{C}{\epsilon}\sqrt{\mathcal D(\mathcal W+S)}
 \end{split}
$$
由 (2) 即得，证毕 (7)。

最后对 $(a-s)$ 交换两图再作一次 (7)。合并 (5)、(6)，以 Young 吸收 $\mathcal D/2$，得到
$$
       \mathcal D\le C\left(\epsilon^{-2}+b\epsilon+
                       \frac{b^2}{a\epsilon}\right)(\mathcal W+S)
                        +C b\,\mathcal O .
$$
取 $\epsilon=\max\{(a\ell)^{-1/6},(\ell/a)^{1/4}\}$ 即证 (4)。在 $a/\ell$ 趋于无穷且 $\mathcal O=o(\mathcal W)$ 时，(4) 改进了单用径向集中所得的量级。尚未在真实配对下证明这个钝角估计。

## 沿点场参数积分

记 $\mathcal R(a)=\mathbb E|H-K|^2$，并以 $\mathcal W_{\rm sph}$ 表两份原自旋边缘在共同段上的最小 $\mathbb E|X-Y|^2$。这里用球面在欧氏空间中的弦距。对固定有限图，
$$
               \mathcal R'(a)=\mathcal D(a)+
                             2\mathbb E d^{\mathsf T}K_a^{-1}d .
                                                                    \tag{8}
$$
事实上，第一张图在 $a$ 增加时可用瞬时速度场
$$
                 v_0(H)=\tfrac12(m_0(H)+K_a^{-1}H)
$$
输运。取同一个 $X$ 和同一标准高斯 $G$，对 $K_a X+K_a^{1/2}G$ 求导得到 $X+\tfrac12 K_a^{-1}(H-K_a X)$，给定 $H$ 后正是上述速度。对第二张图同理。固定图时速度在参数紧区间上一致 Lipschitz 且至多线性增长，因为后验均值的一阶导数是有界信号的协方差。两族密度满足对应的连续性方程，由特征线可逆流传递。沿两份速度分别推当前最优计划给出距离平方的上导数，再反向推近处的最优计划给出下导数。固定参数下最优计划唯一，近处计划因二阶矩一致可积而弱收敛到它。因此导数为 $2\mathbb E d\cdot(v_0(H)-v_1(K))$，代入双向分部即得 (8)。

特别地，
$$
       \frac{\mathcal R(a)}{(a+6\beta)^2}\nearrow
                  \mathcal W_{\rm sph}\qquad(a\to\infty).
$$
单调性用 $K_a\preceq(a+6\beta)I$，极限用每张图的 $H/a$ 都在均方趋向原自旋。由 (5) 的粗界及 (8) 还得到
$$
 0\le\mathcal W_{\rm sph}-\frac{\mathcal R(a)}{(a+6\beta)^2}
       \le C\sqrt{\frac{\ell}a}\,\mathcal W_{\rm sph}+
                       C\frac{S}{a}.                               \tag{9}
$$
确实，右侧差等于从 $a$ 到无穷对归一商的导数积分，该导数至多为
$C(\mathcal D(t)+\mathcal W(t))/t^2$。再用 $\mathcal W(t)\le C\mathcal W_{\rm sph}$，
$\mathcal D(t)\le C\sqrt{t\log(2nt)}\,\mathcal W(t)+C S$ 即得。若用 (4) 代替粗界，(9) 右侧可改为
$$
 C\left(\frac{\ell^{1/3}}{a^{2/3}}+
                 \frac{\ell^{3/4}}{a^{3/4}}\right)
                   (\mathcal W_{\rm sph}+S)
        + C\int_a^\infty \frac{\sqrt{\log(2nt)}}{t^{3/2}}
                                           \mathcal O(t)\,dt .
$$
关于固定图上 $\sqrt a$ 量级的确切来源，见[球面弦距的双支](fork.md)。
