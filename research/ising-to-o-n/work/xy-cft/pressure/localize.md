# 减弱一个方向的自适应高斯观测

取[真实后验协方差](curvature.md)的标准柱与全部记号。这里改用 $X$ 表整根柱内全部非固定自旋的实坐标表，$g$ 是切口平均所得的有界实读数，$B=M a_R^2$，$M=|D|\asymp R^3$，$q=2\Delta\in(1,3/2)$。在 $\beta_\chi$ 的全格自由态有非零全格距磁极限的前提下，若标准柱曲率无界，则取其任意发散纪录 $T$。以下为研究推导，待复核。

## 试验

置 $t_0=T^\gamma/B$，取[低精度端](curvature.md#固定精度端的二次误差)中的小正数 $\gamma$。到 $t_0$ 为止只在中段 $D$ 读普通等精度高斯报告。随后读整根柱，每时刻只允许在一个方向上减弱观测。写 $\mathcal F_t$ 为已读资料，令
$$
   C_t=\operatorname{Cov}(X\mid\mathcal F_t),\qquad
   v_t=\operatorname{Cov}(X,g\mid\mathcal F_t),\qquad
   e_t=\frac{v_t}{|v_t|},\qquad
   b_t=e_t^{\mathsf T} C_t e_t .
$$
零向量时下文一律不减弱。为避免系数不连续，在 $|v_t|\le R^{-10}$ 时不减弱，$|v_t|\ge 2R^{-10}$ 时用
$$
         A_t=I-\alpha_t e_t e_t^{\mathsf T},\qquad
         \alpha_t=\big(1-1/(t b_t)\big)_+                           \tag{1}
$$
并于两界间对 $\alpha_t$ 乘线性截断。$b_t=0$ 时令 $\alpha_t=0$。$t<t_0$ 置 $A_t=P_D$，为中段坐标的正交投影。实际报告为
$$
       dY_t=A_t X\,dt+A_t^{1/2}\,dW_t,\qquad
       \Gamma_t=\int_0^t A_s\,ds .
$$
给定历史的后验相对原律正比于
$\exp(Y_t\cdot X-X^{\mathsf T}\Gamma_t X/2)$。这由高斯过程的指数变密度得到，有限格表各个有界时段内信号、协方差与速率均有界。亦可先用该指数公式定义 (1) 中的两个条件矩为 $(Y,\Gamma)$ 的函数，再解方程。它们是局部 Lipschitz 的，$A_t$ 在有限时段有严格正下界，截断使系数局部 Lipschitz，故方程无歧义。

## 结论

取固定 $0<2\epsilon<q-1$，$\tau=R^\epsilon$。有常数 $c,C>0$，使充分大 $R$ 上
$$
 \boxed{\qquad
       \Pr\{\lambda_{\min}(\Gamma_\tau)
                      \le C\sqrt{\tau\log R}\}
                    \ \ge\ \frac{c\,t_0}{M\tau^2}.
 \qquad}                                                           \tag{2}
$$
换言之，在至少一个逆幂的概率上，存在同一单位向量 $e$，使
$$
       \int_{t_0}^\tau\big(1-\alpha_s|e\cdot e_s|^2\big)\,ds
                                   \le C\sqrt{\tau\log R}.           \tag{3}
$$
在 $\alpha_s=0$ 处被积项为一。写 $\Lambda=(\tau-t_0)I+t_0 P_D$，则每条路径上 $K_\tau=\Lambda-\Gamma_\tau\succeq0$ 且 $\operatorname{Tr}K_\tau\le\tau$，所以 (2) 的事件要求这一份损失几乎全在一维中。特别在 $[\tau/2,\tau]$ 中除去相对长度 $o(1)$ 的集合，$e_s$ 与同一条直线夹角趋零且 $s b_s$ 跑向无穷。这里 $e$ 不预先给定。下文还给出在该事件以外，$g$ 的平均条件方差只有 $O(R^{-2})$。

## 一阶响应没有超额衰减

记
$$
     Q(t)=\mathbb E[\mathbb E(g\mid\mathcal F_t)^2],\qquad
     a(t)=\mathbb E|v_t|^2,\qquad
     H_t=\mathbb E[(X-m_t)(X-m_t)^{\mathsf T}
                    (g-h_t)\mid\mathcal F_t],
$$
$m_t,h_t$ 分别为 $X,g$ 的预测。与[各向同精度](curvature.md#精度变化和曲率)相同，用一次条件均值微分及 Itô 公式，
$$
 \begin{aligned}
         Q'(t)&=\mathbb E v_t^{\mathsf T} A_t v_t\le a(t),\\
         a'(t)&=\mathbb E\|H_t A_t^{1/2}\|_{\rm HS}^2
                             -2\mathbb E v_t^{\mathsf T} C_t A_t v_t
                   \ge -2a(t)/t-C M R^{-20}
                                \qquad(t\ge t_0).
 \end{aligned}                                                     \tag{4}
$$
最后一步由 $A_t v_t=(1-\alpha_t)v_t$ 及 (1) 得到，截断处仅用 $\|C_t\|\le C M$。若 $Q(\tau)-Q(t_0)\ge c_2>0$，将第二式乘 $t^2$ 从 $t$ 积至 $\tau$ 再用第一式，得
$$
                       a(\tau)\ge c_3\,t_0/\tau^2 .                 \tag{5}
$$
这里 $M R^{-20}\tau^3=o(t_0)$。若 (5) 失效，则由最初报告的正误差下界，只要 $c_2$ 取得充分小，$\mathbb E\operatorname{Var}(g\mid\mathcal F_\tau)\ge c_2$。

## 补齐精度后的条件均值

写 $K=K_\tau$，给定 $\mathcal F_\tau,X$ 后再补一份 $K X+\zeta$，$\zeta\sim N(0,K)$ 条件独立，置
$$
                   V=Y_\tau+K X+\zeta .
$$
有两条精确性质。

* 给定 $X$，$V\sim N(\Lambda X,\Lambda)$。确实原观测的噪声鞅终值的指数特征函数补偿项为 $\Gamma_\tau/2$ 的二次型，乘上 $\zeta$ 的特征函数后只余确定的 $\Lambda$。此处不能在给定速率历史后把原噪声看成独立高斯。
* 给定 $\mathcal F_\tau,V$，$X$ 的条件律是原图加上逐点外场 $V$ 的 Gibbs 律。两份观测的似然正好相乘，且 $X^{\mathsf T}\Lambda X$ 为常数，因为每点是单位自旋。

现在给定 $\mathcal F_\tau$ 后，独立取两份这样的 $(X,V,\zeta)$，上标为 $1,2$，用 $\Delta$ 表相减。令 $m(z)$ 为加场 $z$ 后的自旋均值表。给定任意固定 $N$，除去概率 $O(R^{-N})$ 的事件，两份样本同时满足
$$
   \min_i |V_i|\ge L=\tau-C_N\sqrt{\tau\log R},\qquad
   |\zeta|+\left|K(X-m(V))\right|
                               \le C_N\sqrt{\tau\log R}.             \tag{6}
$$
首式按每个二维点位的边缘高斯尾取并。$\zeta$ 用 $\operatorname{Tr}K\le\tau$ 的高斯矩。最后一项在给定 $\mathcal F_\tau,V$ 后用[强外场投影 (3)](strong.md)，取 $p$ 为 $\log R$ 的固定大倍数，因 $\|K\|_{\rm HS}\le\tau$ 即得。

取 $N=50$，定义事件 $\mathcal G=\{\lambda_{\min}(\Gamma_\tau)>C_*\sqrt{\tau\log R}\}$。在 $\mathcal G$ 上利用
$$
       \Delta V=\Delta\zeta+
           K\Delta(X-m(V))+K(m(V^1)-m(V^2)).
$$
若同时满足 (6)，由[两外场均值比较 (1)](strong.md)最后一项模至多
$$
       (\tau-C_*\sqrt{\tau\log R})(L^{-1}+C L^{-2})|\Delta V| .
$$
取固定 $C_*$ 充分大，得到 $|\Delta V|\le\tau$。这里保留比较中的首项常数一很重要。按条件 Markov 不等式，可再去掉一个 $\mathcal F_\tau$ 可测、概率至多 $O(R^{-25})$ 的事件，使 (6) 的条件失败率至多 $R^{-25}$。

在余下的 $\mathcal G$ 上，
$$
            \|C_\tau\|\le C .                                      \tag{7}
$$
事实上按补充报告作条件方差分解。给定 $V$ 后的协方差在 (6) 的大场条件下至多 $C/\tau$，由[强场比较](strong.md)即得。两个后验均值的差模在 (6) 下至多为常数，因 $|\Delta V|\le\tau$。坏事件两项均可用 $C M$。这证明 (7)。

## 低能读数的预测

在 $D$ 上 $V_D/\tau$ 就是原格单位自旋加方差 $1/\tau$ 的独立高斯。用[固定精度端的构造](curvature.md#固定精度端的二次误差)，取仅用 $V$ 的预测 $P(V)$，
$$
        \mathbb E|P(V)-g|^2\le C/R^2 .
$$
以下说明当 $|\Delta V|\le\tau$ 时，预测变化的平均平方仍至多 $C/R^2$。写该文活动切口的均值算子 $L_{j,\alpha}$，省略下标时简记为 $L'$，其范数有固定界。每个切口读数取 $f=f_{j,\alpha}$，$P$ 用的是
$$
      P_{j,\alpha}(V)=\mathbb E_N f(L' V_D/\tau+N),
        \qquad N\sim N(0,I-L'L'^{\mathsf T}/\tau).
$$
两个高斯中心的距离至多 $C|\Delta V_{D_j}|/\tau$，$D_j$ 为所用层对。沿线段积分导数，以第一个中心的高斯密度为参考做 Cauchy。协方差至少为 $I/2$，中心位移有固定上界，故高斯密度比二阶矩有固定上界。因此
$$
        |\Delta P_{j,\alpha}|
          \le C\frac{|\Delta V_{D_j}|}{\tau}
                    \left(\mathbb E_N
                       |\nabla f(L' V_D^1/\tau+N)|^2\right)^{1/2}.
$$
各点至多涉及两道切口。对 $j,\alpha$ 平均，用 Cauchy 和 $\sum_j|\Delta V_{D_j}|^2\le2\tau^2$ 得到
$$
      \mathbb E\left[\mathbf1_{\{|\Delta V|\le\tau\}}
                                     |\Delta P|^2\right]\le C/R^2,
$$
因为全部切口的预测梯度能量之和有常数界。合并 (6) 的例外概率和读数有界性，
$$
  \mathbb E\left[\mathbf1_{\mathcal G}
                       \operatorname{Var}(g\mid\mathcal F_\tau)\right]
           +\mathbb E\left[\mathbf1_{\mathcal G}|v_\tau|^2\right]
                         \le C R^{-2}.                              \tag{8}
$$
第二项用 (7) 与条件 Cauchy，去掉的例外集上以 $C M$ 控制。

因为 $2\epsilon<q-1$，有 $R^{-2}=o(t_0/\tau^2)$。将 (8) 与 (5) 后的二选一结论比较，在 $\mathcal G^c$ 上用 $|v_\tau|^2\le C M$，即得 (2)。取 $\Gamma_\tau$ 的最小特征向量给 (3)。

## 尚余的情形

这里把协方差在每个精度上的超额改为同一条历史上的方向对齐，代价是引入依赖预测的观测速率。若能使 (2) 左端为 $o(t_0/(M\tau^2))$，或仅使 (8) 两项在 $\mathcal G^c$ 上分别为 $o(1)$ 和 $o(t_0/\tau^2)$，便排除无界曲率。一个随时间固定的未测方向在大精度端可能仍有两个相容的自旋表，不能直接把其余方向都精确观测视作整个表的观测。还需要处理这个一维损失。
