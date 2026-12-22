# 自适应的振幅报告与径向响应

**研究推导，待复核。** 采用[两块投影](projection.md)的有限图、$F,G,D,H,h_i,L,r_i$。这里同时控制横向旋转能量、后验均值的平方变差和逆精度的费用。取随历史改变的精度时，剩余障碍可以完全放在**径向磁窗** $U=F-G$ 的纵向二阶响应上。它初始在每个 $q_i$ 上的投影严格为零。下文给出这个响应在任意短时间内必须付出的费用，及只观测二阶响应小时必然出现的现象。

## 振幅和旋转

记 $V=F+G$，$S=V+H$。令 $B_i$ 为下列非负振幅读数之和
$$
  2\mathbb E[X_i Y_i X_f Y_f\mid a],\qquad
  \frac{2de}{N}\sum_j w_j\mathbb E[X_i Y_i X_j Y_j\mid a].
$$
两项都非负，因为振幅给定后两块的实二点非负。它们是 $J$ 和 $H$ 分别在旋转分部积分中所乘的系数。具体地，对 $X,Y$ 平面的生成元取 $\mathcal R X=-Y,\ \mathcal R Y=X$，则 $\mathcal R q_i=-2X_i Y_i$，$\mathcal R(X_fY_f)=X_f^2-Y_f^2$。对 $X_j Y_j$ 做同样计算后把所有 $de$ 对颜色相加，用 $\sum_{X,Y}(X_j^2-Y_j^2)=N q_j$。于是
$$
       \mathbb E[(J+H)g(a)]=\mathbb E\sum_i B_i\partial_i g(a),
                \qquad \mathbb E\sum_i w_i B_i=(1/d+1/e)L+1.
$$
$g$ 只依赖 $I$ 中的坐标。下文也可略去第一项或第二项，或都取零。

取可预测精度 $\lambda_i\in[0,r_i]$，读
$$
          dO_i=\lambda_i q_i\,dt+\sqrt{\lambda_i}\,dW_i^0 .
$$
$\mathbb E_t$ 表给定已读历史的均值，帽表示同一均值。后验密度相对原振幅律正比于
$\prod_i\exp(O_i q_i-\tfrac12 q_i^2\int_0^t\lambda_i ds)$。给出报告的规则只依赖过去，因此同一历史下的规则在似然中消去。用
$$
   c_i^P=\operatorname{Cov}_t(P,q_i),\quad C_{ij}=c_i^{q_j},\qquad
   \kappa^P_{ij}=\mathbb E_t[(P-\widehat P)(q_i-\widehat q_i)
                                          (q_j-\widehat q_j)] .
$$
$C$ 半正定且逐项非负，$c_i^F,c_i^G,c_i^H\ge0$，均用后验 FKG。以 $W$ 表创新布朗运动，有
$$
 \begin{aligned}
     d\widehat P&=\sum_j\sqrt{\lambda_j}c_j^P\,dW_j,\\
     dc_i^P&=\sum_j\sqrt{\lambda_j}\kappa^P_{ij}\,dW_j
                              -\sum_j C_{ij}\lambda_j c_j^P\,dt .
 \end{aligned}                                                       \tag{1}
$$
以下规则可在精度为零处用独立布朗补足创新。对任意固定有限图，规则均为当前 $O$、累计精度及后验矩的光滑有界函数或其局部 Lipschitz 组合，分母一致严格正。亦可在纯噪声参考测度下先解累计报告方程，再按有界信号的指数似然变换。

## 精度和三项预算

令
$$
    s_i=c_i^S,\quad v_i=w_i/r_i+s_i+\widehat B_i,\quad
    \gamma_i=w_i/v_i,\qquad \lambda_i=\theta_i\gamma_i,\quad
                                     0<\theta_i\le1 .
$$
$\theta_i$ 暂取一或第四节的规则。此时
$$
 \begin{aligned}
 \mathbb E\sum_i\frac{w_i^2}{\gamma_i}
        &=\mathbb E\sum_i w_i v_i\le C_0,\\
 \mathbb E\sum_i\lambda_i\widehat B_i^2
        &\le\mathbb E\sum_i w_i B_i,\qquad
 \mathbb E\sum_i\lambda_i (c_i^P)^2
        \le\operatorname{Cov}(S,H)\le C_0\quad(P=F,G,H,U,V,S).
 \end{aligned}                                                       \tag{2}
$$
这里 $C_0$ 为绝对常数，因为 (1) 给 $\mathbb E s_i\le s_i(0)$，$|c_i^P|\le s_i$。特别 $\operatorname{Var}\widehat H\le C_0 t$。同样，
$$
       \mathbb E\sum_i w_i c_i^V\ge 2L-t,\qquad
       \int_0^t\mathbb E\sum_i\lambda_i c_i^F c_i^G\,du\le D .          \tag{3}
$$
第一式因 $\lambda_j c_j^V\le w_j$，故损失率至多
$\mathbb E\sum_{ij}w_i w_j C_{ij}\le1$。第二式用后验 FKG。

## 径向响应的能量

写
$$
 \begin{aligned}
     A&=\sum_i w_i(c_i^U)^2/v_i,\\
     R_{ij}&=\kappa^U_{ij}
        -\frac{c_i^U}{v_i}\big(\kappa^S_{ij}+\operatorname{Cov}_t(B_i,q_j)\big),
                 \qquad
     I_\lambda=\sum_{i,j}\gamma_i\lambda_j R_{ij}^2.
 \end{aligned}
$$
$R_{ij}/v_i$ 是 $c_i^U/v_i$ 对第 $j$ 个累计报告坐标的导数，求导时固定累计剂量。径向响应满足 $A(0)=0$ 以及
$$
               \mathbb E A(t)\le
                   \int_0^t e^{t-u}\mathbb E I_\lambda(u)\,du .       \tag{4}
$$
事实上对 $(c_i^U)^2/v_i$ 用 Itô 公式，乘 $w_i$ 求和，二阶项正是 $I_\lambda$。另两项之和为
$$
      -2\sum_{i,j}\gamma_i c_i^U C_{ij}\lambda_j c_j^U
       +\sum_i w_i(c_i^U/v_i)^2\sum_j C_{ij}\lambda_j s_j .
$$
$\theta_i=1$ 时第一项非正，第二项至多 $A$，因为内和至多 $c_i^H\le v_i$。一般 $\theta$ 时第一项的绝对值至多 $2A$。的确 $\sqrt\gamma C\sqrt\gamma$ 是正压缩，因 $Cw\le v$，对正向量 $(\sqrt{w_iv_i})_i$ 的作用逐项不超过原向量。这里 $\gamma$ 作对角矩阵。故**一般 $\theta$ 时 (4) 的指数改成 $3(t-u)$** 即可。

对 $\theta_i=1$，由 $(c_i^V)^2=(c_i^U)^2+4c_i^F c_i^G$，(2)、(3) 和 Cauchy 推出
$$
 \boxed{\quad
     \frac{L^2}{C_0}\le\frac{4D}{T}
             + e^T\int_0^T\mathbb E I_\gamma(u)\,du,\qquad
                          0<T\le\min(1,L).
       \quad}                                                       \tag{5}
$$
因此 $L$ 有正下界且 $D\to0$ 时，取足够大的固定 $C$ 和 $T=C D$，径向能量的积分已须有正下界。逆精度预算和横向能量在这份试验中同时有界。仅这两项与后验 FKG 还没有给出[确定性报告 (1)](projection.md#单次报告)中的一次投影估计，随历史改变精度后不能直接保持创新路径的偏序。

## 按径向能量逐列减速

给定固定阈值 $K>0$，取
$$
        Z_j=\frac1{v_j^2}\sum_i\gamma_i R_{ij}^2,\qquad
        \theta_j=(1+Z_j/K)^{-1}.
$$
此时 $\mathbb E I_\lambda=\mathbb E\sum_j w_j v_j\theta_j Z_j\le C_0 K$。故由 (4) 的一般版，对 $0<T\le1$ 有
$$
    \frac1T\int_0^T\mathbb E\sum_j w_j\theta_j (c_j^V)^2/v_j\,du
                 \le C K T+4D/T .
$$
于是任取 $B>0$，有
$$
 \boxed{\quad
    \frac1T\int_0^T\mathbb E\sum_{Z_j\le B} w_j c_j^V\,du
          \ \le\ C\sqrt{(1+B/K)(K T+D/T)} .
       \quad}                                                       \tag{6}
$$
证明只需在该集合用 $\theta_j^{-1}\le1+B/K$ 再用 (2) 和 Cauchy。与 (3) 比较，若 $D\to0$、$L$ 有正下界，取 $D\ll T\ll1$，$K=D/T^2$，则 $B=o(1/T)$ 的所有位置合计只能承担趋零的响应。特别地用 $w_j c_j^V$ 对格点、历史和时刻取权，典型的 $Z_j$ 至少达到 $1/T$ 的尺度，允许 $T$ 仅比 $D$ 大一个慢变因子。这是在上述减速规则自己的实际报告律下的必要条件。减速后 (2) 中逆精度预算仍指 $\gamma$，没有对 $\lambda$ 作此主张。
