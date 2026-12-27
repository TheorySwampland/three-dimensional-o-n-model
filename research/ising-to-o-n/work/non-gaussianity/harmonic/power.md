# 真磁报告精度可达磁亏损的负幂

**研究推导，待复核。** 加强[完整磁报告](smooth.md)及[自适应观测](adaptive.md)的精度范围。把一个有界测试从目标精度提到双倍精度，再作次数截断。高斯正交投影一般不保有界性，这里用两倍截断次数以内的磁矩直接控制该投影在真实报告下的二阶范数。

## 结论

沿用[完整磁报告](smooth.md#设定及结论)的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点先取该温度的周期热力学极限、W 及 $3/2<\rho<2$ 宽二荷纪录。仍用 $Y,A,\eta$、原始匹配 Wick 张量 $T_m$，以及精度 $t$ 的完整报告白化值 $W_t$。其真实律为 $P_t$，参考为标准高斯 $\gamma$，$L_t=dP_t/d\gamma$。取 $b,c>0$ 如[逐腿的幂 (1)](crowd.md#结论)。

存在 $\epsilon,\beta,a>0$ 使 $1\le t\le\eta^{-\epsilon}$ 时，令 $M=\lfloor\eta^{-\beta}\rfloor$，有
$$
 \boxed{\quad
    \begin{aligned}
      \left|\int |p|^2\,d(P_t-\gamma)\right|
             &\le C\eta^a \|p\|_{L^2(\gamma)}^2
                              &&(\deg p\le M),\\
      P_t(|L_t-1|>\eta^a)+\gamma(|L_t-1|>\eta^a)
             &\le e^{-\eta^{-a}} .
    \end{aligned}
     \quad}                                                         \tag{1}
$$
第一式允许任意复多项式。第二式适用于[有限步真自适应观测](adaptive.md#实验及结论)的全部记录，精度上限相同，密度改为真实记录相对于匹配参考记录的似然比。

此外，对任意固定整数 $k_*\ge1$，有 $\epsilon_*,a_*>0$ 使[该处的 (2)–(3)](adaptive.md#实验及结论)在
$$
               1\le T\le\eta^{-\epsilon_*},\qquad 0\le k\le k_*
                                                                    \tag{2}
$$
仍成立，额外幂可取 $a_*$，仍允许任意固定 $p<\infty$。例如固定 $k=4$，给完整真报告后，在各腿取 $g=(I+T A)F$ 时的条件四阶累积量是
$$
     \boxed{\qquad
       \kappa_4(g^\top Y\mid W_T)
              =\kappa_4(F^\top Y)+O_{L^p(P_T)}(\eta^{4+a_*}),
                  \qquad |F_i|\le C_0 v_i .
        \qquad}                                                     \tag{3}
$$
$F$ 允许逐格改变颜色和符号。窗口必须事先确定。对确定绝对行和至多 $C T$ 的总精度，也允许先固定后验窗再作逆变换，可按需缩小 $\epsilon_*,a_*$。

## 次数截断在两种律中同时有界

先取 $0<\beta<\min(c,b)/4$，再取 $0<\epsilon<\beta/20$。以下可将 $t$ 上限乘上四。由[白化后的系数 (4)](smooth.md#小于截断次数)，
$$
             \left\|\mathbb E_{P_t}\mathcal H_l\right\|_{\rm HS}
                  \le\sqrt{l!}\,(\sqrt t\,\eta^b)^l
                               \qquad(1\le l\le2M).
$$
若 $\deg p\le M$，则
$$
       \mathbb E_\gamma\|\nabla^j p\|_{\rm HS}^2
                            \le M^j\mathbb E_\gamma|p|^2 .
$$
确实在第 $l$ 阶混沌上，取梯度使平方范数乘 $l$ 且降一阶，重复即可。按乘积公式及 Cauchy，
$$
    \left\|\mathbb E_\gamma[|p|^2\mathcal H_l]\right\|_{\rm HS}
        =\left\|\mathbb E_\gamma\nabla^l |p|^2\right\|_{\rm HS}
                   \le(2\sqrt M)^l\|p\|_{L^2(\gamma)}^2.
$$
在前 $2M$ 次把两式按 Hermite 展开收缩，误差相对高斯二阶矩至多
$$
                 \sum_{l=1}^{2M}\frac{(2\sqrt{Mt}\,\eta^b)^l}{\sqrt{l!}}.
$$
这证明 (1) 首式。不能只用多项式的四阶范数，因为超收缩在这里会按总次数 $M$ 付费。

## 对偶测试只在高密度集合花费

取[标记后的密度差](smooth.md#设定及结论) $E_{t,k}$，$k=0$ 时为 $L_t-1$。记 $\Pi_M$ 为 $L^2(\gamma)$ 到次数至多 $M$ 的正交投影，证明对所有固定 $k\ge0$ 有
$$
        \boxed{\quad
             \|(I-\Pi_M) E_{t,k}\|_{L^1(\gamma)}
                          \le \exp(-\eta^{-\beta/2}) .
             \quad}                                                 \tag{4}
$$
先固定格距，这些函数在二阶空间。由[Hermite 系数恒等式](smooth.md#小于截断次数)，从 $2t$ 到 $t$ 的平滑作用在第 $l$ 阶上是 $R^{\otimes l}$，其中
$$
       R=2^{-1/2}(I+t A)^{-1/2}(I+2t A)^{1/2},
                    \qquad \|R\|_{\rm op}^2\le1-\frac{1}{2+2t}.
$$
记此平滑为 $\mathcal P$。它对 $\gamma$ 自伴，等价于在 $x$ 处用均值 $Rx$、协方差 $I-R^2$ 的高斯平均，故保留一致模界。

取任意 $|\varphi|\le1$，置 $f=\mathcal P\varphi$，$p=\Pi_M f$，$u=f-p$。有
$$
       |f|\le1,\qquad \|u\|_{2,\gamma}\le e^{-M/(8t)},\qquad
       \|u\|_{2,P_{2t}}\le 1+\|p\|_{2,P_{2t}}\le 3 ,
$$
最后一步由 (1) 首式及 $\|p\|_{2,\gamma}\le1$。在 $k\ge1$ 时令
$$
         Z_k=\left.\partial_z^k\right|_0
                      \big(e^{zH_{2t}-z^2Q_{2t}/2}-l_F(z)\big)
$$
用[完整试验](smooth.md#设定及结论)的真实信号和噪声。令 $Z_0=1$。则
$$
     \int\varphi(I-\Pi_M)E_{t,k}\,d\gamma
             =\int u E_{2t,k}\,d\gamma=\mathbb E[Z_k u(W_{2t})].
                                                                    \tag{5}
$$
在 $k=0$ 用到 $u$ 的高斯均值为零。所有情形都有 $\|Z_k\|_4\lesssim_k (1+t)^{k/2}$。

在 $L_{2t}\le e^{M/(8t)}$ 上，$u$ 按真实密度的二次积分至多 $e^{-M/(8t)}$。在补集 $\mathcal B$，由[匹配报告的正矩 (1)](intensity.md#结论)以幂 $1+c_1/t$ 得
$$
                       P_{2t}(\mathcal B)
                        \le\exp(C t^\rho-c_2 M/t^2).
$$
其中 $c_1,c_2>0$ 固定，与次数无关。因此 (5) 右边的模至多
$$
        C_k(1+t)^{k/2}\left(e^{-M/(16t)}+
                               3 P_{2t}(\mathcal B)^{1/4}\right).
$$
这里在补集上正好用 $Z_k$ 的四次矩、$u$ 的真实二次矩及事件概率。这就得到 (4)，因为 $M/t^2\gtrsim \eta^{-\beta+2\epsilon}$，而 $t^\rho\lesssim\eta^{-\rho\epsilon}$。

## 低阶及自适应观测

第零标记时，低阶系数估计使
$$
 \|\Pi_M E_{t,0}\|_{p,\gamma}
              \le \sum_{j=1}^M(\sqrt{pt}\,\eta^b)^j
                   \lesssim\eta^{b/2}
                              \qquad (p=\eta^{-b/2}),
$$
由高斯超收缩。与 (4) 合用，按[整盒报告的尾界 (2)–(3)](smooth.md#设定及结论)得 (1) 次式，可先在 $0<\epsilon<\beta/20$ 上统一选择一个幂 $a>0$。在自适应方案中，似然比是在参考律下对完整密度取条件期望，因此同样两份范数界经 Jensen 保留。

对 $1\le k\le k_*$，用[逐腿增益 (2)](crowd.md#结论)，有某个 $b_*>0$，对这些次数共用，使
$$
         \|\Pi_M E_{t,k}\|_{p,\gamma}
              \le C_k\eta^k\sum_{j=1}^M(\sqrt{pt}\,\eta^{b_*})^j
                                                    \qquad (p\ge2).
$$
再将 $\epsilon$ 缩到小于 $b_*/4$，可取 $p=\eta^{-b_*/2}$ 而保留 $\eta^{k+b_*/2}$。于是[除回真实密度](smooth.md#在真实律下除回)的证明逐项适用。唯一额外的代价是未除误差的真实条件矩粗界 $C_{p,k}(1+t)^{k/2}$；它只与 (4) 或 (1) 次式的超小概率一起出现，可由这两式吸收。

按[真实自适应报告](adaptive.md#从完整记录传核)对输入平移并添一份独立精度一的报告。该页 (6) 中的粗界另有 $e^{C_q T^\rho}$，只在 (1) 次式的补集上用。故取 $\epsilon_*<\epsilon$ 还使 $\epsilon_*\rho<a/2$，则对每个固定 $q$ 仍有同页 (6) 原式。由[自由腿](adaptive.md#自由腿)的读数恒等式及条件 Hölder 便得 (2)、(3)。若要先指定后验窗，按[固定完整报告](adaptive.md#固定完整报告)至多多付 $C_k(1+T)^{3k}$，将 $\epsilon_*$ 再按 $k_*$ 及已保留的正幂缩小一次即可。
