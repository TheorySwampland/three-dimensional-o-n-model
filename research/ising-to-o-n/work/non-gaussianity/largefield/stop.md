# 不依赖弱端的一个停时

**研究推导，待复核。** 用[任意弱磁端](all.md#结论)的三维零场最近邻球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W 及可积二荷纪录。按同文把主盒各轴拼作 $\mathcal Y$，$K$ 在此表示含颜色的初始协方差。任取一根空轴 $e$。对盒内外任意非负窗的一根实坐标 $U$，置 $k=\mathbb E\mathcal Y U$，$c=\|k\|>0$，不要求控制 $\|U\|_2/c$。

## 可预测试验

取固定 $T<\infty$，在 $[0,T]$ 上观测
$$
             dO_t=A_t\mathcal Y\,dt+dB_t,\qquad
             \|A_t\|_{\rm op}\le1 .
$$
$B$ 是独立标准布朗运动，$A_t$ 可由既往观测和独立种子选取，逐份要求 $A_t^{\mathsf T}A_t$ 是逐点块对角，且在每个点消去 $e$。例如每处可以单独决定下一步横向是否继续、报告哪个实方向，允许早停。可先取任意有限网格的左端点规则，步数不限。对一般有界可预测系数可在纯噪声历史上取指数似然定义试验。

先用零场先验，在给定截至 $t$ 的实际历史后用帽号表示条件均值。令
$$
      G_t=\widehat{Y^e (Y^e)^{\mathsf T}}_t,\qquad
      \sigma=\inf\{t:\|G_t-G_0\|_{\rm F}\ge 1\}\wedge T .
$$
下标 $\rm F$ 均取欧氏张量范数。此规则只用主盒及历史，**不使用 $U$**。允许在试验前按 $\exp(b^{\mathsf T}\mathcal Y)$ 倾斜归一，$b$ 为任意确定有界二范数实场，甚至可含空轴。用 $\mathbb P_b$、$\widehat{\phantom Y}_{b,t}$ 表这种试验，$\sigma$ 的定义保持使用零场滤波。比较图用与 $(U,\mathcal Y)$ 同协方差的联合中心高斯，再施同一 $b$ 场、同一观测规则，在同一份历史处计算。记
$$
          \tau_t=\int_0^t A_s^{\mathsf T}A_s\,ds,\qquad
          h_t=\int_0^t A_s^{\mathsf T}\,dO_s .
$$
高斯后验只需用
$$
    K_t^*=(I+K\tau_t)^{-1}K,\qquad k_t^*=(I+K\tau_t)^{-1}k,
    \qquad
    m_{b,t}^*=K_t^*(h_t+b),\qquad u_{b,t}^*=(k_t^*)^{\mathsf T}(h_t+b)
$$
作均值和配对，因只用一根弱腿，不用 $U$ 的自身方差。

对每个固定 $n\ge0$ 及 $1\le p<\infty$，一致于上述选择，
$$
 \boxed{\begin{aligned}
    \mathbb P_b(\sigma<T)&=o(1),\\
    \left\|\sup_{t\le\sigma}
       \left\|\widehat{U\mathcal Y^{\otimes n}}_{b,t}
                         -\widehat{U\mathcal Y^{\otimes n}}^{\,*}_{b,t}
       \right\|_{\rm F}\right\|_{L^p(\mathbb P_b)}
                  &=o(c).
 \end{aligned}}                                                     \tag{1}
$$
无弱腿时右端为 $o(1)$，改成各自的中心矩同样成立。例如有
$$
   \left\|\sup_{t\le\sigma}
       \left(|\widehat U_{b,t}-u^*_{b,t}|
               +\|\operatorname{Cov}_{b,t}(\mathcal Y,U)-k^*_t\|\right)
                 \right\|_{L^p(\mathbb P_b)}=o(c).
$$
由此在截止 $\sigma$ 的试验上，协方差误差乘 $A_t$ 后的积分二次均值也是 $o(c^2)$。在不停止的试验上，(1) 给出全程上确界的依概率结论。未从事件小直接推出不停止的 $L^2$ 界。

## 空轴及外端列

先用 $b=0$。由[整盒后验张量 (2)](../replica/noise.md#结论)，无外腿的任意固定阶实际矩在终时与比较量的差在每个固定阶均值趋零。这里的信号定标只相差有界的正倍数及其倒数。为说明可预测版，终时添一份精度 $T I-\tau_T$ 的独立报告，合计充分统计量为 $h_T$ 加上这份的得分。在纯噪声下合计有确定高斯律，由布朗指数鞅可知。在给定原信号时相对纯噪声的密度只依赖合计量，恰为精度 $T I$ 的似然。故可从整份确定精度的报告模拟此前历史，所引文[多取一份报告](../replica/noise.md#多取一份独立报告)的证明适用。特别 $G_t$ 是矩阵鞅，对应的高斯量恒为 $G_0$。由 Doob 有
$$
               \left\|\sup_{t\le T}\|G_t-G_0\|_{\rm F}\right\|_p=o(1).
                                                                    \tag{2}
$$
对 $\mathcal Y$ 的均值 $m_t$，同样有
$\|\sup_{t\le T}\|m_t-m^*_{0,t}\|\|_p=o(1)$。事实上
$(I+K\tau_t)m_t-Kh_t$ 是鞅，微分中 $dO_t-A_t m_t\,dt$ 为创新布朗运动，终时用上述无外腿结果，后乘有界逆阵 $I-K_t^*\tau_t$ 即可。这也给出 $m_t,m^*_{0,t}$ 的上确界有全部固定阶矩，因 $m_T$ 有这些矩。

对同一窗另读 $U^e$，置
$$
                   a_t=\widehat{U^eY^e}_t .
$$
空轴整体反号使这两根的均值都是零。每份历史下，后验仍满足[空轴中心矩 (1)](spareaxis.md#结论)的场和逐点负平方条件。以 $I$ 表创新布朗运动，则
$$
         d a_t=\operatorname{Cov}_t(U^eY^e,\mathcal Y)
                                                A_t^{\mathsf T}dI_t .
$$
其系数的平方范数在 $t\le\sigma$ 时至多 $C\|a_t\|^2$。确实中间矩阵只用一根外腿和两根盒内中心腿，且 $\|G_t\|_{\rm F}$ 有确定上界。对 $\widehat U_t$，相同的界只用一根盒内中心腿。有限支撑各量有界，连续极限也可在固定格盒上用条件矩的有限维似然直接传递。由 Itô 对 $\|a_t\|^{2p}$、Gronwall 和鞅极大值不等式，再对 $\widehat U$ 用鞅平方函数，得
$$
       \left\|\sup_{t\le\sigma}
                      (\|a_t\|+|\widehat U_t|)\right\|_p\le C_{p,T}c .
                                                                    \tag{3}
$$
高斯项 $u^*_{0,t}$ 的上确界也有相同界，因为
$$
             u^*_{0,t}=k^{\mathsf T}(h_t-\tau_t m^*_{0,t})
$$
且 $k^{\mathsf T}h_t$ 的鞅部二次变差至多 $T c^2$，其漂移绝对值积分至多 $T c\sup\|m_t\|$。由中心矩界和展开中心，(3) 给所有固定阶实际及高斯的外腿张量以上确界计算的 $O_{n,p,T}(c)$ 界。

## 用时间积分控制高阶项

再停在 $\|m_t\|$ 或 $\|m^*_{0,t}\|$ 首次超过 $L$，合成的停时记作 $\zeta$。在 $[0,\zeta]$ 上记
$$
          P_n=c^{-1}\widehat{U\mathcal Y^{\otimes n}}_t,\qquad
                        D_n=P_n-P_n^* .
$$
同一记号也用于无外腿而且不除 $c$ 的矩。对全部 $n$，有常数 $C_L$ 使
$$
           \mathbb E\sup_{t\le\zeta}
                \big(\|P_n\|_{\rm F}^2+\|P_n^*\|_{\rm F}^2\big)
                              \le n!\, C_L^{n+1}.                  \tag{4}
$$
这是因为去掉中心只需对中心矩 (1) 乘二项式系数和 $L$ 的幂并相加，弱端均值和空轴外端列可单独提到求和外用 (3)。高斯取同样估计可直接数配对，用 $\|K_t^*\|_{\rm F}\le\|K\|_{\rm F}$、$\|k_t^*\|\le (1+T)c$。

省略时标，将最后一槽与创新收缩，有
$$
 \begin{aligned}
       dP_n &= (P_{n+1}-P_n\otimes m)A^{\mathsf T} dI,\\
       dP_n^* &= (P_{n+1}^*-P_n^*\otimes m^*)A^{\mathsf T}
                                       \big[dI+A(m-m^*)\,dt\big].
 \end{aligned}
$$
这是两个先验分别作似然商微分，第二式中的创新换成实际创新。取任一确定起点 $r$，记 $F_n(t)=\mathbb E\sup_{r\le s\le t}\|D_n(s\wedge\zeta)\|_{\rm F}^2$。相减后，乘 $m-m^*$ 的所有项对每个固定 $n$ 都是小量，因为均值之差以上确界在四次均值趋零，相应张量在四次均值有界。由鞅等距和 Doob 得
$$
        F_n(t)\le 3 F_n(r)+o_n(1)+C_{L,T}\int_r^t
                                     [F_n(s)+F_{n+1}(s)]\,ds .
$$
$C_{L,T}$ 不随阶数变化。用一次 Gronwall 去掉积分中的同阶项，得到常数 $B$，使
$$
             F_n(t)\le B F_n(r)+o_n(1)+B\int_r^t F_{n+1}(s)\,ds .
$$
若各固定阶在 $r$ 时的误差趋零，向上迭代 $j$ 次，由 (4) 得
$$
          \limsup_R F_n(t)
                \le 2\,\frac{B^j(t-r)^j}{j!}(n+j)!\,C_L^{n+j+1}.
$$
取 $B(t-r)C_L<1$，送 $j\to\infty$ 即得这段上的全部固定阶。初始结论由[全阶平方估计 (1)](all.md#结论)给出。固定段数覆盖 $[0,T]$ 后，放开 $L$，由 (3) 后的固定矩界和 Hölder 可去掉第二个停时，且得到任意固定阶均值收敛。取中心矩只再用有限项乘积。至此 (1) 在 $b=0$ 下成立。

## 预加实场

仍在 $\sigma$ 前，对每份历史，以零场滤波下的条件均值作中心。记 $X=\mathcal Y-m_t$，$V=U-\widehat U_t$。使用
$$
           \widehat{X^{\otimes n} e^{b^{\mathsf T}X}}_t,\qquad
             c^{-1}\widehat{V X^{\otimes n} e^{b^{\mathsf T}X}}_t
$$
及对应的高斯式。在指数的 $j$ 阶，以上确界计算的任意固定均值范数至多为
$$
               C_{p,T}^{n+j+1}
                      \sqrt{(n+j)!}\,\|b\|^j/j!
$$
由空轴中心矩和 (3) 即得。故可逐项用前段结论，二者之差的上确界于任意固定均值趋零。每份配分的中心化分母都至少一。作商并还原零场均值，即证加场后的 (1) 在零场历史概率下成立。实际改变先验后，历史密度为
$\widehat{\exp(b^{\mathsf T}\mathcal Y)}_T/\mathbb E e^{b^{\mathsf T}\mathcal Y}$，
其全部固定正幂一致有界，用 Jensen 及单轴拆正负的次高斯界即可。因而 (1)、(2) 的收敛传到所求的 $\mathbb P_b$。

## 标出外桥后

仍用 $b=0$。在 $k_i^e=\mathbb E U^e Y_i^e>0$ 处，用外端到 $i$ 的普通桥的余图重抽零场自旋，并只给出上述横向报告，报告律记为 $\mathbb P_i$。由[先读外腿](all.md#先读外腿)的配对表示，两枚空轴标签只能相互配对。对任意只读横向自旋的连续函数用多项式逼近即得同一表示。故整个报告历史上的密度过程是非负鞅
$$
                L_i(t)=a_{t,i}/k_i^e .
$$
设 $\omega_i=(k_i^e)^2/c^2$。则
$$
    \boxed{\quad
       \sum_i\omega_i\mathbb E\sup_{t\le\sigma}|L_i(t)-1|^2=o(1),
        \qquad \sum_i\omega_i\,\|\mathbb P_i-\mathbb P_0\|_{\rm TV}=o(1).
            \quad}                                                  \tag{5}
$$
第一项用 (1) 在 $n=1$ 的终值及逐坐标 Doob。这里空轴高斯列不变。为去掉停止，用 $\mathbb E L_i(T)=1$，故
$\mathbb E|L_i(T)-1|=2\mathbb E(1-L_i(T))_+$。
负部至多一，$\sigma<T$ 在原报告下概率趋零，所以加权总变差趋零。只要另一端点分布相对 $\omega$ 一致绝对连续，第二式也成立。

更一般地，对任意预定非负列 $w$，
$$
          \sum_i w_i\,\mathbb E|a_{T,i}-k_i^e|
                                    \le o(c)\|w\| .
$$
同样只用负部及 (1) 即得。特别当 $w^{\mathsf T} k^e\gtrsim c\|w\|$，先抽整根 $U\to w$ 桥，再给报告，与按原边缘抽终点再独立给原图报告，在终点和全部报告的联合总变差下趋同。这允许用一份任意的共同停止规则查看报告，但没有把整条外桥本身与报告置为独立。
